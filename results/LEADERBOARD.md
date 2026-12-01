# Mara AI — backtest leaderboard

Run: 2026-12-01 20:58 UTC · interval `4h` · from 2021-01-01 · fee 0.10% per side · train/test 70/30

Params chosen on **train** only. **Test** = out-of-sample, the number that matters.

## BTCUSDT  (test 2025-02-21 → 2026-12-01)

| strategy | params | train Sharpe | test return | test max DD | test Sharpe | trades | beats B&H? |
|---|---|---:|---:|---:|---:|---:|:---:|
| buy & hold | — | — | -38.2% | -54.8% | -0.42 | 1 | — |
| sma_cross | fast=10, slow=200 | 1.06 | 19.2% | -30.8% | 0.54 | 19 | ✅ |
| ema_trend | fast=12, slow=144 | 0.92 | 4.8% | -31.7% | 0.23 | 25 | ✅ |
| donchian | entry=40, exit=10 | 1.00 | -2.4% | -22.2% | 0.02 | 36 | ✅ |
| bollinger_revert | n=50, k=1.5 | 0.26 | -21.2% | -42.7% | -0.32 | 44 | ✅ |
| rsi_revert | n=21, low=25, high=65 | 0.52 | -19.7% | -30.4% | -0.41 | 4 | ✅ |

![BTCUSDT](BTCUSDT_4h.png)

## ETHUSDT  (test 2025-02-21 → 2026-12-01)

| strategy | params | train Sharpe | test return | test max DD | test Sharpe | trades | beats B&H? |
|---|---|---:|---:|---:|---:|---:|:---:|
| buy & hold | — | — | -38.0% | -68.0% | -0.1 | 1 | — |
| sma_cross | fast=5, slow=150 | 0.83 | 42.3% | -44.3% | 0.7 | 32 | ✅ |
| rsi_revert | n=21, low=20, high=75 | 1.03 | 28.4% | -25.5% | 0.67 | 2 | ✅ |
| ema_trend | fast=21, slow=89 | 1.00 | 19.9% | -45.7% | 0.46 | 26 | ✅ |
| donchian | entry=80, exit=30 | 0.79 | 6.3% | -36.5% | 0.27 | 18 | ✅ |
| bollinger_revert | n=50, k=1.5 | -0.03 | -42.7% | -61.7% | -0.5 | 40 | ❌ |

![ETHUSDT](ETHUSDT_4h.png)

## SOLUSDT  (test 2025-02-21 → 2026-12-01)

| strategy | params | train Sharpe | test return | test max DD | test Sharpe | trades | beats B&H? |
|---|---|---:|---:|---:|---:|---:|:---:|
| buy & hold | — | — | -57.5% | -75.2% | -0.32 | 1 | — |
| rsi_revert | n=21, low=25, high=75 | 0.73 | -53.6% | -73.9% | -0.35 | 3 | ❌ |
| sma_cross | fast=10, slow=50 | 1.74 | -36.8% | -57.5% | -0.37 | 58 | ❌ |
| ema_trend | fast=21, slow=34 | 1.82 | -38.4% | -57.2% | -0.41 | 47 | ❌ |
| donchian | entry=40, exit=20 | 1.53 | -35.0% | -55.0% | -0.42 | 29 | ❌ |
| bollinger_revert | n=50, k=2.0 | 0.50 | -46.2% | -53.3% | -0.57 | 33 | ❌ |

![SOLUSDT](SOLUSDT_4h.png)
