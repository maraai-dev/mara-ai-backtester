"""Download and cache OHLCV candles from Binance public API (no keys needed)."""
from __future__ import annotations

import csv
import time
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import requests

API = "https://api.binance.com/api/v3/klines"
CACHE = Path(__file__).resolve().parent.parent / "data"

INTERVAL_MS = {
    "15m": 900_000, "1h": 3_600_000, "4h": 14_400_000, "1d": 86_400_000,
}


def _ms(date: str) -> int:
    return int(datetime.strptime(date, "%Y-%m-%d").replace(tzinfo=timezone.utc).timestamp() * 1000)


def fetch(symbol: str, interval: str, start: str, end: str | None = None) -> list[list]:
    start_ms = _ms(start)
    end_ms = _ms(end) if end else int(time.time() * 1000)
    rows: list[list] = []
    while start_ms < end_ms:
        r = requests.get(API, params={
            "symbol": symbol, "interval": interval,
            "startTime": start_ms, "endTime": end_ms, "limit": 1000,
        }, timeout=30)
        r.raise_for_status()
        batch = r.json()
        if not batch:
            break
        rows.extend(batch)
        start_ms = batch[-1][0] + INTERVAL_MS[interval]
        time.sleep(0.2)
    return rows


def load(symbol: str = "BTCUSDT", interval: str = "4h", start: str = "2021-01-01",
         end: str | None = None) -> dict[str, np.ndarray]:
    """Return dict of numpy arrays: time, open, high, low, close, volume. Cached as CSV."""
    CACHE.mkdir(exist_ok=True)
    path = CACHE / f"{symbol}_{interval}_{start}_{end or 'now'}.csv"
    if not path.exists():
        rows = fetch(symbol, interval, start, end)
        with path.open("w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["time", "open", "high", "low", "close", "volume"])
            for k in rows:
                w.writerow([k[0], k[1], k[2], k[3], k[4], k[5]])
    data = np.genfromtxt(path, delimiter=",", names=True)
    # drop the last (possibly unfinished) candle
    return {name: data[name][:-1].astype(float) for name in data.dtype.names}
