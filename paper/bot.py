"""Mara AI paper-trading bot: a live forward test of the walk-forward winner.

Strategy: `rsi_dip_in_trend` on 1h candles, long or flat, 20 coins, equal weight,
Binance spot prices, 0.1% fee per side. Virtual money only, no exchange keys.

How it stays honest
- Params for each coin are picked on the 1st run of every month, using only the
  previous 6 months (4380 h), exactly like the walk-forward backtest. They are
  committed to state.json BEFORE the month is traded.
- The bot runs once a day on GitHub Actions and walks through every hourly candle
  that closed since its last run. Each decision uses only candles up to that hour.
  The resulting trades are committed, so history cannot be edited quietly.
- It starts with no history: the record begins on the day the bot went live.

Usage: python paper/bot.py
"""
from __future__ import annotations

import csv
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import requests

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from mara import indicators as ind  # noqa: E402
from mara.strategies import STRATEGIES, grid  # noqa: E402

API = "https://data-api.binance.vision/api/v3/klines"   # public mirror, reachable from CI
DIR = ROOT / "paper"
STATE, TRADES, EQUITY = DIR / "state.json", DIR / "trades.csv", DIR / "equity.csv"
STATUS, CHART, MSG = DIR / "STATUS.md", DIR / "equity.png", DIR / ".commit_msg"

SYMBOLS = [
    "BTCUSDT", "ETHUSDT", "SOLUSDT", "BNBUSDT", "XRPUSDT", "ADAUSDT", "DOGEUSDT",
    "AVAXUSDT", "LINKUSDT", "DOTUSDT", "LTCUSDT", "TRXUSDT", "ATOMUSDT", "NEARUSDT",
    "UNIUSDT", "AAVEUSDT", "FILUSDT", "INJUSDT", "SUIUSDT", "TONUSDT",
]
STRATEGY = "rsi_dip_in_trend"
HOUR = 3_600_000
FEE = 0.001
TRAIN = 4380
WARMUP = 300
STALE_HOURS = 3
TRADE_FIELDS = ["symbol", "entry_time", "entry_price", "exit_time", "exit_price", "pnl_pct", "bars"]


# ---------------------------------------------------------------- data
def klines(symbol: str, n: int) -> dict[str, np.ndarray]:
    """Last n CLOSED 1h candles."""
    now = int(time.time() * 1000)
    rows, end = [], now
    while len(rows) < n:
        for attempt in range(5):
            try:
                r = requests.get(API, params={"symbol": symbol, "interval": "1h",
                                              "endTime": end, "limit": 1000}, timeout=30)
                r.raise_for_status()
                batch = r.json()
                break
            except (requests.RequestException, ValueError):
                if attempt == 4:
                    raise
                time.sleep(2 ** attempt)
        if not batch:
            break
        rows = batch + rows
        end = batch[0][0] - 1
        if len(batch) < 1000:
            break
        time.sleep(0.1)
    rows = [k for k in rows if k[6] < now][-n:]          # closed candles only
    a = np.array([[k[0], k[2], k[3], k[4]] for k in rows], dtype=float).reshape(-1, 4)
    return {"time": a[:, 0], "high": a[:, 1], "low": a[:, 2], "close": a[:, 3]}


# ---------------------------------------------------------------- strategy
def pick_params(d: dict) -> dict:
    """Best Sharpe over the last TRAIN bars, same rule as the walk-forward backtest."""
    fn, space = STRATEGIES[STRATEGY]
    rets = np.diff(d["close"]) / d["close"][:-1]
    best, best_s = None, -np.inf
    for p in grid(space):
        pos = fn(d, **p)[:-1]
        ch = np.abs(np.diff(pos, prepend=0.0))
        r = (pos * rets - ch * FEE)[-TRAIN:]
        trades = (np.diff(pos[-TRAIN:], prepend=0.0) > 0).sum()
        if r.std() > 0 and trades >= 3 and r.mean() / r.std() > best_s:
            best, best_s = p, r.mean() / r.std()
    return best or {"trend": 200, "n": 14, "low": 30, "high": 70}


def indicators(d: dict, p: dict):
    c = d["close"]
    return c > ind.sma(c, p["trend"]), ind.rsi(c, p["n"])


def step(coin: dict, times, closes, up, rsi, p: dict) -> list[dict]:
    """Walk through candles newer than coin['last_time'], one hour at a time.
    Mutates coin (pos, equity, entry, last_time, last_close); returns closed trades."""
    closed = []
    for i in np.flatnonzero(times > coin["last_time"]):
        ret = closes[i] / coin["last_close"] - 1
        coin["equity"] *= 1 + coin["pos"] * ret               # earn this hour with last decision
        t, c = int(times[i]), float(closes[i])
        if coin["pos"] == 0 and up[i] and rsi[i] < p["low"]:
            coin.update(pos=1, entry_time=t, entry_price=c)
            coin["equity"] *= 1 - FEE
        elif coin["pos"] == 1 and ((not up[i]) or rsi[i] > p["high"]):
            coin["equity"] *= 1 - FEE
            closed.append({
                "symbol": coin["symbol"], "entry_time": iso(coin["entry_time"]),
                "entry_price": coin["entry_price"], "exit_time": iso(t), "exit_price": c,
                "pnl_pct": round(((c / coin["entry_price"]) * (1 - FEE) ** 2 - 1) * 100, 3),
                "bars": int((t - coin["entry_time"]) // HOUR),
            })
            coin.update(pos=0, entry_time=None, entry_price=None)
        coin["last_time"], coin["last_close"] = t, c
    return closed


def iso(ms) -> str:
    return datetime.fromtimestamp(ms / 1000, timezone.utc).strftime("%Y-%m-%d %H:%M")


# ---------------------------------------------------------------- run
def main():
    now = datetime.now(timezone.utc)
    month = now.strftime("%Y-%m")
    state = json.loads(STATE.read_text()) if STATE.exists() else {
        "started": now.strftime("%Y-%m-%d %H:%M"), "strategy": STRATEGY, "coins": {}}
    new_trades, notes = [], []

    for sym in SYMBOLS:
        coin = state["coins"].get(sym)
        need_params = coin is None or coin.get("month") != month
        hours_missing = 0 if coin is None else int((now.timestamp() * 1000 - coin["last_time"]) // HOUR)
        n = TRAIN + WARMUP if need_params else max(1000, hours_missing + WARMUP)
        try:
            d = klines(sym, n)
        except Exception as e:
            notes.append(f"{sym}: data error ({e.__class__.__name__}), skipped this run")
            continue
        if len(d["close"]) < WARMUP or (now.timestamp() * 1000 - d["time"][-1]) > STALE_HOURS * HOUR + HOUR:
            notes.append(f"{sym}: no fresh spot data on Binance (delisted?), skipped")
            if coin:
                coin["stale"] = True
            continue

        if coin is None:                      # first sight: start flat at the latest close
            coin = state["coins"][sym] = {
                "symbol": sym, "pos": 0, "equity": 1.0, "entry_time": None, "entry_price": None,
                "last_time": int(d["time"][-1]), "last_close": float(d["close"][-1]),
                "start_price": float(d["close"][-1]),
            }
        coin["stale"] = False
        if need_params:
            coin["params"], coin["month"] = pick_params(d), month
        up, rsi = indicators(d, coin["params"])
        new_trades += step(coin, d["time"], d["close"], up, rsi, coin["params"])
        time.sleep(0.05)

    STATE.write_text(json.dumps(state, indent=1), encoding="utf-8")
    write_trades(new_trades)
    port, bh, n_open, n_coins = portfolio(state)
    write_equity(now, port, bh, n_open, n_coins)
    write_status(state, now, notes)
    chart()
    total = len(read_trades())
    MSG.write_text(
        f"Paper bot {now:%Y-%m-%d}: portfolio {fmt(port)} vs hold {fmt(bh)}, "
        f"{n_open} open, {len(new_trades)} closed today\n\n"
        f"Strategy {STRATEGY} 1h, {n_coins} coins, live since {state['started']} UTC.\n"
        f"Closed trades so far: {total}.\n" + "".join(f"- {x}\n" for x in notes), encoding="utf-8")
    print(MSG.read_text(encoding="utf-8"))


def portfolio(state):
    coins = [c for c in state["coins"].values() if not c.get("stale")]
    if not coins:
        return 1.0, 1.0, 0, 0
    port = float(np.mean([c["equity"] for c in coins]))
    bh = float(np.mean([c["last_close"] / c["start_price"] for c in coins]))
    return port, bh, sum(c["pos"] for c in coins), len(coins)


def fmt(x):
    return f"{(x - 1) * 100:+.2f}%"


def read_trades():
    if not TRADES.exists():
        return []
    with TRADES.open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def write_trades(rows):
    new = not TRADES.exists()
    with TRADES.open("a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=TRADE_FIELDS)
        if new:
            w.writeheader()
        w.writerows(rows)


def write_equity(now, port, bh, n_open, n_coins):
    new = not EQUITY.exists()
    with EQUITY.open("a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["time_utc", "portfolio", "buy_hold", "open_positions", "coins"])
        w.writerow([now.strftime("%Y-%m-%d %H:%M"), round(port, 6), round(bh, 6), n_open, n_coins])


def write_status(state, now, notes):
    port, bh, n_open, n_coins = portfolio(state)
    trades = read_trades()
    wins = [t for t in trades if float(t["pnl_pct"]) > 0]
    started = datetime.strptime(state["started"], "%Y-%m-%d %H:%M").replace(tzinfo=timezone.utc)
    lines = [
        "# 🤖 Mara AI paper bot: live forward test",
        "",
        f"**Strategy:** `{STRATEGY}` on 1h · long or flat · {n_coins} coins, equal weight · "
        f"Binance spot prices · fee {FEE*100:.1f}% per side · virtual money",
        "",
        f"Live since **{state['started']} UTC** ({(now - started).days} days) · last update {now:%Y-%m-%d %H:%M} UTC",
        "",
        "| | bot | buy & hold same coins |",
        "|---|---:|---:|",
        f"| return since start | **{fmt(port)}** | {fmt(bh)} |",
        f"| open positions | {n_open} / {n_coins} | {n_coins} / {n_coins} |",
        f"| closed trades | {len(trades)} | — |",
        f"| win rate | {len(wins) / len(trades) * 100:.0f}% | — |" if trades else "| win rate | — | — |",
        "",
        "![equity](equity.png)" if EQUITY.exists() and len(EQUITY.read_text().splitlines()) > 2 else
        "_Equity chart appears after the second daily run._",
        "",
        "## Open positions",
        "",
    ]
    open_ = [c for c in state["coins"].values() if c["pos"] == 1]
    if open_:
        lines += ["| coin | since (UTC) | entry | last | unrealised |", "|---|---|---:|---:|---:|"]
        lines += [f"| {c['symbol']} | {iso(c['entry_time'])} | {c['entry_price']:g} | {c['last_close']:g} "
                  f"| {(c['last_close'] / c['entry_price'] - 1) * 100:+.2f}% |" for c in open_]
    else:
        lines.append("None right now: waiting for RSI dips inside an uptrend.")
    lines += ["", "## Last 15 closed trades", ""]
    if trades:
        lines += ["| coin | entry (UTC) | exit (UTC) | hours | P&L |", "|---|---|---|---:|---:|"]
        lines += [f"| {t['symbol']} | {t['entry_time']} | {t['exit_time']} | {t['bars']} | {float(t['pnl_pct']):+.2f}% |"
                  for t in trades[-15:][::-1]]
    else:
        lines.append("No closed trades yet.")
    lines += ["", "## This month's parameters (picked on the previous 6 months only)", "",
              "| coin | trend SMA | RSI period | buy below | sell above |", "|---|---:|---:|---:|---:|"]
    for c in state["coins"].values():
        p = c.get("params") or {}
        flag = " (no fresh data, paused)" if c.get("stale") else ""
        lines.append(f"| {c['symbol']}{flag} | {p.get('trend')} | {p.get('n')} | {p.get('low')} | {p.get('high')} |")
    if notes:
        lines += ["", "## Notes from the last run", ""] + [f"- {x}" for x in notes]
    lines += ["", "Full history: [trades.csv](trades.csv) · [equity.csv](equity.csv) · "
              "state the bot runs on: [state.json](state.json)"]
    STATUS.write_text("\n".join(lines), encoding="utf-8")


def chart():
    with EQUITY.open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    if len(rows) < 2:
        return
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    t = [datetime.strptime(r["time_utc"], "%Y-%m-%d %H:%M") for r in rows]
    fig, ax = plt.subplots(figsize=(10, 4.5))
    ax.plot(t, [(float(r["portfolio"]) - 1) * 100 for r in rows], color="tab:red", lw=2, label="Mara AI bot")
    ax.plot(t, [(float(r["buy_hold"]) - 1) * 100 for r in rows], color="black", lw=1.3, label="buy & hold")
    ax.axhline(0, color="#999", lw=0.8)
    ax.set_ylabel("return since start, %")
    ax.set_title("Mara AI paper bot · live forward test")
    ax.grid(alpha=0.3)
    ax.legend()
    fig.autofmt_xdate()
    fig.tight_layout()
    fig.savefig(CHART, dpi=110)
    plt.close(fig)


if __name__ == "__main__":
    main()
