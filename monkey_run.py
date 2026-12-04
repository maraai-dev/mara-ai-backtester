"""Run the monkey test on the walk-forward winners.

Usage:
  python monkey_run.py                      # default tests, 20 coins, 500 monkeys each
  python monkey_run.py --symbols BTCUSDT --monkeys 200
"""
from __future__ import annotations

import argparse
import json
import zlib
import statistics as st
import time
from datetime import datetime, timezone
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

from mara.monkey import holding_runs, percentile_vs_monkeys, random_positions, total_return  # noqa: E402
from mara.walkforward import run_symbol  # noqa: E402
from run import DEFAULT_SYMBOLS  # noqa: E402

OUT = Path(__file__).resolve().parent / "results" / "monkey"
TESTS = [  # (interval, strategy) — the walk-forward winners, plus the selector bot for contrast
    ("1h", "rsi_dip_in_trend"),
    ("4h", "ema_trend"),
    ("1d", "ema_trend"),
    ("4h", "BEST long+short"),
]


def pct(x):
    return f"{x*100:+.1f}%"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--symbols", nargs="+", default=DEFAULT_SYMBOLS)
    ap.add_argument("--monkeys", type=int, default=500)
    ap.add_argument("--start", default="2021-01-01")
    ap.add_argument("--fee", type=float, default=0.0005)
    a = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    t_start = time.time()

    md = [
        "# Mara AI — monkey test: skill or luck?",
        "",
        f"Run: {datetime.now(timezone.utc):%Y-%m-%d %H:%M} UTC · {a.monkeys} monkeys per coin",
        "",
        "For each coin we take the strategy's real walk-forward trades and build random bots "
        "that make **the same number of trades with the same holding times**, just at random "
        "moments. Same coin, same period, same fees and funding.",
        "",
        "- **percentile** — share of monkeys the strategy beat. 50% = coin-flip timing.",
        "- **≥95th** — coins where the strategy beat at least 95% of monkeys (unlikely to be luck).",
        "",
        "If the entry signal carried no information, you'd expect a median percentile near 50% "
        "and only ~1 coin in 20 above the 95th by chance.",
        "",
        "| interval | strategy | median percentile | coins ≥95th | coins ≤5th | median strategy | median monkey |",
        "|---|---|---:|---:|---:|---:|---:|",
    ]
    details = []
    cache = {}
    site = {"monkeys": a.monkeys, "tests": []}
    for interval, strat in TESTS:
        rows = []
        for sym in a.symbols:
            key = (sym, interval)
            if key not in cache:
                try:
                    cache[key] = run_symbol(sym, interval, a.start, a.fee)
                except Exception as e:
                    print(f"  {sym} {interval}: ERROR {e}", flush=True)
                    cache[key] = None
            res = cache[key]
            if res is None or strat not in res[0]:
                continue
            curve, ctx = res[0][strat], res[4]
            p, s_ret, m_ret = percentile_vs_monkeys(curve.pos, ctx["rets"], ctx["fund"], ctx["fee"],
                                                    a.monkeys, seed=zlib.crc32(sym.encode()))
            rows.append((sym, p, s_ret, m_ret, len(holding_runs(curve.pos))))
            print(f"  {interval} {strat} {sym}: beats {p*100:.0f}% of monkeys", flush=True)

            if sym == "BTCUSDT":
                rng = np.random.default_rng(1)
                runs = holding_runs(curve.pos)
                mk = [total_return(random_positions(runs, len(curve.pos), rng), ctx["rets"],
                                   ctx["fund"], ctx["fee"]) * 100 for _ in range(a.monkeys)]
                fig, ax = plt.subplots(figsize=(9, 4.5))
                ax.hist(mk, bins=40, color="#bbbbbb", edgecolor="white", label=f"{a.monkeys} random monkeys")
                ax.axvline(s_ret * 100, color="tab:red", lw=2.5, label=f"{strat}: {s_ret*100:+.0f}%")
                ax.set_title(f"Mara AI · BTCUSDT {interval} · {strat} vs monkeys "
                             f"(beats {p*100:.0f}%)")
                ax.set_xlabel("total out-of-sample return, %")
                ax.legend()
                fig.tight_layout()
                name = f"BTC_{interval}_{strat.replace(' ', '_').replace('+', 'and')}.png"
                fig.savefig(OUT / name, dpi=110)
                plt.close(fig)
                details.append(f"![{strat} {interval}]({name})")

        if not rows:
            continue
        ps = [r[1] for r in rows]
        md.append(
            f"| {interval} | {strat} | {st.median(ps)*100:.0f}% | {sum(p >= 0.95 for p in ps)}/{len(ps)} "
            f"| {sum(p <= 0.05 for p in ps)}/{len(ps)} | {pct(st.median(r[2] for r in rows))} "
            f"| {pct(st.median(r[3] for r in rows))} |")
        site["tests"].append({
            "interval": interval, "strategy": strat,
            "median_pct": round(st.median(ps), 3),
            "above95": sum(p >= 0.95 for p in ps), "below5": sum(p <= 0.05 for p in ps),
            "coins": [{"symbol": s_, "pct": round(p, 3), "ret": round(r, 4), "monkey": round(m, 4)}
                      for s_, p, r, m, _ in rows],
        })
        details += ["", f"### {interval} · {strat}", "",
                    "| coin | strategy | median monkey | beats monkeys | trades |",
                    "|---|---:|---:|---:|---:|"]
        details += [f"| {sym} | {pct(s)} | {pct(m)} | {p*100:.0f}% | {k} |"
                    for sym, p, s, m, k in sorted(rows, key=lambda r: -r[1])]

    md += ["", f"Computed in {(time.time()-t_start)/60:.0f} min.", "", "## Details", ""] + details
    (OUT / "MONKEY_TEST.md").write_text("\n".join(md), encoding="utf-8")
    site["generated"] = f"{datetime.now(timezone.utc):%Y-%m-%d %H:%M}"
    (OUT / "monkey.json").write_text(json.dumps(site, separators=(",", ":"), default=lambda o: o.item()), encoding="utf-8")
    print(f"ALL DONE in {(time.time()-t_start)/60:.1f} min", flush=True)


if __name__ == "__main__":
    main()
