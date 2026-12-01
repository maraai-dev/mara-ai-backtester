"""Mara AI backtest run.

Honest protocol:
  1. Split history: first 70% = train, last 30% = test (never seen while choosing params).
  2. For each strategy pick the best params on TRAIN by Sharpe.
  3. Report how those params did on TEST next to buy-and-hold.
If a strategy shines on train and dies on test, it was curve-fitted. That is the point.

Usage:
  python run.py --symbols BTCUSDT ETHUSDT --intervals 4h 1d --start 2021-01-01
"""
from __future__ import annotations

import argparse
import statistics as st
import time
from datetime import datetime, timezone
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from mara import data as D  # noqa: E402
from mara import engine as E  # noqa: E402
from mara.strategies import STRATEGIES, buy_and_hold, grid  # noqa: E402

OUT = Path(__file__).resolve().parent / "results"
MIN_BARS = 1500

DEFAULT_SYMBOLS = [
    "BTCUSDT", "ETHUSDT", "SOLUSDT", "BNBUSDT", "XRPUSDT", "ADAUSDT", "DOGEUSDT",
    "AVAXUSDT", "LINKUSDT", "DOTUSDT", "LTCUSDT", "TRXUSDT", "ATOMUSDT", "NEARUSDT",
    "UNIUSDT", "AAVEUSDT", "FILUSDT", "INJUSDT", "SUIUSDT", "TONUSDT",
]


def slice_d(d, a, b):
    return {k: v[a:b] for k, v in d.items()}


def day(ms: float):
    return datetime.fromtimestamp(ms / 1000, timezone.utc).date()


def backtest_symbol(sym, interval, a, out_dir):
    d = D.load(sym, interval, a.start)
    n = len(d["close"])
    if n < MIN_BARS:
        print(f"  {sym} {interval}: only {n} bars, skipped", flush=True)
        return None
    cut = int(n * a.split)
    train, test = slice_d(d, 0, cut), slice_d(d, cut, n)

    bh = E.run(test["close"], buy_and_hold(test), interval, a.fee)
    rows = [("buy & hold", "—", None, bh)]
    curves = {"buy & hold": bh.equity}
    for name, (fn, space) in STRATEGIES.items():
        best, best_p = None, None
        for p in grid(space):
            r = E.run(train["close"], fn(train, **p), interval, a.fee)
            if r.trades >= 5 and (best is None or r.sharpe > best.sharpe):
                best, best_p = r, p
        if best is None:
            continue
        te = E.run(test["close"], fn(d, **best_p)[cut:], interval, a.fee)
        rows.append((name, ", ".join(f"{k}={v}" for k, v in best_p.items()), best, te))
        curves[name] = te.equity
    rows[1:] = sorted(rows[1:], key=lambda r: r[3].total_return, reverse=True)

    t0, t1 = day(test["time"][0]), day(test["time"][-1])
    md = [
        f"## {sym}  (data from {day(d['time'][0])}, test {t0} → {t1})",
        "",
        "| strategy | params | train Sharpe | test return | test max DD | test Sharpe | trades | beats B&H? |",
        "|---|---|---:|---:|---:|---:|---:|:---:|",
    ]
    for name, p, tr, te in rows:
        r = te.row()
        beats = "—" if tr is None else ("✅" if te.total_return > bh.total_return else "❌")
        md.append(
            f"| {name} | {p} | {'—' if tr is None else f'{tr.sharpe:.2f}'} | {r['return_%']}% "
            f"| {r['max_dd_%']}% | {r['sharpe']} | {r['trades']} | {beats} |"
        )
    md += ["", f"![{sym}]({sym}.png)", ""]

    dates = [datetime.fromtimestamp(t / 1000, timezone.utc) for t in test["time"][1:]]
    fig, ax = plt.subplots(figsize=(10, 5))
    for k, eq in curves.items():
        ax.plot(dates, eq, lw=2.2 if k == "buy & hold" else 1.1, label=k,
                color="black" if k == "buy & hold" else None)
    ax.set_yscale("log")
    ax.set_title(f"Mara AI · {sym} {interval} · out-of-sample {t0} → {t1}")
    ax.set_ylabel("equity (log, start = 1)")
    ax.grid(alpha=0.3)
    ax.legend(fontsize=7, ncol=2)
    fig.tight_layout()
    fig.savefig(out_dir / f"{sym}.png", dpi=110)
    plt.close(fig)

    stats = [{
        "strategy": name, "symbol": sym, "interval": interval,
        "train_sharpe": tr.sharpe, "test_sharpe": te.sharpe,
        "test_ret": te.total_return, "bh_ret": bh.total_return, "test_dd": te.max_drawdown,
    } for name, _, tr, te in rows if tr is not None]
    return md, stats, bh.total_return


def summary(all_stats, a, elapsed):
    pct = lambda x: f"{x*100:+.1f}%"  # noqa: E731
    lines = [
        "# Mara AI — summary across all coins",
        "",
        f"Run: {datetime.now(timezone.utc):%Y-%m-%d %H:%M} UTC · data from {a.start} · "
        f"fee {a.fee*100:.2f}% per side · train/test {int(a.split*100)}/{100-int(a.split*100)} · "
        f"{len({s['symbol'] for s in all_stats})} coins · computed in {elapsed/60:.0f} min",
        "",
        "Each strategy: params picked on train, judged on unseen test data, vs buy & hold of the same coin.",
        "",
        "- **beats B&H** — share of coins where the strategy returned more than holding",
        "- **profitable** — share of coins where the strategy made money at all",
        "- **Sharpe decay** — median (train Sharpe − test Sharpe). Big number = curve-fitted",
        "",
    ]
    for interval in a.intervals:
        rows = [s for s in all_stats if s["interval"] == interval]
        if not rows:
            continue
        bh = st.median({s["symbol"]: s["bh_ret"] for s in rows}.values())
        lines += [
            f"## {interval}  ·  median buy & hold on test: {pct(bh)}  ·  "
            f"[details]({interval}/LEADERBOARD.md)",
            "",
            "| strategy | beats B&H | profitable | median test return | median max DD | Sharpe decay |",
            "|---|---:|---:|---:|---:|---:|",
        ]
        agg = []
        for name in STRATEGIES:
            r = [s for s in rows if s["strategy"] == name]
            if not r:
                continue
            agg.append((
                name,
                sum(s["test_ret"] > s["bh_ret"] for s in r) / len(r),
                sum(s["test_ret"] > 0 for s in r) / len(r),
                st.median(s["test_ret"] for s in r),
                st.median(s["test_dd"] for s in r),
                st.median(s["train_sharpe"] - s["test_sharpe"] for s in r),
                len(r),
            ))
        agg.sort(key=lambda x: x[3], reverse=True)
        for name, beat, prof, med, dd, decay, k in agg:
            lines.append(f"| {name} | {beat*100:.0f}% of {k} | {prof*100:.0f}% | {pct(med)} "
                         f"| {dd*100:.1f}% | {decay:.2f} |")
        lines.append("")
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--symbols", nargs="+", default=DEFAULT_SYMBOLS)
    ap.add_argument("--intervals", nargs="+", default=["1h", "4h", "1d"],
                    choices=list(E.BARS_PER_YEAR))
    ap.add_argument("--start", default="2021-01-01")
    ap.add_argument("--split", type=float, default=0.7)
    ap.add_argument("--fee", type=float, default=0.001)
    a = ap.parse_args()
    t_start = time.time()

    all_stats = []
    for interval in a.intervals:
        out_dir = OUT / interval
        out_dir.mkdir(parents=True, exist_ok=True)
        md = [
            f"# Mara AI — {interval} leaderboard",
            "",
            f"Data from {a.start} · fee {a.fee*100:.2f}% per side · params chosen on train "
            f"({int(a.split*100)}%), shown on unseen test. Sorted by test return.",
            "",
        ]
        for sym in a.symbols:
            t = time.time()
            try:
                res = backtest_symbol(sym, interval, a, out_dir)
            except Exception as e:  # keep the night run alive
                print(f"  {sym} {interval}: ERROR {e}", flush=True)
                continue
            if res:
                md += res[0]
                all_stats += res[1]
                print(f"  {sym} {interval}: done in {time.time()-t:.0f}s", flush=True)
        (out_dir / "LEADERBOARD.md").write_text("\n".join(md), encoding="utf-8")
        (OUT / "SUMMARY.md").write_text(summary(all_stats, a, time.time() - t_start),
                                        encoding="utf-8")
        print(f"{interval} finished", flush=True)
    print(f"ALL DONE in {(time.time()-t_start)/60:.1f} min", flush=True)


if __name__ == "__main__":
    main()
