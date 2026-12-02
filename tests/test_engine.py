"""Sanity tests. No network: everything runs on synthetic prices."""
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from mara import data as D  # noqa: E402
from mara import engine as E  # noqa: E402
from mara import indicators as ind  # noqa: E402
from mara.monkey import holding_runs, random_positions, total_return  # noqa: E402
from mara.strategies import LS_STRATEGIES, STRATEGIES, grid  # noqa: E402


def fake_market(n=1500, seed=7):
    rng = np.random.default_rng(seed)
    close = 100 * np.exp(np.cumsum(rng.normal(0, 0.02, n)))
    spread = np.abs(rng.normal(0, 0.01, n)) * close
    return {
        "time": np.arange(n, dtype=float) * 14_400_000,
        "open": close, "high": close + spread, "low": close - spread,
        "close": close, "volume": np.ones(n),
    }


ALL = {**STRATEGIES, **LS_STRATEGIES}


@pytest.mark.parametrize("name", sorted(ALL))
def test_no_lookahead(name):
    """Cutting off the future must not change any past signal."""
    fn, space = ALL[name]
    d = fake_market()
    for params in grid(space)[:3]:
        full = fn(d, **params)
        for cut in (400, 900, 1300):
            part = fn({k: v[:cut] for k, v in d.items()}, **params)
            np.testing.assert_allclose(part, full[:cut], err_msg=f"{name} {params} cut={cut}")


@pytest.mark.parametrize("name", sorted(ALL))
def test_positions_are_valid(name):
    fn, space = ALL[name]
    pos = fn(fake_market(), **grid(space)[0])
    allowed = {0.0, 1.0} if name in STRATEGIES else {-1.0, 0.0, 1.0}
    assert set(np.unique(pos)) <= allowed


def test_signal_trades_next_bar():
    """A signal at bar i must not earn bar i's own move."""
    close = np.array([100, 100, 110, 110, 110], float)
    target = np.array([0, 0, 1, 1, 1], float)     # signal appears at the close of the jump bar
    r = E.run(close, target, "1d", fee=0.0)
    assert r.total_return == pytest.approx(0.0)


def test_round_trip_costs_two_fees():
    close = np.full(10, 100.0)
    target = np.array([0, 1, 1, 1, 0, 0, 0, 0, 0, 0], float)
    r = E.run(close, target, "1d", fee=0.001)
    assert r.total_return == pytest.approx((1 - 0.001) ** 2 - 1)
    assert r.trades == 1


def test_short_receives_positive_funding():
    rets = np.zeros(5)
    fund = np.array([0, 0.001, 0, 0.001, 0])
    long_ = total_return(np.ones(5, np.int8), rets, fund, fee=0.0)
    short = total_return(-np.ones(5, np.int8), rets, fund, fee=0.0)
    assert long_ < 0 < short


def test_funding_lands_in_the_right_bar():
    bars = np.array([0, 100, 200, 300], float)
    f_t = np.array([50, 100, 250, 999], float)     # 999 is after the last bar ends
    f_r = np.array([0.1, 0.2, 0.3, 0.4])
    D.INTERVAL_MS["test"] = 100
    out = D.funding_per_bar(bars, "test", f_t, f_r)
    np.testing.assert_allclose(out, [0.1, 0.2, 0.3, 0.0])


def test_sma_matches_naive():
    x = np.arange(1, 21, dtype=float)
    out = ind.sma(x, 5)
    assert np.isnan(out[:4]).all()
    np.testing.assert_allclose(out[4:], [x[i - 4:i + 1].mean() for i in range(4, 20)])


def test_monkeys_keep_trade_count_and_exposure():
    rng = np.random.default_rng(0)
    pos = np.zeros(500, np.int8)
    pos[10:30] = 1
    pos[100:105] = 1
    pos[300:380] = -1
    runs = holding_runs(pos)
    for _ in range(50):
        mk = random_positions(runs, len(pos), rng)
        assert len(holding_runs(mk)) <= len(runs)   # same runs; neighbours may touch and merge
        assert np.abs(mk).sum() == np.abs(pos).sum()
        assert mk.sum() == pos.sum()
