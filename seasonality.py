"""Is there a best hour / weekday to hold crypto?

For 20 coins (Binance spot, 1h candles since 2021) we average the return of every
hour of the day and every weekday (UTC), then ask three honest questions:

1. Is the pattern consistent across coins?          (share of coins with the same sign)
2. Is it stable over time?                           (first half of history vs second half)
3. Would it survive trading costs?                   (best hours picked on the first half,
                                                      traded on the second, 0.1% per side)

Usage: python seasonality.py
"""
from __future__ import annotations

import json
import statistics as st
from datetime import datetime, timezone
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

from mara import data as D  # noqa: E402
from run import DEFAULT_SYMBOLS  # noqa: E402

OUT = Path(__file__).resolve().parent / "results" / "seasonality"
DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
FEE = 0.001
TOP_K = 4


def hourly(sym):
    d = D.load(sym, "1h", "2021-01-01")
    t, c = d["time"], d["close"]
    ok = np.diff(t) == D.INTERVAL_MS["1h"]                      # skip gaps in the data
    r = np.diff(np.log(c))[ok]
    ts = t[1:][ok]
    dt = ts.astype("datetime64[ms]")
    hour = ((ts // 3_600_000) % 24).astype(int)
    wday = ((dt.astype("datetime64[D]").view("int64") - 4) % 7).astype(int)   # 1970-01-01 was a Thursday
    return ts, r, hour, wday


def profile(r, key, n):
    return np.array([r[key == k].mean() if (key == k).any() else np.nan for k in range(n)])


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    per = {}
    for sym in DEFAULT_SYMBOLS:
        ts, r, hour, wday = hourly(sym)
        if len(r) < 24 * 365:
            continue
        half = len(r) // 2
        cell = wday * 24 + hour
        per[sym] = {
            "hour": profile(r, hour, 24), "wday": profile(r, wday, 7), "cell": profile(r, cell, 168),
            "hour_a": profile(r[:half], hour[:half], 24), "hour_b": profile(r[half:], hour[half:], 24),
            "wday_a": profile(r[:half], wday[:half], 7), "wday_b": profile(r[half:], wday[half:], 7),
            "r": r, "hour_arr": hour, "half": half,
            "t_hour": np.array([r[hour == k].mean() / (r[hour == k].std() / np.sqrt((hour == k).sum()))
                                for k in range(24)]),
        }
    coins = list(per)
    med = lambda key: np.nanmedian(np.array([per[s][key] for s in coins]), axis=0)  # noqa: E731
    share_pos = lambda key: np.mean(np.array([per[s][key] for s in coins]) > 0, axis=0)  # noqa: E731
    bp = 1e4

    hour_med, wday_med, cell_med = med("hour"), med("wday"), med("cell").reshape(7, 24)
    hour_pos, wday_pos = share_pos("hour"), share_pos("wday")
    corr_hour = float(np.corrcoef(med("hour_a"), med("hour_b"))[0, 1])
    corr_wday = float(np.corrcoef(med("wday_a"), med("wday_b"))[0, 1])
    sig = {s: int((np.abs(per[s]["t_hour"]) > 3.08).sum()) for s in coins}   # Bonferroni for 24 tests

    # trade it: best TOP_K hours chosen per coin on the first half, held on the second half
    trade = []
    for s in coins:
        p = per[s]
        best = np.argsort(p["hour_a"])[-TOP_K:]
        r_b, h_b = p["r"][p["half"]:], p["hour_arr"][p["half"]:]
        on = np.isin(h_b, best)
        gross = r_b[on].sum()
        blocks = int((np.diff(on.astype(int), prepend=0) == 1).sum())   # each entry = round trip
        net = gross + blocks * 2 * np.log(1 - FEE)
        trade.append({"symbol": s, "best_hours": sorted(int(h) for h in best),
                      "gross": float(np.expm1(gross)), "net": float(np.expm1(net)),
                      "hold": float(np.expm1(r_b.sum())), "round_trips": blocks})

    best_h, worst_h = int(np.argmax(hour_med)), int(np.argmin(hour_med))
    best_d, worst_d = int(np.argmax(wday_med)), int(np.argmin(wday_med))
    pct = lambda x: f"{x*100:+.1f}%"  # noqa: E731

    # ---- heatmap
    fig, ax = plt.subplots(figsize=(12, 3.8))
    lim = np.nanmax(np.abs(cell_med)) * bp
    im = ax.imshow(cell_med * bp, cmap="RdBu", vmin=-lim, vmax=lim, aspect="auto")
    ax.set_yticks(range(7), DAYS)
    ax.set_xticks(range(24), [f"{h:02d}" for h in range(24)], fontsize=8)
    ax.set_xlabel("hour (UTC)")
    ax.set_title("Mara AI · median hourly return across 20 coins, 2021 → 2026 (basis points)")
    fig.colorbar(im, ax=ax, label="bp per hour", fraction=0.025)
    fig.tight_layout()
    fig.savefig(OUT / "heatmap.png", dpi=120)
    plt.close(fig)

    net_med = st.median(t["net"] for t in trade)
    gross_med = st.median(t["gross"] for t in trade)
    hold_med = st.median(t["hold"] for t in trade)
    md = [
        "# Mara AI — is there a best hour or weekday for crypto?",
        "",
        f"Run: {datetime.now(timezone.utc):%Y-%m-%d %H:%M} UTC · {len(coins)} coins · Binance spot 1h candles, "
        "2021 → today · all times UTC · 1 bp = 0.01%",
        "",
        "![heatmap](heatmap.png)",
        "",
        "## Headline numbers",
        "",
        f"- **Best hour:** {best_h:02d}:00 UTC, median {hour_med[best_h]*bp:+.1f} bp, positive on "
        f"{hour_pos[best_h]*100:.0f}% of coins",
        f"- **Worst hour:** {worst_h:02d}:00 UTC, median {hour_med[worst_h]*bp:+.1f} bp, positive on "
        f"{hour_pos[worst_h]*100:.0f}% of coins",
        f"- **Best weekday:** {DAYS[best_d]} ({wday_med[best_d]*bp:+.1f} bp/h) · **worst:** {DAYS[worst_d]} "
        f"({wday_med[worst_d]*bp:+.1f} bp/h)",
        f"- **Stable over time?** Correlation of the hour profile between 2021-23 and 2024-26: "
        f"**{corr_hour:+.2f}** · weekday profile: **{corr_wday:+.2f}**",
        f"- **Statistically real?** Hours passing a strict test (|t| > 3.08, 24 tests) per coin: "
        f"median {st.median(sig.values()):.0f}, max {max(sig.values())} ({max(sig, key=sig.get)})",
        "",
        "## Can you trade it?",
        "",
        f"Each coin's best {TOP_K} hours were picked on the first half of history, then held only during "
        "those hours on the second half.",
        "",
        "| | median across coins |",
        "|---|---:|",
        f"| before fees | {pct(gross_med)} |",
        f"| **after 0.1% fee per side** | **{pct(net_med)}** |",
        f"| buy & hold, same period | {pct(hold_med)} |",
        "",
        "## Hour of day (UTC)",
        "",
        "| hour | median bp/h | coins positive |",
        "|---:|---:|---:|",
    ] + [f"| {h:02d} | {hour_med[h]*bp:+.2f} | {hour_pos[h]*100:.0f}% |" for h in range(24)] + [
        "",
        "## Weekday",
        "",
        "| day | median bp/h | coins positive |",
        "|---|---:|---:|",
    ] + [f"| {DAYS[k]} | {wday_med[k]*bp:+.2f} | {wday_pos[k]*100:.0f}% |" for k in range(7)] + [
        "",
        "## Trade test per coin",
        "",
        "| coin | best hours (picked on 1st half) | before fees | after fees | hold | round trips |",
        "|---|---|---:|---:|---:|---:|",
    ] + [f"| {t['symbol']} | {', '.join(f'{h:02d}' for h in t['best_hours'])} | {pct(t['gross'])} | "
         f"{pct(t['net'])} | {pct(t['hold'])} | {t['round_trips']} |" for t in trade]
    (OUT / "SEASONALITY.md").write_text("\n".join(md), encoding="utf-8")

    site = {
        "generated": f"{datetime.now(timezone.utc):%Y-%m-%d %H:%M}", "coins": len(coins), "days": DAYS,
        "cell": [[round(float(x) * bp, 2) for x in row] for row in cell_med],
        "hour": [round(float(x) * bp, 2) for x in hour_med], "hour_pos": [round(float(x), 2) for x in hour_pos],
        "wday": [round(float(x) * bp, 2) for x in wday_med], "wday_pos": [round(float(x), 2) for x in wday_pos],
        "corr_hour": round(corr_hour, 2), "corr_wday": round(corr_wday, 2),
        "trade": {"gross": round(gross_med, 4), "net": round(net_med, 4), "hold": round(hold_med, 4), "top_k": TOP_K},
    }
    (OUT / "seasonality.json").write_text(json.dumps(site, separators=(",", ":")), encoding="utf-8")
    print("\n".join(md[:24]))


if __name__ == "__main__":
    main()
