"""Walk-forward backtest on perpetual futures.

Every month (one `step`) the parameters are re-picked using only the previous
`train` bars, then traded for the next `step` bars. The traded pieces are stitched
into one out-of-sample equity curve. Nothing in a test month is ever seen while
choosing what to trade in it.

Costs: taker fee per side on every position change + real historical funding
(longs pay positive funding, shorts receive it)."""
from __future__ import annotations

from collections import Counter
from dataclasses import dataclass, field

import numpy as np

from . import data as D
from .engine import BARS_PER_YEAR
from .strategies import LS_STRATEGIES, STRATEGIES, grid

# train window / re-optimisation step, in bars
WINDOWS = {
    "1h": (4380, 720),   # 6 months train, re-pick monthly
    "4h": (2190, 180),   # 1 year train, monthly
    "1d": (365, 30),     # 1 year train, monthly
}
MIN_TRADES = 3


@dataclass
class Curve:
    rets: np.ndarray
    interval: str
    picks: Counter = field(default_factory=Counter)
    pos: np.ndarray | None = None      # position actually held on each out-of-sample bar

    @property
    def equity(self):
        return np.cumprod(1 + self.rets)

    def stats(self) -> dict:
        eq = self.equity
        years = len(self.rets) / BARS_PER_YEAR[self.interval]
        peak = np.maximum.accumulate(eq)
        sd = self.rets.std()
        return {
            "ret": eq[-1] - 1,
            "cagr": eq[-1] ** (1 / years) - 1 if eq[-1] > 0 else -1.0,
            "dd": ((eq - peak) / peak).min(),
            "sharpe": self.rets.mean() / sd * np.sqrt(BARS_PER_YEAR[self.interval]) if sd > 0 else 0.0,
        }


def run_symbol(symbol: str, interval: str, start: str, fee: float):
    d = D.load(symbol, interval, start, market="futures")
    n = len(d["close"])
    train, step = WINDOWS[interval]
    if n < train + 3 * step:
        return None
    ft, fr = D.funding(symbol, start)
    fund = D.funding_per_bar(d["time"], interval, ft, fr)[1:]
    rets = np.diff(d["close"]) / d["close"][:-1]
    m = len(rets)

    starts = list(range(train, m, step))
    combos = []          # (family, params_str, is_long_only)
    R = []               # per-bar strategy returns (float32)
    P = []               # positions (int8)
    train_sharpe = []    # combos x windows
    for families, long_only in ((STRATEGIES, True), (LS_STRATEGIES, False)):
        for fam, (fn, space) in families.items():
            for p in grid(space):
                pos = fn(d, **p)[:-1]
                ch = np.abs(np.diff(pos, prepend=0.0))
                r = pos * rets - ch * fee - pos * fund
                cs = np.concatenate([[0.0], np.cumsum(r)])
                cs2 = np.concatenate([[0.0], np.cumsum(r * r)])
                ct = np.concatenate([[0.0], np.cumsum(ch > 0)])
                row = []
                for s in starts:
                    a = s - train
                    mu = (cs[s] - cs[a]) / train
                    var = (cs2[s] - cs2[a]) / train - mu * mu
                    trades = ct[s] - ct[a]
                    ok = var > 1e-14 and trades >= MIN_TRADES
                    row.append(mu / np.sqrt(var) if ok else -np.inf)
                combos.append((fam, ", ".join(f"{k}={v}" for k, v in p.items()), long_only))
                R.append(r.astype(np.float32))
                P.append(pos.astype(np.int8))
                train_sharpe.append(row)
    R, P, S = np.array(R), np.array(P), np.array(train_sharpe)

    def stitch(mask: np.ndarray) -> Curve:
        out = np.zeros(m - train)
        held = np.zeros(m - train, dtype=np.int8)
        picks = Counter()
        prev = None
        idx_all = np.flatnonzero(mask)
        for w, s in enumerate(starts):
            e = min(s + step, m)
            best = idx_all[np.argmax(S[idx_all, w])]
            if not np.isfinite(S[best, w]):
                out[s - train:e - train] = 0.0           # nothing qualified: stay flat
                prev = None
                continue
            seg = R[best, s:e].astype(float)
            prev_pos = P[prev, s - 1] if prev is not None else 0
            seg[0] -= abs(int(P[best, s - 1]) - int(prev_pos)) * fee   # switching cost
            out[s - train:e - train] = seg
            held[s - train:e - train] = P[best, s:e]
            picks[combos[best][0]] += 1
            prev = best
        return Curve(out, interval, picks, held)

    fams = [c[0] for c in combos]
    is_lo = np.array([c[2] for c in combos])
    curves = {f: stitch(np.array([x == f for x in fams])) for f in dict.fromkeys(fams)}
    curves["BEST long-only"] = stitch(is_lo)
    curves["BEST long+short"] = stitch(np.ones(len(combos), bool))

    hold = rets[train:] - fund[train:]
    hold[0] -= fee
    curves["buy & hold (perp)"] = Curve(hold, interval, pos=np.ones(m - train, dtype=np.int8))
    t0, t1 = d["time"][train + 1], d["time"][-1]
    ctx = {"rets": rets[train:], "fund": fund[train:], "fee": fee}
    return curves, t0, t1, float(fund[train:].sum()), ctx
