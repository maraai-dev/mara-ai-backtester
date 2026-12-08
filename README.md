# Mara AI · Backtester

[![tests](https://github.com/maraai-dev/mara-ai-backtester/actions/workflows/tests.yml/badge.svg)](https://github.com/maraai-dev/mara-ai-backtester/actions/workflows/tests.yml)
![python](https://img.shields.io/badge/python-3.11%20%7C%203.12%20%7C%203.13-blue)
![data](https://img.shields.io/badge/data-Binance%20spot%20%2B%20perps-f0b90b)
![coins](https://img.shields.io/badge/coins-20-informational)

Simple, honest crypto strategy backtests on real Binance data.

### 🌐 Dashboard: **[maraai-dev.github.io/mara-ai-backtester](https://maraai-dev.github.io/mara-ai-backtester/)**
Live paper bot, walk-forward results for every coin and the skill-or-luck test as interactive charts. Updates every day.

Most "this strategy made 400%" posts are curve-fitted: parameters tuned on the same data they are shown on. This repo does it the other way:

1. **Train** (first 70% of history) — pick the best parameters for each strategy.
2. **Test** (last 30%) — run those exact parameters on data they never saw.
3. Compare with plain **buy & hold**. Fees included (0.1% per side).

👉 **Latest results: [results/SUMMARY.md](results/SUMMARY.md)** (per-coin tables and charts: [1h](results/1h/LEADERBOARD.md) · [4h](results/4h/LEADERBOARD.md) · [1d](results/1d/LEADERBOARD.md))

## 🤖 Live paper bot

👉 **[paper/STATUS.md](paper/STATUS.md)**: open positions, closed trades, bot vs buy & hold, updated every day.

Backtests can always be tuned after the fact. A forward test can't. The winner of the walk-forward (`rsi_dip_in_trend`, 1h) now runs live on virtual money:

- 20 coins, equal weight, long or flat, Binance spot prices, 0.1% fee per side
- parameters re-picked on the 1st of each month from the previous 6 months only, and committed before the month is traded
- once a day a [GitHub Action](.github/workflows/paper-bot.yml) walks through every hourly candle since the last run, makes its trades and **commits the journal**, so the history can't be edited quietly
- no exchange keys, no real money

## ⏰ Is there a best hour to hold crypto?

👉 **[results/seasonality/SEASONALITY.md](results/seasonality/SEASONALITY.md)**

![weekday x hour heatmap](results/seasonality/heatmap.png)

20 coins, every hour since 2021. The pattern looks real: **21:00 UTC** is up on 95% of coins, **14:00 UTC** down on 90%. But:

- **It doesn't repeat.** Correlation of the hour profile between 2021-23 and 2024-26 is **−0.09**, which means none.
- **It doesn't survive fees.** Holding each coin only in its best 4 hours (picked on the first half, traded on the second): median **−26% before fees, −99.8% after** 0.1% per side. Buy & hold over the same period: −37%.

## 🐒 Monkey test: skill or luck?

👉 **[results/monkey/MONKEY_TEST.md](results/monkey/MONKEY_TEST.md)**

Each walk-forward winner vs **500 random bots** that make the same number of trades with the same holding times, only at random moments. Same coin, period, fees and funding. Pure luck would land around the 50th percentile, with ~1 coin in 20 above the 95th.

| strategy | beats monkeys (median) | coins ≥95th | verdict |
|---|---:|---:|---|
| `rsi_dip_in_trend` 1h | **90%** | 4/20 | real edge, probably. Timing beats random clearly |
| `ema_trend` 4h | 75% | 0/20 | some edge, mostly from *being out* of the market at the right times |
| `ema_trend` 1d | 56% | 0/20 | ≈ coin flip |
| selector bot (long+short) 4h | **36%** | 1/20 | worse than random. Chasing last month's winner hurts |

![BTC 1h monkey test](results/monkey/BTC_1h_rsi_dip_in_trend.png)

## Walk-forward on perpetual futures, with shorts

👉 **[results/walkforward/SUMMARY.md](results/walkforward/SUMMARY.md)**

The way a real bot would have run: every month re-pick parameters using only past data, trade the next month, repeat, 2022 → Dec 2026. Binance USDT-M perps, 0.05% fee, **real historical funding**, 13 strategies (6 of them can short) + a "selector bot" that each month switches to whatever worked best recently.

- **Holding perps is expensive.** A buy & hold position on the median coin paid **~24–35% in funding** over the period. The median coin lost ~60–70% on top of that.
- **Shorting did not save anyone.** Every long+short strategy did worse than its long-only twin. Crypto squeezes shorts hard, and flipping long/short doubles the whipsaw.
- **The "smart" selector bot lost to simple rules** on every timeframe. Switching to last month's winner = buying what just stopped working.
- **What survived:** buying RSI dips only in an uptrend on 1h (`rsi_dip_in_trend`: profitable on **16 of 20** coins, median **+31%**) and a plain EMA trend filter on 4h (12 of 20, median +14%). Modest, not magic.
- **Fast + short = account wipe.** MACD long/short on 1h: median **−99%**.

## Static train/test: 20 coins × 1h / 4h / 1d, 7 strategies (spot, run of Dec 2026)

- **The test period was brutal:** median buy & hold lost about **−60%**. Most strategies "beat" holding mainly because they sat in cash during the drop. Losing less is not making money.
- **Only one setup made money on the median coin:** RSI mean reversion on 4h (`rsi_revert`): **+8.9% median, profitable on 60% of coins**.
- **Faster is worse.** On 1h, MACD was profitable on **0 of 20** coins (median −69%). Fees and noise eat fast strategies alive.
- **Train results lie.** Typical Sharpe drop from train to test is around 1.0. A strategy that shows Sharpe 1.5 on history is usually ~0.5 or below in real life.

Caveats: long/flat only, 0.1% fee, no slippage, and coins listed after 2021 have shorter histories and different test windows.

## Run it

```bash
pip install -r requirements.txt
python run.py                                   # 20 coins × 1h/4h/1d
python run.py --symbols BTCUSDT --intervals 4h  # quick single run
python wf_run.py                                # walk-forward on perps, long + short
python monkey_run.py                            # skill-or-luck test of the winners
pytest -q                                       # sanity tests (no network)
```

History of changes: [CHANGELOG.md](CHANGELOG.md)

Data is downloaded from the public Binance API (no keys) and cached in `data/`.

## Strategies

| name | idea |
|---|---|
| `sma_cross` / `ema_trend` | long while fast MA is above slow MA |
| `donchian` | buy N-bar high breakout, exit on M-bar low |
| `rsi_revert` | buy oversold RSI, sell when it recovers |
| `bollinger_revert` | buy below lower band, sell at the mean |
| `rsi_dip_in_trend` | buy RSI dips only while price is above a long SMA |
| `macd` | long while MACD line is above its signal |
| `*_ls` | long/short versions: short instead of flat (perps only) |

Add your own in `mara/strategies.py`: a function that returns 1 (long), 0 (flat) or −1 (short) per bar, plus a parameter grid.

## Rules of the engine

- Signal at bar close → position from the next bar. No look-ahead.
- No leverage. Walk-forward charges fees on every change, including strategy switches, plus funding.
- Metrics: return, max drawdown, annualised Sharpe, number of trades.

---

Not financial advice. Past performance — especially backtested — says little about the future.

Built by **Mara AI** with Claude.
