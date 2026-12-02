"""Monkey test: is a strategy's out-of-sample result skill or luck?

For a strategy's actual walk-forward positions we build N random "monkey" bots that
trade the SAME coin over the SAME period with the SAME number of trades and the SAME
holding times, only placed at random moments. Same fees, same funding.

If the strategy beats ~95%+ of monkeys, its timing probably carries real information.
If it sits near the 50th percentile, the result is mostly market drift + luck."""
from __future__ import annotations

import numpy as np


def holding_runs(pos: np.ndarray) -> list[tuple[int, int]]:
    """Return (sign, length) of every non-flat run in a position series."""
    runs = []
    i, n = 0, len(pos)
    while i < n:
        if pos[i] == 0:
            i += 1
            continue
        j = i
        while j < n and pos[j] == pos[i]:
            j += 1
        runs.append((int(pos[i]), j - i))
        i = j
    return runs


def random_positions(runs: list[tuple[int, int]], n: int, rng: np.random.Generator) -> np.ndarray:
    """Place the same runs (shuffled) at random non-overlapping spots in n bars."""
    pos = np.zeros(n, dtype=np.int8)
    if not runs:
        return pos
    order = rng.permutation(len(runs))
    busy = sum(length for _, length in runs)
    free = max(n - busy, 0)
    # random split of the free bars into len(runs)+1 gaps
    cuts = np.sort(rng.integers(0, free + 1, size=len(runs)))
    gaps = np.diff(np.concatenate([[0], cuts, [free]]))
    t = 0
    for k, idx in enumerate(order):
        t += gaps[k]
        sign, length = runs[idx]
        pos[t:t + length] = sign
        t += length
    return pos


def total_return(pos: np.ndarray, rets: np.ndarray, fund: np.ndarray, fee: float) -> float:
    p = pos.astype(float)
    ch = np.abs(np.diff(p, prepend=0.0))
    r = p * rets - ch * fee - p * fund
    return float(np.exp(np.log1p(np.clip(r, -0.999999, None)).sum()) - 1)


def percentile_vs_monkeys(pos, rets, fund, fee, n_monkeys=500, seed=0):
    """Share of monkeys the strategy beat (0..1), strategy return, median monkey return."""
    rng = np.random.default_rng(seed)
    runs = holding_runs(pos)
    strat = total_return(pos, rets, fund, fee)
    monkeys = np.array([total_return(random_positions(runs, len(pos), rng), rets, fund, fee)
                        for _ in range(n_monkeys)])
    return float((monkeys < strat).mean()), strat, float(np.median(monkeys))
