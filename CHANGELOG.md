# Changelog

## 2026-12-02 — Skill or luck?
- **Monkey test** (`monkey_run.py`, `mara/monkey.py`): each walk-forward winner is compared with 500 random bots that make the same trades with the same holding times at random moments. Results: [results/monkey/MONKEY_TEST.md](results/monkey/MONKEY_TEST.md)
- **Test suite** (`tests/`): no look-ahead check for all 13 strategies, next-bar execution, fee and funding accounting, monkey generator invariants
- **CI** on GitHub Actions for Python 3.11–3.13, plus badges in README
- Walk-forward curves now keep the positions they actually held

## 2026-12-01 — Walk-forward on perpetual futures
- USDT-M perps data + real historical funding from Binance
- 6 long/short strategies (`*_ls`)
- Monthly re-optimisation walk-forward, 2022 → Dec 2026, plus a strategy-selector bot
- Results: [results/walkforward/SUMMARY.md](results/walkforward/SUMMARY.md)

## 2026-12-01 — Night run
- 20 coins × 1h / 4h / 1d, 7 long-only strategies, train/test 70/30
- Summary across coins: [results/SUMMARY.md](results/SUMMARY.md)

## 2026-12-01 — First release
- Binance spot data loader with cache, vectorised long/flat engine, 5 strategies
