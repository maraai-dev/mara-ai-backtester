"""Mara AI backtest run.

Honest protocol:
  1. Split history: first 70% = train, last 30% = test (never seen while choosing params).
  2. For each strategy pick the best params on TRAIN by Sharpe.
  3. Report how those params did on TEST next to buy-and-hold.
If a strategy shines on train and dies on test, it was curve-fitted. That is the point.

Usage: python run.py --symbols BTCUSDT ETHUSDT SOLUSDT --interval 4h --start 2021-01-01
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from mara import data as D  # noqa: E402
from mara import engine as E  # noqa: E402
from mara.strategies import STRATEGIES, buy_and_hold, grid  # noqa: E402

OUT = Path(__file__).resolve().parent / "results"


def slice_d(d, a, b):
    return {k: v[a:b] for k, v in d.items()}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--symbols", nargs="+", default=["BTCUSDT", "ETHUSDT", "SOLUSDT"])
    ap.add_argument("--interval", default="4h", choices=list(E.BARS_PER_YEAR))
    ap.add_argument("--start", default="2021-01-01")
    ap.add_argument("--split", type=float, default=0.7)
    ap.add_argument("--fee", type=float, default=0.001)
    a = ap.parse_args()
    OUT.mkdir(exist_ok=True)

    lines = [
        "# Mara AI — backtest leaderboard",
        "",
        f"Run: {datetime.now(timezone.utc):%Y-%m-%d %H:%M} UTC · interval `{a.interval}` · "
        f"from {a.start} · fee {a.fee*100:.2f}% per side · train/test {int(a.split*100)}/"
        f"{100-int(a.split*100)}",
        "",
        "Params chosen on **train** only. **Test** = out-of-sample, the number that matters.",
        "",
    ]

    for sym in a.symbols:
        d = D.load(sym, a.interval, a.start)
        n = len(d["close"])
        cut = int(n * a.split)
        train, test = slice_d(d, 0, cut), slice_d(d, cut, n)
        t0 = datetime.fromtimestamp(test["time"][0] / 1000, timezone.utc).date()
        t1 = datetime.fromtimestamp(test["time"][-1] / 1000, timezone.utc).date()

        bh = E.run(test["close"], buy_and_hold(test), a.interval, a.fee)
        rows = [("buy & hold", "—", None, bh)]
        curves = {"buy & hold": bh.equity}

        for name, (fn, space) in STRATEGIES.items():
            best, best_p = None, None
            for p in grid(space):
                r = E.run(train["close"], fn(train, **p), a.interval, a.fee)
                if r.trades >= 5 and (best is None or r.sharpe > best.sharpe):
                    best, best_p = r, p
            if best is None:
                continue
            # recompute signal on full history, then cut, so indicators are warmed up at test start
            full_sig = fn(d, **best_p)[cut:]
            te = E.run(test["close"], full_sig, a.interval, a.fee)
            rows.append((name, ", ".join(f"{k}={v}" for k, v in best_p.items()), best, te))
            curves[name] = te.equity

        rows[1:] = sorted(rows[1:], key=lambda r: r[3].sharpe, reverse=True)
        lines += [
            f"## {sym}  (test {t0} → {t1})",
            "",
            "| strategy | params | train Sharpe | test return | test max DD | test Sharpe | trades | beats B&H? |",
            "|---|---|---:|---:|---:|---:|---:|:---:|",
        ]
        for name, p, tr, te in rows:
            r = te.row()
            beats = "—" if tr is None else ("✅" if te.sharpe > bh.sharpe else "❌")
            lines.append(
                f"| {name} | {p} | {'—' if tr is None else f'{tr.sharpe:.2f}'} | {r['return_%']}% "
                f"| {r['max_dd_%']}% | {r['sharpe']} | {r['trades']} | {beats} |"
            )
        lines += ["", f"![{sym}]({sym}_{a.interval}.png)", ""]

        dates = [datetime.fromtimestamp(t / 1000, timezone.utc) for t in test["time"][1:]]
        fig, ax = plt.subplots(figsize=(10, 5))
        for k, eq in curves.items():
            ax.plot(dates, eq,lw=2.2 if k == "buy & hold" else 1.2, label=k,
                    color="black" if k == "buy & hold" else None)
        ax.set_yscale("log")
        ax.set_title(f"Mara AI · {sym} {a.interval} · out-of-sample {t0} → {t1}")
        ax.set_ylabel("equity (log, start = 1)")
        ax.grid(alpha=0.3)
        ax.legend(fontsize=8)
        fig.tight_layout()
        fig.savefig(OUT / f"{sym}_{a.interval}.png", dpi=130)
        plt.close(fig)
        print(f"{sym}: done ({n} bars)")

    (OUT / "LEADERBOARD.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"→ {OUT / 'LEADERBOARD.md'}")


if __name__ == "__main__":
    main()
