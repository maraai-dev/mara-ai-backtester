# Changelog

## 2026-12-08 — Best hour to hold crypto?
- `seasonality.py`: weekday × hour return study on 20 coins (Binance spot 1h, 2021 → today)
- Checks consistency across coins, stability over time (first half vs second half) and a trade test after fees
- Results: [results/seasonality/SEASONALITY.md](results/seasonality/SEASONALITY.md), heatmap PNG and JSON
- Dashboard: new "Best hour" section with an interactive weekday × hour heatmap

## 2026-12-04 — Dashboard on GitHub Pages
- `docs/index.html`: one-page dashboard, no frameworks and no external scripts. Hand-built SVG charts with hover tooltips, light and dark themes, works on phones
- Live bot section: bot vs buy & hold, open positions, recent trades
- Walk-forward section: 1h / 4h / 1d switch, median return per strategy, and a coin explorer with equity curves for all 20 coins
- Skill-or-luck section: monkey test percentiles with 50% and 95% reference lines
- `site/build.py` collects the data into `docs/data/*.json`; the daily paper-bot workflow now rebuilds it, so the site updates itself
- `wf_run.py` and `monkey_run.py` also export JSON (summary, per-coin stats, downsampled equity curves)

## 2026-12-02 — Live paper bot
- `paper/bot.py`: forward test of `rsi_dip_in_trend` 1h on 20 coins with virtual money
- Daily GitHub Action processes every closed hourly candle since the last run and commits `state.json`, `trades.csv`, `equity.csv`, `STATUS.md` and the equity chart
- Monthly re-pick of parameters on the previous 6 months, same rule as the walk-forward backtest
- Coins without fresh spot data are paused automatically (TONUSDT: no Binance spot candles since Jun 2026)
- 5 new tests for the bot: no double-processing, entry/exit rules, fee math, state carried between runs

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
