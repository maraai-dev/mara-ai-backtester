# Mara AI — 4h leaderboard

Data from 2021-01-01 · fee 0.10% per side · params chosen on train (70%), shown on unseen test. Sorted by test return.

## BTCUSDT  (data from 2021-01-01, test 2025-02-21 → 2026-12-01)

| strategy | params | train Sharpe | test return | test max DD | test Sharpe | trades | beats B&H? |
|---|---|---:|---:|---:|---:|---:|:---:|
| buy & hold | — | — | -38.2% | -54.8% | -0.42 | 1 | — |
| sma_cross | fast=10, slow=200 | 1.06 | 19.2% | -30.8% | 0.54 | 19 | ✅ |
| ema_trend | fast=12, slow=144 | 0.92 | 4.8% | -31.7% | 0.23 | 25 | ✅ |
| donchian | entry=40, exit=10 | 1.00 | -2.4% | -22.2% | 0.02 | 36 | ✅ |
| rsi_revert | n=21, low=25, high=65 | 0.52 | -19.7% | -30.4% | -0.41 | 4 | ✅ |
| rsi_dip_in_trend | trend=200, n=7, low=40, high=70 | 0.57 | -20.1% | -28.6% | -0.85 | 45 | ✅ |
| bollinger_revert | n=50, k=1.5 | 0.26 | -21.2% | -42.7% | -0.32 | 44 | ✅ |
| macd | fast=12, slow=21, signal=9 | 0.34 | -39.2% | -44.8% | -0.79 | 158 | ❌ |

![BTCUSDT](BTCUSDT.png)

## ETHUSDT  (data from 2021-01-01, test 2025-02-21 → 2026-12-01)

| strategy | params | train Sharpe | test return | test max DD | test Sharpe | trades | beats B&H? |
|---|---|---:|---:|---:|---:|---:|:---:|
| buy & hold | — | — | -38.0% | -68.0% | -0.1 | 1 | — |
| sma_cross | fast=5, slow=150 | 0.83 | 42.3% | -44.3% | 0.7 | 32 | ✅ |
| rsi_dip_in_trend | trend=200, n=7, low=30, high=70 | 0.32 | 40.8% | -20.2% | 1.08 | 32 | ✅ |
| rsi_revert | n=21, low=20, high=75 | 1.03 | 28.4% | -25.5% | 0.67 | 2 | ✅ |
| ema_trend | fast=21, slow=89 | 1.00 | 19.9% | -45.7% | 0.46 | 26 | ✅ |
| donchian | entry=80, exit=30 | 0.79 | 6.3% | -36.5% | 0.27 | 18 | ✅ |
| macd | fast=12, slow=34, signal=9 | 0.49 | -23.2% | -60.2% | -0.11 | 138 | ✅ |
| bollinger_revert | n=50, k=1.5 | -0.03 | -42.7% | -61.7% | -0.5 | 40 | ❌ |

![ETHUSDT](ETHUSDT.png)

## SOLUSDT  (data from 2021-01-01, test 2025-02-21 → 2026-12-01)

| strategy | params | train Sharpe | test return | test max DD | test Sharpe | trades | beats B&H? |
|---|---|---:|---:|---:|---:|---:|:---:|
| buy & hold | — | — | -57.5% | -75.2% | -0.32 | 1 | — |
| rsi_dip_in_trend | trend=200, n=7, low=40, high=70 | 0.98 | -13.0% | -36.9% | -0.21 | 47 | ✅ |
| donchian | entry=40, exit=20 | 1.53 | -35.0% | -55.0% | -0.42 | 29 | ✅ |
| sma_cross | fast=10, slow=50 | 1.74 | -36.8% | -57.5% | -0.37 | 58 | ✅ |
| ema_trend | fast=21, slow=34 | 1.82 | -38.4% | -57.2% | -0.41 | 47 | ✅ |
| bollinger_revert | n=50, k=2.0 | 0.50 | -46.2% | -53.3% | -0.57 | 33 | ✅ |
| macd | fast=12, slow=26, signal=5 | 1.30 | -49.3% | -66.9% | -0.48 | 186 | ✅ |
| rsi_revert | n=21, low=25, high=75 | 0.73 | -53.6% | -73.9% | -0.35 | 3 | ✅ |

![SOLUSDT](SOLUSDT.png)

## BNBUSDT  (data from 2021-01-01, test 2025-02-21 → 2026-12-01)

| strategy | params | train Sharpe | test return | test max DD | test Sharpe | trades | beats B&H? |
|---|---|---:|---:|---:|---:|---:|:---:|
| buy & hold | — | — | -14.6% | -61.4% | 0.05 | 1 | — |
| sma_cross | fast=10, slow=200 | 1.43 | 46.1% | -39.9% | 0.81 | 23 | ✅ |
| ema_trend | fast=12, slow=144 | 1.44 | 42.2% | -40.1% | 0.77 | 23 | ✅ |
| bollinger_revert | n=50, k=1.5 | 0.40 | 1.2% | -38.6% | 0.17 | 44 | ✅ |
| rsi_dip_in_trend | trend=200, n=14, low=30, high=60 | 1.13 | -1.0% | -7.3% | -0.1 | 3 | ✅ |
| donchian | entry=40, exit=10 | 1.42 | -2.9% | -36.7% | 0.04 | 39 | ✅ |
| rsi_revert | n=14, low=30, high=65 | 0.90 | -11.6% | -34.7% | -0.09 | 17 | ✅ |
| macd | fast=12, slow=34, signal=9 | 1.07 | -44.5% | -56.7% | -0.88 | 155 | ❌ |

![BNBUSDT](BNBUSDT.png)

## XRPUSDT  (data from 2021-01-01, test 2025-02-21 → 2026-12-01)

| strategy | params | train Sharpe | test return | test max DD | test Sharpe | trades | beats B&H? |
|---|---|---:|---:|---:|---:|---:|:---:|
| buy & hold | — | — | -63.4% | -75.6% | -0.48 | 1 | — |
| rsi_revert | n=21, low=20, high=65 | 1.16 | 48.4% | -14.7% | 1.33 | 2 | ✅ |
| bollinger_revert | n=50, k=2.5 | 0.45 | -15.7% | -49.5% | -0.04 | 24 | ✅ |
| rsi_dip_in_trend | trend=100, n=7, low=30, high=70 | 1.07 | -22.3% | -25.4% | -0.99 | 14 | ✅ |
| donchian | entry=80, exit=30 | 1.23 | -38.7% | -49.8% | -0.62 | 16 | ✅ |
| ema_trend | fast=21, slow=89 | 1.17 | -52.2% | -56.3% | -0.86 | 31 | ✅ |
| macd | fast=8, slow=21, signal=9 | 0.70 | -55.6% | -68.3% | -0.67 | 181 | ✅ |
| sma_cross | fast=10, slow=100 | 1.24 | -67.2% | -67.5% | -1.34 | 42 | ❌ |

![XRPUSDT](XRPUSDT.png)

## ADAUSDT  (data from 2021-01-01, test 2025-02-21 → 2026-12-01)

| strategy | params | train Sharpe | test return | test max DD | test Sharpe | trades | beats B&H? |
|---|---|---:|---:|---:|---:|---:|:---:|
| buy & hold | — | — | -81.2% | -88.0% | -0.69 | 1 | — |
| rsi_revert | n=7, low=20, high=55 | 0.92 | 22.4% | -34.8% | 0.51 | 41 | ✅ |
| rsi_dip_in_trend | trend=100, n=14, low=40, high=60 | 1.03 | -11.0% | -22.5% | -0.34 | 14 | ✅ |
| bollinger_revert | n=20, k=2.5 | 0.43 | -16.9% | -37.8% | -0.07 | 48 | ✅ |
| donchian | entry=80, exit=30 | 1.22 | -56.1% | -66.5% | -0.77 | 18 | ✅ |
| macd | fast=12, slow=34, signal=9 | 0.64 | -60.0% | -74.2% | -0.51 | 152 | ✅ |
| ema_trend | fast=21, slow=34 | 1.20 | -68.5% | -70.3% | -1.05 | 45 | ✅ |
| sma_cross | fast=10, slow=100 | 1.03 | -76.1% | -77.0% | -1.33 | 32 | ✅ |

![ADAUSDT](ADAUSDT.png)

## DOGEUSDT  (data from 2021-01-01, test 2025-02-21 → 2026-12-01)

| strategy | params | train Sharpe | test return | test max DD | test Sharpe | trades | beats B&H? |
|---|---|---:|---:|---:|---:|---:|:---:|
| buy & hold | — | — | -76.5% | -82.5% | -0.7 | 1 | — |
| rsi_dip_in_trend | trend=100, n=14, low=40, high=70 | 0.69 | 0.6% | -16.2% | 0.11 | 11 | ✅ |
| rsi_revert | n=21, low=20, high=55 | 1.31 | 0.0% | 0.0% | 0.0 | 0 | ✅ |
| bollinger_revert | n=30, k=2.5 | 0.30 | -12.2% | -32.1% | 0.02 | 39 | ✅ |
| ema_trend | fast=21, slow=55 | 1.33 | -29.1% | -58.9% | -0.2 | 31 | ✅ |
| sma_cross | fast=10, slow=50 | 1.42 | -56.7% | -59.9% | -0.79 | 59 | ✅ |
| macd | fast=12, slow=34, signal=9 | 1.13 | -60.7% | -70.4% | -0.67 | 147 | ✅ |
| donchian | entry=20, exit=20 | 1.34 | -64.2% | -67.1% | -0.89 | 42 | ✅ |

![DOGEUSDT](DOGEUSDT.png)

## AVAXUSDT  (data from 2021-01-01, test 2025-02-21 → 2026-12-01)

| strategy | params | train Sharpe | test return | test max DD | test Sharpe | trades | beats B&H? |
|---|---|---:|---:|---:|---:|---:|:---:|
| buy & hold | — | — | -74.1% | -83.3% | -0.53 | 1 | — |
| bollinger_revert | n=30, k=2.5 | 0.03 | 22.2% | -34.2% | 0.49 | 33 | ✅ |
| rsi_revert | n=14, low=20, high=65 | 0.80 | 20.6% | -32.5% | 0.5 | 6 | ✅ |
| rsi_dip_in_trend | trend=100, n=7, low=40, high=70 | 0.95 | -10.5% | -31.7% | -0.12 | 41 | ✅ |
| donchian | entry=40, exit=20 | 1.69 | -48.6% | -65.8% | -0.62 | 27 | ✅ |
| sma_cross | fast=5, slow=100 | 1.58 | -56.1% | -64.7% | -0.67 | 53 | ✅ |
| ema_trend | fast=21, slow=55 | 1.67 | -62.0% | -74.2% | -0.87 | 42 | ✅ |
| macd | fast=12, slow=34, signal=9 | 1.31 | -77.6% | -82.5% | -1.17 | 152 | ❌ |

![AVAXUSDT](AVAXUSDT.png)

## LINKUSDT  (data from 2021-01-01, test 2025-02-21 → 2026-12-01)

| strategy | params | train Sharpe | test return | test max DD | test Sharpe | trades | beats B&H? |
|---|---|---:|---:|---:|---:|---:|:---:|
| buy & hold | — | — | -50.4% | -73.7% | -0.13 | 1 | — |
| rsi_dip_in_trend | trend=100, n=7, low=30, high=60 | 0.77 | 31.6% | -8.0% | 1.29 | 21 | ✅ |
| bollinger_revert | n=20, k=2.0 | 0.32 | 29.6% | -38.9% | 0.57 | 73 | ✅ |
| rsi_revert | n=21, low=25, high=65 | 1.04 | 23.6% | -50.4% | 0.5 | 5 | ✅ |
| ema_trend | fast=21, slow=34 | 0.69 | -33.4% | -70.3% | -0.22 | 43 | ✅ |
| sma_cross | fast=10, slow=50 | 0.64 | -46.2% | -67.2% | -0.46 | 52 | ✅ |
| macd | fast=8, slow=26, signal=9 | 0.26 | -54.3% | -74.0% | -0.52 | 177 | ❌ |
| donchian | entry=20, exit=30 | 0.21 | -55.4% | -62.4% | -0.52 | 35 | ❌ |

![LINKUSDT](LINKUSDT.png)

## DOTUSDT  (data from 2021-01-01, test 2025-02-21 → 2026-12-01)

| strategy | params | train Sharpe | test return | test max DD | test Sharpe | trades | beats B&H? |
|---|---|---:|---:|---:|---:|---:|:---:|
| buy & hold | — | — | -87.0% | -88.2% | -1.05 | 1 | — |
| rsi_revert | n=14, low=20, high=55 | 1.04 | 42.7% | -21.2% | 1.02 | 6 | ✅ |
| rsi_dip_in_trend | trend=200, n=7, low=40, high=70 | 0.94 | -26.0% | -37.8% | -0.43 | 34 | ✅ |
| bollinger_revert | n=50, k=2.5 | 0.39 | -39.7% | -53.3% | -0.47 | 18 | ✅ |
| donchian | entry=80, exit=30 | 0.49 | -40.4% | -52.3% | -0.57 | 15 | ✅ |
| ema_trend | fast=8, slow=144 | 0.92 | -50.7% | -61.7% | -0.65 | 28 | ✅ |
| sma_cross | fast=5, slow=200 | 0.92 | -54.4% | -68.4% | -0.73 | 28 | ✅ |
| macd | fast=12, slow=34, signal=9 | 0.65 | -78.8% | -80.7% | -1.31 | 152 | ✅ |

![DOTUSDT](DOTUSDT.png)

## LTCUSDT  (data from 2021-01-01, test 2025-02-21 → 2026-12-01)

| strategy | params | train Sharpe | test return | test max DD | test Sharpe | trades | beats B&H? |
|---|---|---:|---:|---:|---:|---:|:---:|
| buy & hold | — | — | -67.5% | -70.9% | -0.61 | 1 | — |
| bollinger_revert | n=20, k=1.5 | 0.22 | 17.8% | -35.6% | 0.43 | 120 | ✅ |
| rsi_dip_in_trend | trend=100, n=14, low=40, high=70 | 0.63 | -18.4% | -19.8% | -0.64 | 11 | ✅ |
| donchian | entry=55, exit=10 | 0.42 | -45.3% | -53.6% | -0.78 | 32 | ✅ |
| ema_trend | fast=8, slow=144 | 0.45 | -46.7% | -61.6% | -0.55 | 37 | ✅ |
| sma_cross | fast=20, slow=100 | 0.51 | -58.6% | -70.3% | -0.83 | 26 | ✅ |
| rsi_revert | n=21, low=30, high=75 | 0.88 | -67.4% | -70.0% | -0.98 | 4 | ✅ |
| macd | fast=12, slow=21, signal=5 | 0.22 | -71.9% | -72.6% | -1.2 | 200 | ❌ |

![LTCUSDT](LTCUSDT.png)

## TRXUSDT  (data from 2021-01-01, test 2025-02-21 → 2026-12-01)

| strategy | params | train Sharpe | test return | test max DD | test Sharpe | trades | beats B&H? |
|---|---|---:|---:|---:|---:|---:|:---:|
| buy & hold | — | — | 18.3% | -26.9% | 0.47 | 1 | — |
| sma_cross | fast=30, slow=200 | 1.11 | 27.5% | -20.3% | 0.73 | 18 | ✅ |
| rsi_revert | n=14, low=25, high=55 | 1.45 | 11.1% | -11.6% | 0.67 | 12 | ❌ |
| bollinger_revert | n=30, k=2.5 | 0.60 | 5.9% | -12.3% | 0.3 | 33 | ❌ |
| rsi_dip_in_trend | trend=200, n=14, low=30, high=60 | 0.32 | 1.9% | -3.7% | 0.36 | 4 | ❌ |
| ema_trend | fast=12, slow=89 | 0.93 | -7.5% | -22.3% | -0.09 | 36 | ❌ |
| donchian | entry=55, exit=30 | 0.71 | -8.7% | -22.0% | -0.17 | 25 | ❌ |
| macd | fast=12, slow=34, signal=9 | 0.32 | -18.5% | -26.1% | -0.42 | 144 | ❌ |

![TRXUSDT](TRXUSDT.png)

## ATOMUSDT  (data from 2021-01-01, test 2025-02-21 → 2026-12-01)

| strategy | params | train Sharpe | test return | test max DD | test Sharpe | trades | beats B&H? |
|---|---|---:|---:|---:|---:|---:|:---:|
| buy & hold | — | — | -75.5% | -78.9% | -0.73 | 1 | — |
| bollinger_revert | n=20, k=2.0 | 0.57 | -4.6% | -45.3% | 0.16 | 78 | ✅ |
| rsi_dip_in_trend | trend=200, n=7, low=30, high=70 | 0.95 | -17.9% | -20.8% | -0.55 | 18 | ✅ |
| donchian | entry=80, exit=10 | 0.26 | -19.8% | -24.6% | -0.34 | 21 | ✅ |
| rsi_revert | n=7, low=25, high=65 | 0.91 | -25.7% | -60.1% | -0.14 | 49 | ✅ |
| ema_trend | fast=12, slow=144 | 0.89 | -54.3% | -58.5% | -0.79 | 29 | ✅ |
| macd | fast=8, slow=26, signal=5 | 0.30 | -58.1% | -67.5% | -0.73 | 228 | ✅ |
| sma_cross | fast=30, slow=100 | 0.91 | -64.0% | -65.6% | -1.08 | 25 | ✅ |

![ATOMUSDT](ATOMUSDT.png)

## NEARUSDT  (data from 2021-01-01, test 2025-02-21 → 2026-12-01)

| strategy | params | train Sharpe | test return | test max DD | test Sharpe | trades | beats B&H? |
|---|---|---:|---:|---:|---:|---:|:---:|
| buy & hold | — | — | -7.3% | -73.6% | 0.46 | 1 | — |
| sma_cross | fast=5, slow=200 | 1.27 | 35.3% | -64.0% | 0.6 | 25 | ✅ |
| rsi_revert | n=14, low=20, high=65 | 0.60 | 22.6% | -22.9% | 0.63 | 4 | ✅ |
| bollinger_revert | n=50, k=2.5 | -0.16 | 16.4% | -43.9% | 0.41 | 18 | ✅ |
| rsi_dip_in_trend | trend=100, n=7, low=30, high=70 | 1.05 | 15.8% | -21.6% | 0.46 | 17 | ✅ |
| donchian | entry=55, exit=20 | 0.78 | -0.4% | -60.6% | 0.29 | 28 | ✅ |
| ema_trend | fast=12, slow=34 | 1.21 | -22.4% | -67.4% | 0.15 | 65 | ❌ |
| macd | fast=12, slow=34, signal=9 | 0.96 | -50.4% | -65.4% | -0.15 | 146 | ❌ |

![NEARUSDT](NEARUSDT.png)

## UNIUSDT  (data from 2021-01-01, test 2025-02-21 → 2026-12-01)

| strategy | params | train Sharpe | test return | test max DD | test Sharpe | trades | beats B&H? |
|---|---|---:|---:|---:|---:|---:|:---:|
| buy & hold | — | — | -46.3% | -80.3% | 0.14 | 1 | — |
| donchian | entry=55, exit=10 | 0.25 | 81.9% | -41.9% | 0.89 | 25 | ✅ |
| rsi_revert | n=21, low=25, high=55 | 1.16 | 43.1% | -24.9% | 0.75 | 7 | ✅ |
| ema_trend | fast=8, slow=89 | 0.66 | -3.8% | -68.1% | 0.31 | 41 | ✅ |
| bollinger_revert | n=30, k=1.5 | 0.47 | -12.8% | -43.0% | 0.16 | 68 | ✅ |
| rsi_dip_in_trend | trend=200, n=7, low=30, high=70 | 0.85 | -25.4% | -33.0% | -0.42 | 19 | ✅ |
| sma_cross | fast=30, slow=150 | 0.71 | -33.0% | -67.8% | -0.01 | 15 | ✅ |
| macd | fast=12, slow=34, signal=9 | 0.42 | -63.3% | -73.5% | -0.41 | 145 | ❌ |

![UNIUSDT](UNIUSDT.png)

## AAVEUSDT  (data from 2021-01-01, test 2025-02-21 → 2026-12-01)

| strategy | params | train Sharpe | test return | test max DD | test Sharpe | trades | beats B&H? |
|---|---|---:|---:|---:|---:|---:|:---:|
| buy & hold | — | — | -61.5% | -83.4% | -0.17 | 1 | — |
| ema_trend | fast=21, slow=34 | 0.74 | 24.3% | -66.6% | 0.5 | 38 | ✅ |
| rsi_dip_in_trend | trend=100, n=14, low=40, high=70 | 0.72 | 19.8% | -19.6% | 0.6 | 14 | ✅ |
| bollinger_revert | n=20, k=1.5 | 0.41 | -0.6% | -56.4% | 0.27 | 104 | ✅ |
| donchian | entry=55, exit=30 | 0.52 | -4.2% | -56.3% | 0.21 | 21 | ✅ |
| sma_cross | fast=10, slow=50 | 0.84 | -40.2% | -68.7% | -0.24 | 54 | ✅ |
| macd | fast=12, slow=34, signal=5 | 0.45 | -53.2% | -63.8% | -0.38 | 185 | ✅ |
| rsi_revert | n=14, low=25, high=75 | 0.86 | -62.3% | -66.4% | -0.5 | 7 | ❌ |

![AAVEUSDT](AAVEUSDT.png)

## FILUSDT  (data from 2021-01-01, test 2025-02-21 → 2026-12-01)

| strategy | params | train Sharpe | test return | test max DD | test Sharpe | trades | beats B&H? |
|---|---|---:|---:|---:|---:|---:|:---:|
| buy & hold | — | — | -84.8% | -86.0% | -0.6 | 1 | — |
| bollinger_revert | n=30, k=2.5 | -0.85 | 32.9% | -34.3% | 0.61 | 36 | ✅ |
| rsi_revert | n=21, low=20, high=55 | 0.79 | 5.7% | -18.9% | 0.3 | 1 | ✅ |
| rsi_dip_in_trend | trend=200, n=14, low=30, high=60 | 0.44 | -2.2% | -8.8% | -0.11 | 2 | ✅ |
| donchian | entry=80, exit=10 | 1.01 | -53.8% | -61.8% | -0.74 | 20 | ✅ |
| macd | fast=12, slow=26, signal=9 | 0.73 | -81.0% | -85.9% | -0.97 | 153 | ✅ |
| sma_cross | fast=5, slow=50 | 1.17 | -84.3% | -84.9% | -1.28 | 81 | ✅ |
| ema_trend | fast=8, slow=34 | 1.09 | -86.8% | -87.3% | -1.43 | 87 | ❌ |

![FILUSDT](FILUSDT.png)

## INJUSDT  (data from 2021-01-01, test 2025-02-21 → 2026-12-01)

| strategy | params | train Sharpe | test return | test max DD | test Sharpe | trades | beats B&H? |
|---|---|---:|---:|---:|---:|---:|:---:|
| buy & hold | — | — | -61.8% | -83.3% | -0.02 | 1 | — |
| rsi_revert | n=7, low=30, high=55 | 0.98 | 20.5% | -44.3% | 0.47 | 85 | ✅ |
| bollinger_revert | n=30, k=1.5 | 0.90 | 20.1% | -53.7% | 0.48 | 71 | ✅ |
| rsi_dip_in_trend | trend=200, n=7, low=40, high=70 | 0.88 | 3.2% | -47.0% | 0.24 | 44 | ✅ |
| sma_cross | fast=30, slow=150 | 1.00 | -14.0% | -72.0% | 0.21 | 16 | ✅ |
| macd | fast=12, slow=26, signal=5 | 0.46 | -14.8% | -65.8% | 0.23 | 183 | ✅ |
| ema_trend | fast=21, slow=89 | 0.94 | -25.0% | -64.0% | 0.1 | 27 | ✅ |
| donchian | entry=40, exit=20 | 0.81 | -63.6% | -68.0% | -0.72 | 32 | ❌ |

![INJUSDT](INJUSDT.png)

## SUIUSDT  (data from 2023-05-03, test 2025-11-04 → 2026-12-01)

| strategy | params | train Sharpe | test return | test max DD | test Sharpe | trades | beats B&H? |
|---|---|---:|---:|---:|---:|---:|:---:|
| buy & hold | — | — | -67.2% | -72.2% | -0.8 | 1 | — |
| ema_trend | fast=21, slow=144 | 1.25 | -0.3% | -39.2% | 0.25 | 9 | ✅ |
| sma_cross | fast=20, slow=150 | 1.33 | -28.7% | -49.3% | -0.33 | 11 | ✅ |
| bollinger_revert | n=30, k=2.5 | 1.02 | -35.8% | -56.3% | -0.67 | 23 | ✅ |
| rsi_dip_in_trend | trend=200, n=14, low=40, high=70 | 0.94 | -43.0% | -45.7% | -2.16 | 11 | ✅ |
| donchian | entry=20, exit=10 | 0.94 | -44.3% | -44.9% | -0.79 | 33 | ✅ |
| rsi_revert | n=21, low=30, high=55 | 1.28 | -52.8% | -62.1% | -1.55 | 4 | ✅ |
| macd | fast=12, slow=34, signal=9 | 0.44 | -61.0% | -65.8% | -1.12 | 93 | ✅ |

![SUIUSDT](SUIUSDT.png)

## TONUSDT  (data from 2024-08-08, test 2025-12-04 → 2026-06-29)

| strategy | params | train Sharpe | test return | test max DD | test Sharpe | trades | beats B&H? |
|---|---|---:|---:|---:|---:|---:|:---:|
| buy & hold | — | — | 0.3% | -46.0% | 0.41 | 1 | — |
| macd | fast=8, slow=26, signal=9 | -0.58 | 88.4% | -22.0% | 2.09 | 49 | ✅ |
| donchian | entry=80, exit=20 | 0.27 | 43.4% | -31.3% | 1.57 | 5 | ✅ |
| rsi_revert | n=14, low=20, high=55 | 1.39 | 6.7% | -1.2% | 1.8 | 1 | ✅ |
| bollinger_revert | n=20, k=2.5 | -0.28 | 4.1% | -17.4% | 0.38 | 15 | ✅ |
| ema_trend | fast=21, slow=144 | -0.34 | -7.2% | -49.7% | 0.04 | 7 | ❌ |
| sma_cross | fast=20, slow=200 | -0.23 | -12.3% | -47.7% | -0.1 | 6 | ❌ |
| rsi_dip_in_trend | trend=100, n=7, low=30, high=70 | 1.83 | -16.7% | -18.8% | -2.06 | 3 | ❌ |

![TONUSDT](TONUSDT.png)
