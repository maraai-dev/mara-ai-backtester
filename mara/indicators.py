"""Minimal indicator set on numpy arrays. Values before warm-up are NaN."""
from __future__ import annotations

import numpy as np
from numpy.lib.stride_tricks import sliding_window_view as _win


def _rolling(x: np.ndarray, n: int, fn) -> np.ndarray:
    out = np.full_like(x, np.nan)
    if n <= len(x):
        out[n - 1:] = fn(_win(x, n), axis=-1)
    return out


def sma(x: np.ndarray, n: int) -> np.ndarray:
    out = np.full_like(x, np.nan)
    if n <= len(x):
        c = np.cumsum(np.insert(x, 0, 0.0))
        out[n - 1:] = (c[n:] - c[:-n]) / n
    return out


def ema(x: np.ndarray, n: int) -> np.ndarray:
    out = np.full_like(x, np.nan)
    if n > len(x):
        return out
    a = 2 / (n + 1)
    v = x[:n].mean()
    out[n - 1] = v
    for i in range(n, len(x)):
        v = a * x[i] + (1 - a) * v
        out[i] = v
    return out


def rsi(x: np.ndarray, n: int = 14) -> np.ndarray:
    d = np.diff(x, prepend=x[0])
    up, dn = np.clip(d, 0, None), np.clip(-d, 0, None)
    out = np.full_like(x, np.nan)
    if n >= len(x):
        return out
    au, ad = up[1:n + 1].mean(), dn[1:n + 1].mean()
    for i in range(n, len(x)):
        if i > n:
            au = (au * (n - 1) + up[i]) / n
            ad = (ad * (n - 1) + dn[i]) / n
        out[i] = 100.0 if ad == 0 else 100 - 100 / (1 + au / ad)
    return out


def rolling_max(x: np.ndarray, n: int) -> np.ndarray:
    return _rolling(x, n, np.max)


def rolling_min(x: np.ndarray, n: int) -> np.ndarray:
    return _rolling(x, n, np.min)


def rolling_std(x: np.ndarray, n: int) -> np.ndarray:
    return _rolling(x, n, np.std)
