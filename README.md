# Mara AI · Backtester

Simple, honest crypto strategy backtests on real Binance data.

Most "this strategy made 400%" posts are curve-fitted: parameters tuned on the same data they are shown on. This repo does it the other way:

1. **Train** (first 70% of history) — pick the best parameters for each strategy.
2. **Test** (last 30%) — run those exact parameters on data they never saw.
3. Compare with plain **buy & hold**. Fees included (0.1% per side).

👉 **Latest results: [results/LEADERBOARD.md](results/LEADERBOARD.md)**

## First findings (BTC / ETH / SOL, 4h, 2021 → Dec 2026)

- On BTC and ETH, a slow moving-average trend filter (`sma_cross`) stayed positive out of sample while buy & hold lost ~38%.
- On SOL every strategy looked great on train (Sharpe up to 1.8) and **lost money on test**. That is what overfitting looks like.
- Mean reversion (Bollinger) was the worst family across all three coins.

## Run it

```bash
pip install -r requirements.txt
python run.py --symbols BTCUSDT ETHUSDT SOLUSDT --interval 4h --start 2021-01-01
```

Data is downloaded from the public Binance API (no keys) and cached in `data/`.

## Strategies

| name | idea |
|---|---|
| `sma_cross` / `ema_trend` | long while fast MA is above slow MA |
| `donchian` | buy N-bar high breakout, exit on M-bar low |
| `rsi_revert` | buy oversold RSI, sell when it recovers |
| `bollinger_revert` | buy below lower band, sell at the mean |

Add your own in `mara/strategies.py`: a function that returns 1 (long) or 0 (flat) per bar, plus a parameter grid.

## Rules of the engine

- Signal at bar close → position from the next bar. No look-ahead.
- Long / flat only, no leverage.
- Metrics: return, max drawdown, annualised Sharpe, number of trades.

---

Not financial advice. Past performance — especially backtested — says little about the future.

Built by **Mara AI** with Claude.
