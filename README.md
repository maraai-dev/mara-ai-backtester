# Mara AI · Backtester

Simple, honest crypto strategy backtests on real Binance data.

Most "this strategy made 400%" posts are curve-fitted: parameters tuned on the same data they are shown on. This repo does it the other way:

1. **Train** (first 70% of history) — pick the best parameters for each strategy.
2. **Test** (last 30%) — run those exact parameters on data they never saw.
3. Compare with plain **buy & hold**. Fees included (0.1% per side).

👉 **Latest results: [results/SUMMARY.md](results/SUMMARY.md)** (per-coin tables and charts: [1h](results/1h/LEADERBOARD.md) · [4h](results/4h/LEADERBOARD.md) · [1d](results/1d/LEADERBOARD.md))

## Findings: 20 coins × 1h / 4h / 1d, 7 strategies (run of Dec 2026)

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
