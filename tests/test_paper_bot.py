"""Paper bot decision logic on synthetic candles (no network)."""
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from paper.bot import FEE, HOUR, step  # noqa: E402

P = {"trend": 200, "n": 14, "low": 30, "high": 70}


def coin(last_time=0, last_close=100.0):
    return {"symbol": "TEST", "pos": 0, "equity": 1.0, "entry_time": None, "entry_price": None,
            "last_time": last_time, "last_close": last_close}


def test_ignores_candles_already_processed():
    c = coin(last_time=5 * HOUR, last_close=100)
    times = np.arange(6) * HOUR                     # all <= last_time
    closed = step(c, times, np.full(6, 50.0), np.ones(6, bool), np.zeros(6), P)
    assert closed == [] and c["pos"] == 0 and c["equity"] == 1.0


def test_buy_dip_then_sell_on_recovery():
    times = np.arange(1, 5) * HOUR
    closes = np.array([100.0, 110.0, 121.0, 121.0])
    up = np.ones(4, bool)
    rsi = np.array([20, 50, 80, 50])                # dip -> hold -> overbought -> flat
    c = coin()
    closed = step(c, times, closes, up, rsi, P)
    assert len(closed) == 1 and c["pos"] == 0
    t = closed[0]
    assert t["entry_price"] == 100 and t["exit_price"] == 121
    assert t["pnl_pct"] == pytest.approx((1.21 * (1 - FEE) ** 2 - 1) * 100, abs=1e-3)
    assert c["equity"] == pytest.approx(1.21 * (1 - FEE) ** 2)


def test_no_entry_against_the_trend():
    c = coin()
    step(c, np.arange(1, 4) * HOUR, np.array([90.0, 80, 70]), np.zeros(3, bool), np.full(3, 10.0), P)
    assert c["pos"] == 0 and c["equity"] == 1.0


def test_trend_break_closes_position():
    c = coin()
    closed = step(c, np.arange(1, 4) * HOUR, np.array([100.0, 95, 90]),
                  np.array([True, False, False]), np.array([20, 40, 40]), P)
    assert len(closed) == 1 and closed[0]["exit_price"] == 95


def test_state_carries_over_between_runs():
    """Two daily runs give the same result as one long run."""
    times = np.arange(1, 9) * HOUR
    closes = np.array([100, 98, 101, 105, 103, 108, 112, 111], float)
    up = np.ones(8, bool)
    rsi = np.array([25, 40, 45, 60, 50, 65, 75, 60])
    one = coin()
    step(one, times, closes, up, rsi, P)
    two = coin()
    step(two, times[:4], closes[:4], up[:4], rsi[:4], P)
    step(two, times, closes, up, rsi, P)          # second run sees the whole window again
    assert two["equity"] == pytest.approx(one["equity"]) and two["pos"] == one["pos"]
