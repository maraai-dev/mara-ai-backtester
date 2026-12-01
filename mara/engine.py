"""Vectorised long/flat backtest with fees and no look-ahead."""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np

BARS_PER_YEAR = {"15m": 35_040, "1h": 8_760, "4h": 2_190, "1d": 365}


@dataclass
class Result:
    equity: np.ndarray
    total_return: float
    cagr: float
    max_drawdown: float
    sharpe: float
    trades: int
    exposure: float

    def row(self) -> dict:
        return {
            "return_%": round(self.total_return * 100, 1),
            "cagr_%": round(self.cagr * 100, 1),
            "max_dd_%": round(self.max_drawdown * 100, 1),
            "sharpe": round(self.sharpe, 2),
            "trades": self.trades,
            "exposure_%": round(self.exposure * 100, 0),
        }


def run(close: np.ndarray, target: np.ndarray, interval: str = "4h",
        fee: float = 0.001) -> Result:
    """fee = one-way cost (0.1% = Binance spot taker). Position from bar i acts on bar i+1."""
    rets = np.diff(close) / close[:-1]
    pos = target[:-1]                      # decided at close of bar i, earns return of bar i+1
    changes = np.abs(np.diff(pos, prepend=0.0))
    strat = pos * rets - changes * fee
    equity = np.cumprod(1 + strat)

    years = len(rets) / BARS_PER_YEAR[interval]
    total = equity[-1] - 1
    cagr = equity[-1] ** (1 / years) - 1 if years > 0 and equity[-1] > 0 else -1.0
    peak = np.maximum.accumulate(equity)
    mdd = float(((equity - peak) / peak).min())
    sd = strat.std()
    sharpe = float(strat.mean() / sd * np.sqrt(BARS_PER_YEAR[interval])) if sd > 0 else 0.0
    trades = int((np.diff(pos, prepend=0.0) > 0).sum())
    return Result(equity, float(total), float(cagr), mdd, sharpe, trades, float(pos.mean()))
