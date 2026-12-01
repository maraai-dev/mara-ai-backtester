"""Download and cache OHLCV candles (spot or USDT-M futures) and futures funding
rates from the public Binance API. No keys needed."""
from __future__ import annotations

import csv
import time
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import requests

KLINES = {
    "spot": ("https://api.binance.com/api/v3/klines", 1000),
    "futures": ("https://fapi.binance.com/fapi/v1/klines", 1500),
}
FUNDING = "https://fapi.binance.com/fapi/v1/fundingRate"
CACHE = Path(__file__).resolve().parent.parent / "data"

INTERVAL_MS = {
    "15m": 900_000, "1h": 3_600_000, "4h": 14_400_000, "1d": 86_400_000,
}


def _ms(date: str) -> int:
    return int(datetime.strptime(date, "%Y-%m-%d").replace(tzinfo=timezone.utc).timestamp() * 1000)


def _get(url: str, params: dict) -> list:
    for attempt in range(5):
        try:
            r = requests.get(url, params=params, timeout=30)
            if r.status_code == 429 or r.status_code >= 500:
                raise requests.HTTPError(str(r.status_code))
            r.raise_for_status()
            return r.json()
        except (requests.RequestException, ValueError):
            if attempt == 4:
                raise
            time.sleep(2 ** attempt)
    return []


def fetch(symbol: str, interval: str, start: str, end: str | None = None,
          market: str = "spot") -> list[list]:
    url, limit = KLINES[market]
    start_ms = _ms(start)
    end_ms = _ms(end) if end else int(time.time() * 1000)
    rows: list[list] = []
    while start_ms < end_ms:
        batch = _get(url, {"symbol": symbol, "interval": interval,
                           "startTime": start_ms, "endTime": end_ms, "limit": limit})
        if not batch:
            break
        rows.extend(batch)
        start_ms = batch[-1][0] + INTERVAL_MS[interval]
        time.sleep(0.15)
    return rows


def load(symbol: str = "BTCUSDT", interval: str = "4h", start: str = "2021-01-01",
         end: str | None = None, market: str = "spot") -> dict[str, np.ndarray]:
    """Return dict of numpy arrays: time, open, high, low, close, volume. Cached as CSV."""
    CACHE.mkdir(exist_ok=True)
    tag = "" if market == "spot" else "F_"
    path = CACHE / f"{tag}{symbol}_{interval}_{start}_{end or 'now'}.csv"
    if not path.exists():
        rows = fetch(symbol, interval, start, end, market)
        with path.open("w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["time", "open", "high", "low", "close", "volume"])
            for k in rows:
                w.writerow([k[0], k[1], k[2], k[3], k[4], k[5]])
    data = np.genfromtxt(path, delimiter=",", names=True)
    # drop the last (possibly unfinished) candle
    return {name: np.atleast_1d(data[name])[:-1].astype(float) for name in data.dtype.names}


def funding(symbol: str, start: str = "2021-01-01") -> tuple[np.ndarray, np.ndarray]:
    """Historical funding rates of a USDT-M perpetual: (times_ms, rates). Cached."""
    CACHE.mkdir(exist_ok=True)
    path = CACHE / f"FUND_{symbol}_{start}.csv"
    if not path.exists():
        t = _ms(start)
        now = int(time.time() * 1000)
        rows = []
        while t < now:
            batch = _get(FUNDING, {"symbol": symbol, "startTime": t, "limit": 1000})
            if not batch:
                break
            rows += [(b["fundingTime"], b["fundingRate"]) for b in batch]
            t = batch[-1]["fundingTime"] + 1
            time.sleep(0.15)
        with path.open("w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["time", "rate"])
            w.writerows(rows)
    arr = np.genfromtxt(path, delimiter=",", skip_header=1, ndmin=2)
    if arr.size == 0:
        return np.array([]), np.array([])
    return arr[:, 0], arr[:, 1]


def funding_per_bar(bar_times: np.ndarray, interval: str, f_times: np.ndarray,
                    f_rates: np.ndarray) -> np.ndarray:
    """Sum of funding rates that settle inside each bar (bar i covers [t_i, t_i + interval))."""
    out = np.zeros(len(bar_times))
    if len(f_times) == 0:
        return out
    idx = np.searchsorted(bar_times, f_times, side="right") - 1
    ok = (idx >= 0) & (f_times < bar_times[-1] + INTERVAL_MS[interval])
    np.add.at(out, idx[ok], f_rates[ok])
    return out
