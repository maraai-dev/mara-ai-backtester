"""Walk-forward run on Binance USDT-M perpetuals, long-only vs long+short.

Usage:
  python wf_run.py                                   # 20 coins x 1h/4h/1d
  python wf_run.py --symbols BTCUSDT --intervals 4h  # quick
"""
from __future__ import annotations

import argparse
import json
import statistics as st
import time
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

from mara.walkforward import WINDOWS, run_symbol  # noqa: E402
from run import DEFAULT_SYMBOLS  # noqa: E402

OUT = Path(__file__).resolve().parent / "results" / "walkforward"
HOLD, BEST_LO, BEST_ALL = "buy & hold (perp)", "BEST long-only", "BEST long+short"
SITE_CURVES = [HOLD, "rsi_dip_in_trend", "ema_trend", "donchian", BEST_ALL]
CURVE_POINTS = 200


def jstats(s):
    return {k: round(float(v), 4) for k, v in s.items() if k != "beats"}


def day(ms):
    return datetime.fromtimestamp(ms / 1000, timezone.utc).date()


def pct(x):
    return f"{x*100:+.1f}%"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--symbols", nargs="+", default=DEFAULT_SYMBOLS)
    ap.add_argument("--intervals", nargs="+", default=["1h", "4h", "1d"], choices=list(WINDOWS))
    ap.add_argument("--start", default="2021-01-01")
    ap.add_argument("--fee", type=float, default=0.0005)
    a = ap.parse_args()
    t_start = time.time()
    site = {"fee": a.fee, "start": a.start, "intervals": {}}

    summary = [
        "# Mara AI — walk-forward on perpetual futures",
        "",
        "Every month the parameters are **re-picked using only past data**, then traded for the "
        "next month. The monthly pieces are stitched into one out-of-sample curve: this is how a "
        "bot would actually have run.",
        "",
        f"Binance USDT-M perps from {a.start} · taker fee {a.fee*100:.2f}% per side · "
        "**real historical funding** included (longs pay, shorts receive) · no leverage, no slippage.",
        "",
        "- `*_ls` strategies can go **short**; the rest are long or flat",
        "- **BEST long-only / BEST long+short**: each month pick whichever strategy+params had the best "
        "Sharpe over the training window (a simple strategy-selector bot)",
        "",
    ]

    for interval in a.intervals:
        tr, stp = WINDOWS[interval]
        out_dir = OUT / interval
        out_dir.mkdir(parents=True, exist_ok=True)
        per_sym = [f"# Walk-forward · {interval} · train {tr} bars, re-pick every {stp} bars", ""]
        stats: dict[str, list[dict]] = {}
        picks = Counter()
        funding_paid = []
        site_coins = {}
        for sym in a.symbols:
            t = time.time()
            try:
                res = run_symbol(sym, interval, a.start, a.fee)
            except Exception as e:  # keep the run alive
                print(f"  {sym} {interval}: ERROR {e}", flush=True)
                continue
            if res is None:
                print(f"  {sym} {interval}: not enough history, skipped", flush=True)
                continue
            curves, t0, t1, fund, _ = res
            funding_paid.append(fund)
            hold = curves[HOLD].stats()
            rows = []
            for name, c in curves.items():
                s = c.stats()
                s["beats"] = s["ret"] > hold["ret"]
                stats.setdefault(name, []).append(s)
                rows.append((name, s))
            picks.update(curves[BEST_ALL].picks)
            rows.sort(key=lambda r: r[1]["ret"], reverse=True)
            per_sym += [
                f"## {sym}  (out-of-sample {day(t0)} → {day(t1)})", "",
                "| strategy | return | CAGR | max DD | Sharpe |", "|---|---:|---:|---:|---:|",
            ]
            for name, s in rows:
                b = "**" if name in (HOLD, BEST_LO, BEST_ALL) else ""
                per_sym.append(f"| {b}{name}{b} | {pct(s['ret'])} | {pct(s['cagr'])} "
                               f"| {s['dd']*100:.1f}% | {s['sharpe']:.2f} |")
            top = [r[0] for r in rows if r[0] not in (HOLD, BEST_LO, BEST_ALL)][:2]
            per_sym += ["", f"![{sym}]({sym}.png)", ""]

            fig, ax = plt.subplots(figsize=(10, 5))
            for name in [HOLD, BEST_LO, BEST_ALL] + top:
                ax.plot(curves[name].equity, label=name,
                        lw=2.2 if name == HOLD else 1.3,
                        color={HOLD: "black", BEST_LO: "tab:blue", BEST_ALL: "tab:red"}.get(name))
            ax.set_yscale("log")
            ax.set_title(f"Mara AI · {sym} perp {interval} · walk-forward {day(t0)} → {day(t1)}")
            ax.set_xlabel(f"bars ({interval})")
            ax.set_ylabel("equity (log, start = 1)")
            ax.grid(alpha=0.3)
            ax.legend(fontsize=8)
            fig.tight_layout()
            fig.savefig(out_dir / f"{sym}.png", dpi=110)
            plt.close(fig)
            idx = np.linspace(0, len(curves[HOLD].rets) - 1, CURVE_POINTS).astype(int)
            site_coins[sym] = {
                "t0": str(day(t0)), "t1": str(day(t1)), "funding": round(fund, 4),
                "stats": {n: jstats(s) for n, s in rows},
                "curves": {n: [round(float(x), 4) for x in curves[n].equity[idx]]
                           for n in SITE_CURVES if n in curves},
            }
            print(f"  {sym} {interval}: done in {time.time()-t:.0f}s", flush=True)

        (out_dir / "LEADERBOARD.md").write_text("\n".join(per_sym), encoding="utf-8")
        if not stats:
            continue
        k = len(stats[HOLD])
        summary += [
            f"## {interval}  ·  {k} coins  ·  median buy & hold: {pct(st.median(s['ret'] for s in stats[HOLD]))}"
            f"  ·  median funding paid by a holder: {pct(st.median(funding_paid))}  ·  [details]({interval}/LEADERBOARD.md)",
            "",
            "| strategy | profitable | beats B&H | median return | median CAGR | median max DD | median Sharpe |",
            "|---|---:|---:|---:|---:|---:|---:|",
        ]
        order = sorted(stats, key=lambda n: st.median(s["ret"] for s in stats[n]), reverse=True)
        for name in order:
            ss = stats[name]
            b = "**" if name in (HOLD, BEST_LO, BEST_ALL) else ""
            beats = "—" if name == HOLD else f"{sum(s['beats'] for s in ss)}/{len(ss)}"
            summary.append(
                f"| {b}{name}{b} | {sum(s['ret'] > 0 for s in ss)}/{len(ss)} | {beats} "
                f"| {pct(st.median(s['ret'] for s in ss))} | {pct(st.median(s['cagr'] for s in ss))} "
                f"| {st.median(s['dd'] for s in ss)*100:.1f}% | {st.median(s['sharpe'] for s in ss):.2f} |")
        tot = sum(picks.values())
        site["intervals"][interval] = {
            "median_hold": round(st.median(s["ret"] for s in stats[HOLD]), 4),
            "median_funding": round(st.median(funding_paid), 4),
            "picks": {f: round(c / tot, 3) for f, c in picks.most_common(6)},
            "summary": [{"strategy": n, "coins": len(stats[n]),
                         "profitable": sum(s["ret"] > 0 for s in stats[n]),
                         "beats": sum(bool(s["beats"]) for s in stats[n]),
                         "ret": round(float(st.median(s["ret"] for s in stats[n])), 4),
                         "cagr": round(float(st.median(s["cagr"] for s in stats[n])), 4),
                         "dd": round(float(st.median(s["dd"] for s in stats[n])), 4),
                         "sharpe": round(float(st.median(s["sharpe"] for s in stats[n])), 3)}
                        for n in order],
            "coins": site_coins,
        }
        summary += ["", "What the long+short selector picked (share of months): " + ", ".join(
            f"{f} {c/tot*100:.0f}%" for f, c in picks.most_common(5)), ""]
        print(f"{interval} finished", flush=True)

    summary.insert(2, f"Run: {datetime.now(timezone.utc):%Y-%m-%d %H:%M} UTC · computed in "
                      f"{(time.time()-t_start)/60:.0f} min")
    summary.insert(3, "")
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "SUMMARY.md").write_text("\n".join(summary), encoding="utf-8")
    site["generated"] = f"{datetime.now(timezone.utc):%Y-%m-%d %H:%M}"
    (OUT / "walkforward.json").write_text(json.dumps(site, separators=(",", ":"), default=lambda o: o.item()), encoding="utf-8")
    print(f"ALL DONE in {(time.time()-t_start)/60:.1f} min", flush=True)


if __name__ == "__main__":
    main()
