"""Strategies return a target position per bar: 1 = long, 0 = flat.
The engine applies it on the NEXT bar, so a signal never sees its own future."""
from __future__ import annotations

from itertools import product

import numpy as np

from . import indicators as ind


def _shift(x: np.ndarray) -> np.ndarray:
    """Previous bar's value (so a breakout compares against levels known before the bar)."""
    out = np.full_like(x, np.nan)
    out[1:] = x[:-1]
    return out


def _hold(enter: np.ndarray, exit_: np.ndarray) -> np.ndarray:
    pos = np.zeros(len(enter))
    on = 0.0
    for i in range(len(enter)):
        if enter[i]:
            on = 1.0
        elif exit_[i]:
            on = 0.0
        pos[i] = on
    return pos


def buy_and_hold(d):
    return np.ones(len(d["close"]))


def sma_cross(d, fast: int, slow: int):
    f, s = ind.sma(d["close"], fast), ind.sma(d["close"], slow)
    return np.nan_to_num((f > s).astype(float))


def ema_trend(d, fast: int, slow: int):
    f, s = ind.ema(d["close"], fast), ind.ema(d["close"], slow)
    return np.nan_to_num((f > s).astype(float))


def donchian(d, entry: int, exit: int):
    c = d["close"]
    hi = _shift(ind.rolling_max(d["high"], entry))
    lo = _shift(ind.rolling_min(d["low"], exit))
    return _hold(c > hi, c < lo)


def rsi_revert(d, n: int, low: int, high: int):
    r = ind.rsi(d["close"], n)
    return _hold(r < low, r > high)


def bollinger_revert(d, n: int, k: float):
    c = d["close"]
    m, sd = ind.sma(c, n), ind.rolling_std(c, n)
    return _hold(c < m - k * sd, c > m)


def macd(d, fast: int, slow: int, signal: int):
    c = d["close"]
    line = ind.ema(c, fast) - ind.ema(c, slow)
    sig = np.full_like(line, np.nan)
    ok = ~np.isnan(line)
    if ok.sum() > signal:
        sig[ok] = ind.ema(line[ok], signal)
    return np.nan_to_num((line > sig).astype(float))


def rsi_dip_in_trend(d, trend: int, n: int, low: int, high: int):
    """Buy RSI dips only while price is above a long SMA; exit on RSI recovery or trend loss."""
    c = d["close"]
    up = c > ind.sma(c, trend)
    r = ind.rsi(c, n)
    return _hold(up & (r < low), (~up) | (r > high))


STRATEGIES = {
    "macd": (macd, {"fast": [8, 12], "slow": [21, 26, 34], "signal": [5, 9]}),
    "rsi_dip_in_trend": (rsi_dip_in_trend, {"trend": [100, 200], "n": [7, 14],
                                            "low": [30, 40], "high": [60, 70]}),
    "sma_cross": (sma_cross, {"fast": [5, 10, 20, 30], "slow": [50, 100, 150, 200]}),
    "ema_trend": (ema_trend, {"fast": [8, 12, 21], "slow": [34, 55, 89, 144]}),
    "donchian": (donchian, {"entry": [20, 40, 55, 80], "exit": [10, 20, 30]}),
    "rsi_revert": (rsi_revert, {"n": [7, 14, 21], "low": [20, 25, 30], "high": [55, 65, 75]}),
    "bollinger_revert": (bollinger_revert, {"n": [20, 30, 50], "k": [1.5, 2.0, 2.5]}),
}


# ---------------------------------------------------------------------------
# Long / short versions (for perpetual futures): +1 long, -1 short, 0 flat.
# ---------------------------------------------------------------------------

def _hold3(go_long, go_short, exit_long, exit_short) -> np.ndarray:
    pos = np.zeros(len(go_long))
    on = 0.0
    for i in range(len(go_long)):
        if go_long[i]:
            on = 1.0
        elif go_short[i]:
            on = -1.0
        elif (on > 0 and exit_long[i]) or (on < 0 and exit_short[i]):
            on = 0.0
        pos[i] = on
    return pos


def _sign_of(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    return np.nan_to_num(np.sign(a - b))


def sma_ls(d, fast: int, slow: int):
    c = d["close"]
    return _sign_of(ind.sma(c, fast), ind.sma(c, slow))


def ema_ls(d, fast: int, slow: int):
    c = d["close"]
    return _sign_of(ind.ema(c, fast), ind.ema(c, slow))


def macd_ls(d, fast: int, slow: int, signal: int):
    c = d["close"]
    line = ind.ema(c, fast) - ind.ema(c, slow)
    sig = np.full_like(line, np.nan)
    ok = ~np.isnan(line)
    if ok.sum() > signal:
        sig[ok] = ind.ema(line[ok], signal)
    return _sign_of(line, sig)


def donchian_ls(d, entry: int, exit: int):
    c = d["close"]
    hi_e, lo_e = _shift(ind.rolling_max(d["high"], entry)), _shift(ind.rolling_min(d["low"], entry))
    hi_x, lo_x = _shift(ind.rolling_max(d["high"], exit)), _shift(ind.rolling_min(d["low"], exit))
    return _hold3(c > hi_e, c < lo_e, c < lo_x, c > hi_x)


def rsi_ls(d, n: int, band: int):
    """Long when RSI < 50-band, short when RSI > 50+band, flat when RSI crosses back to 50."""
    r = ind.rsi(d["close"], n)
    return _hold3(r < 50 - band, r > 50 + band, r > 50, r < 50)


def bollinger_ls(d, n: int, k: float):
    c = d["close"]
    m, sd = ind.sma(c, n), ind.rolling_std(c, n)
    return _hold3(c < m - k * sd, c > m + k * sd, c > m, c < m)


LS_STRATEGIES = {
    "sma_ls": (sma_ls, {"fast": [5, 10, 20, 30], "slow": [50, 100, 150, 200]}),
    "ema_ls": (ema_ls, {"fast": [8, 12, 21], "slow": [34, 55, 89, 144]}),
    "macd_ls": (macd_ls, {"fast": [8, 12], "slow": [21, 26, 34], "signal": [5, 9]}),
    "donchian_ls": (donchian_ls, {"entry": [20, 40, 55, 80], "exit": [10, 20, 30]}),
    "rsi_ls": (rsi_ls, {"n": [7, 14, 21], "band": [15, 20, 25, 30]}),
    "bollinger_ls": (bollinger_ls, {"n": [20, 30, 50], "k": [1.5, 2.0, 2.5]}),
}


def grid(params: dict) -> list[dict]:
    keys = list(params)
    combos = [dict(zip(keys, v)) for v in product(*params.values())]
    return [c for c in combos if not ("fast" in c and c["fast"] >= c["slow"])]
