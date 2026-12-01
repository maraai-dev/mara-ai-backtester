# Mara AI — 1d leaderboard

Data from 2021-01-01 · fee 0.10% per side · params chosen on train (70%), shown on unseen test. Sorted by test return.

## BTCUSDT  (data from 2021-01-01, test 2025-02-21 → 2026-11-30)

| strategy | params | train Sharpe | test return | test max DD | test Sharpe | trades | beats B&H? |
|---|---|---:|---:|---:|---:|---:|:---:|
| buy & hold | — | — | -38.1% | -53.0% | -0.4 | 1 | — |
| rsi_dip_in_trend | trend=200, n=7, low=30, high=60 | 0.24 | 13.0% | -15.6% | 0.54 | 8 | ✅ |
| macd | fast=8, slow=26, signal=5 | 0.72 | 0.9% | -25.8% | 0.16 | 29 | ✅ |
| rsi_revert | n=14, low=30, high=65 | 0.44 | -9.9% | -20.3% | -0.01 | 5 | ✅ |
| sma_cross | fast=5, slow=150 | 1.03 | -21.5% | -31.9% | -0.47 | 6 | ✅ |
| donchian | entry=20, exit=20 | 0.69 | -24.1% | -43.9% | -0.48 | 10 | ✅ |
| bollinger_revert | n=20, k=2.5 | 0.67 | -25.3% | -36.0% | -0.51 | 8 | ✅ |
| ema_trend | fast=21, slow=144 | 0.89 | -28.2% | -33.1% | -0.58 | 4 | ✅ |

![BTCUSDT](BTCUSDT.png)

## ETHUSDT  (data from 2021-01-01, test 2025-02-21 → 2026-11-30)

| strategy | params | train Sharpe | test return | test max DD | test Sharpe | trades | beats B&H? |
|---|---|---:|---:|---:|---:|---:|:---:|
| buy & hold | — | — | -37.5% | -67.6% | -0.04 | 1 | — |
| ema_trend | fast=21, slow=55 | 0.63 | 47.4% | -37.3% | 0.73 | 4 | ✅ |
| macd | fast=12, slow=26, signal=5 | 0.93 | 10.6% | -51.4% | 0.35 | 30 | ✅ |
| rsi_dip_in_trend | trend=100, n=14, low=40, high=70 | 0.60 | 4.3% | -27.6% | 0.22 | 4 | ✅ |
| donchian | entry=80, exit=10 | 0.78 | 3.4% | -15.0% | 0.2 | 5 | ✅ |
| sma_cross | fast=30, slow=50 | 0.63 | -9.7% | -50.2% | 0.06 | 6 | ✅ |
| rsi_revert | n=7, low=25, high=55 | 0.77 | -37.0% | -56.3% | -0.36 | 12 | ✅ |
| bollinger_revert | n=20, k=1.5 | 0.71 | -57.6% | -60.3% | -0.77 | 14 | ❌ |

![ETHUSDT](ETHUSDT.png)

## SOLUSDT  (data from 2021-01-01, test 2025-02-21 → 2026-11-30)

| strategy | params | train Sharpe | test return | test max DD | test Sharpe | trades | beats B&H? |
|---|---|---:|---:|---:|---:|---:|:---:|
| buy & hold | — | — | -57.1% | -74.9% | -0.27 | 1 | — |
| macd | fast=12, slow=21, signal=5 | 1.83 | 19.3% | -34.2% | 0.45 | 28 | ✅ |
| ema_trend | fast=8, slow=34 | 1.53 | -0.9% | -59.2% | 0.2 | 12 | ✅ |
| sma_cross | fast=10, slow=50 | 1.43 | -0.9% | -50.7% | 0.21 | 9 | ✅ |
| donchian | entry=20, exit=20 | 1.57 | -18.3% | -56.4% | -0.07 | 7 | ✅ |
| rsi_dip_in_trend | trend=200, n=7, low=30, high=60 | 0.35 | -26.0% | -37.4% | -0.65 | 4 | ✅ |
| rsi_revert | n=7, low=20, high=75 | 0.73 | -45.2% | -59.5% | -0.26 | 6 | ✅ |
| bollinger_revert | n=30, k=1.5 | 0.51 | -55.0% | -63.4% | -0.5 | 11 | ✅ |

![SOLUSDT](SOLUSDT.png)

## BNBUSDT  (data from 2021-01-01, test 2025-02-21 → 2026-11-30)

| strategy | params | train Sharpe | test return | test max DD | test Sharpe | trades | beats B&H? |
|---|---|---:|---:|---:|---:|---:|:---:|
| buy & hold | — | — | -14.4% | -58.6% | 0.06 | 1 | — |
| donchian | entry=20, exit=20 | 1.23 | 34.0% | -44.7% | 0.63 | 6 | ✅ |
| ema_trend | fast=8, slow=34 | 1.36 | 33.6% | -34.9% | 0.63 | 12 | ✅ |
| sma_cross | fast=30, slow=150 | 0.69 | 5.2% | -48.6% | 0.26 | 3 | ✅ |
| macd | fast=12, slow=21, signal=5 | 1.63 | -5.9% | -34.9% | 0.05 | 31 | ✅ |
| rsi_dip_in_trend | trend=200, n=7, low=40, high=60 | 0.07 | -24.9% | -32.8% | -0.95 | 6 | ❌ |
| rsi_revert | n=7, low=30, high=55 | 0.81 | -28.0% | -43.9% | -0.5 | 12 | ❌ |
| bollinger_revert | n=30, k=1.5 | 0.61 | -28.2% | -43.8% | -0.53 | 10 | ❌ |

![BNBUSDT](BNBUSDT.png)

## XRPUSDT  (data from 2021-01-01, test 2025-02-21 → 2026-11-30)

| strategy | params | train Sharpe | test return | test max DD | test Sharpe | trades | beats B&H? |
|---|---|---:|---:|---:|---:|---:|:---:|
| buy & hold | — | — | -63.4% | -74.3% | -0.42 | 1 | — |
| bollinger_revert | n=20, k=2.0 | 0.31 | 77.6% | -32.6% | 0.9 | 16 | ✅ |
| rsi_dip_in_trend | trend=200, n=7, low=30, high=70 | 0.45 | -20.5% | -30.7% | -0.17 | 5 | ✅ |
| ema_trend | fast=8, slow=34 | 0.84 | -25.9% | -50.6% | -0.3 | 11 | ✅ |
| sma_cross | fast=20, slow=50 | 0.76 | -34.9% | -51.8% | -0.53 | 6 | ✅ |
| donchian | entry=20, exit=10 | 0.90 | -41.7% | -45.5% | -0.57 | 9 | ✅ |
| rsi_revert | n=14, low=30, high=75 | 0.91 | -54.8% | -62.5% | -0.75 | 2 | ✅ |
| macd | fast=12, slow=34, signal=9 | 1.26 | -60.1% | -60.9% | -0.91 | 25 | ✅ |

![XRPUSDT](XRPUSDT.png)

## ADAUSDT  (data from 2021-01-01, test 2025-02-21 → 2026-11-30)

| strategy | params | train Sharpe | test return | test max DD | test Sharpe | trades | beats B&H? |
|---|---|---:|---:|---:|---:|---:|:---:|
| buy & hold | — | — | -80.7% | -87.4% | -0.53 | 1 | — |
| bollinger_revert | n=30, k=2.5 | 0.65 | 31.4% | -47.7% | 0.5 | 6 | ✅ |
| ema_trend | fast=21, slow=34 | 1.13 | -11.4% | -34.5% | 0.02 | 5 | ✅ |
| sma_cross | fast=10, slow=50 | 0.91 | -12.7% | -43.3% | 0.05 | 7 | ✅ |
| rsi_dip_in_trend | trend=100, n=14, low=40, high=60 | 0.64 | -20.5% | -28.7% | -0.59 | 2 | ✅ |
| rsi_revert | n=7, low=20, high=55 | 0.95 | -37.0% | -56.8% | -0.49 | 7 | ✅ |
| donchian | entry=20, exit=10 | 1.03 | -74.5% | -74.5% | -1.6 | 11 | ✅ |
| macd | fast=12, slow=26, signal=9 | 1.08 | -85.4% | -85.9% | -1.57 | 26 | ❌ |

![ADAUSDT](ADAUSDT.png)

## DOGEUSDT  (data from 2021-01-01, test 2025-02-21 → 2026-11-30)

| strategy | params | train Sharpe | test return | test max DD | test Sharpe | trades | beats B&H? |
|---|---|---:|---:|---:|---:|---:|:---:|
| buy & hold | — | — | -75.3% | -81.2% | -0.59 | 1 | — |
| rsi_dip_in_trend | trend=200, n=7, low=40, high=60 | 0.05 | 4.6% | -18.9% | 0.23 | 7 | ✅ |
| donchian | entry=20, exit=10 | 0.98 | -5.8% | -40.2% | 0.1 | 7 | ✅ |
| rsi_revert | n=14, low=30, high=65 | 0.79 | -17.6% | -42.3% | 0.04 | 5 | ✅ |
| ema_trend | fast=21, slow=34 | 1.11 | -27.1% | -43.0% | -0.11 | 5 | ✅ |
| sma_cross | fast=20, slow=50 | 1.05 | -41.9% | -57.9% | -0.34 | 6 | ✅ |
| bollinger_revert | n=50, k=1.5 | 0.74 | -65.4% | -69.1% | -0.76 | 6 | ✅ |
| macd | fast=12, slow=26, signal=9 | 1.26 | -75.4% | -77.5% | -1.01 | 27 | ❌ |

![DOGEUSDT](DOGEUSDT.png)

## AVAXUSDT  (data from 2021-01-01, test 2025-02-21 → 2026-11-30)

| strategy | params | train Sharpe | test return | test max DD | test Sharpe | trades | beats B&H? |
|---|---|---:|---:|---:|---:|---:|:---:|
| buy & hold | — | — | -73.2% | -83.2% | -0.48 | 1 | — |
| ema_trend | fast=12, slow=89 | 0.94 | -2.5% | -41.2% | 0.22 | 3 | ✅ |
| rsi_dip_in_trend | trend=100, n=14, low=40, high=60 | 0.65 | -15.1% | -15.1% | -1.04 | 3 | ✅ |
| bollinger_revert | n=50, k=2.5 | 0.15 | -26.6% | -39.2% | -0.23 | 3 | ✅ |
| donchian | entry=55, exit=20 | 1.21 | -30.5% | -45.8% | -0.28 | 3 | ✅ |
| sma_cross | fast=5, slow=100 | 0.95 | -31.6% | -42.0% | -0.16 | 5 | ✅ |
| rsi_revert | n=7, low=20, high=75 | 0.38 | -43.5% | -58.3% | -0.31 | 6 | ✅ |
| macd | fast=8, slow=26, signal=9 | 1.29 | -64.6% | -67.4% | -0.66 | 34 | ✅ |

![AVAXUSDT](AVAXUSDT.png)

## LINKUSDT  (data from 2021-01-01, test 2025-02-21 → 2026-11-30)

| strategy | params | train Sharpe | test return | test max DD | test Sharpe | trades | beats B&H? |
|---|---|---:|---:|---:|---:|---:|:---:|
| buy & hold | — | — | -47.2% | -73.1% | -0.06 | 1 | — |
| rsi_revert | n=14, low=25, high=65 | 0.89 | 28.0% | -20.8% | 0.61 | 2 | ✅ |
| rsi_dip_in_trend | trend=100, n=7, low=30, high=60 | 0.40 | 9.3% | -15.1% | 0.38 | 3 | ✅ |
| ema_trend | fast=8, slow=89 | 0.31 | -4.3% | -42.7% | 0.19 | 5 | ✅ |
| sma_cross | fast=20, slow=100 | 0.39 | -15.9% | -40.9% | 0.07 | 4 | ✅ |
| donchian | entry=80, exit=10 | 0.03 | -19.8% | -26.5% | -0.22 | 5 | ✅ |
| bollinger_revert | n=50, k=2.5 | 0.63 | -30.2% | -51.0% | -0.34 | 3 | ✅ |
| macd | fast=12, slow=34, signal=9 | 0.59 | -40.7% | -61.2% | -0.25 | 23 | ✅ |

![LINKUSDT](LINKUSDT.png)

## DOTUSDT  (data from 2021-01-01, test 2025-02-21 → 2026-11-30)

| strategy | params | train Sharpe | test return | test max DD | test Sharpe | trades | beats B&H? |
|---|---|---:|---:|---:|---:|---:|:---:|
| buy & hold | — | — | -87.0% | -88.1% | -0.98 | 1 | — |
| bollinger_revert | n=30, k=2.5 | 0.27 | -10.2% | -48.1% | 0.11 | 7 | ✅ |
| rsi_dip_in_trend | trend=100, n=7, low=30, high=60 | -0.05 | -13.4% | -13.4% | -0.98 | 1 | ✅ |
| rsi_revert | n=7, low=25, high=55 | 0.56 | -21.5% | -56.5% | -0.0 | 12 | ✅ |
| macd | fast=12, slow=21, signal=5 | 0.53 | -46.5% | -61.2% | -0.32 | 30 | ✅ |
| donchian | entry=20, exit=10 | 0.52 | -50.7% | -66.8% | -0.86 | 9 | ✅ |
| sma_cross | fast=5, slow=150 | 0.38 | -63.2% | -66.8% | -1.31 | 6 | ✅ |
| ema_trend | fast=12, slow=34 | 0.67 | -68.3% | -78.5% | -1.15 | 12 | ✅ |

![DOTUSDT](DOTUSDT.png)

## LTCUSDT  (data from 2021-01-01, test 2025-02-21 → 2026-11-30)

| strategy | params | train Sharpe | test return | test max DD | test Sharpe | trades | beats B&H? |
|---|---|---:|---:|---:|---:|---:|:---:|
| buy & hold | — | — | -65.8% | -69.6% | -0.61 | 1 | — |
| bollinger_revert | n=50, k=2.5 | 0.66 | -8.6% | -27.5% | 0.03 | 4 | ✅ |
| rsi_dip_in_trend | trend=100, n=7, low=30, high=70 | 0.42 | -12.2% | -12.9% | -0.76 | 1 | ✅ |
| macd | fast=8, slow=26, signal=5 | 0.37 | -34.4% | -50.9% | -0.3 | 38 | ✅ |
| ema_trend | fast=12, slow=55 | 0.27 | -38.8% | -50.4% | -0.46 | 7 | ✅ |
| sma_cross | fast=30, slow=150 | 0.53 | -53.3% | -53.9% | -0.81 | 3 | ✅ |
| rsi_revert | n=7, low=30, high=75 | 0.83 | -57.1% | -67.0% | -0.77 | 7 | ✅ |
| donchian | entry=20, exit=30 | 0.36 | -62.1% | -70.1% | -0.89 | 8 | ✅ |

![LTCUSDT](LTCUSDT.png)

## TRXUSDT  (data from 2021-01-01, test 2025-02-21 → 2026-11-30)

| strategy | params | train Sharpe | test return | test max DD | test Sharpe | trades | beats B&H? |
|---|---|---:|---:|---:|---:|---:|:---:|
| buy & hold | — | — | 23.0% | -26.5% | 0.54 | 1 | — |
| donchian | entry=20, exit=10 | 0.81 | 41.0% | -13.9% | 1.13 | 6 | ✅ |
| sma_cross | fast=10, slow=50 | 0.73 | 31.5% | -17.6% | 0.84 | 8 | ✅ |
| rsi_revert | n=14, low=30, high=75 | 0.74 | 11.8% | -16.9% | 0.44 | 2 | ❌ |
| rsi_dip_in_trend | trend=100, n=7, low=30, high=60 | 0.40 | 7.0% | -8.9% | 0.6 | 3 | ❌ |
| bollinger_revert | n=20, k=2.5 | 0.59 | 2.6% | -12.8% | 0.19 | 4 | ❌ |
| ema_trend | fast=8, slow=34 | 0.89 | -5.9% | -29.9% | -0.04 | 16 | ❌ |
| macd | fast=8, slow=34, signal=5 | 0.65 | -31.8% | -34.0% | -0.84 | 40 | ❌ |

![TRXUSDT](TRXUSDT.png)

## ATOMUSDT  (data from 2021-01-01, test 2025-02-21 → 2026-11-30)

| strategy | params | train Sharpe | test return | test max DD | test Sharpe | trades | beats B&H? |
|---|---|---:|---:|---:|---:|---:|:---:|
| buy & hold | — | — | -75.1% | -78.4% | -0.7 | 1 | — |
| bollinger_revert | n=20, k=2.0 | 0.11 | 8.4% | -37.4% | 0.32 | 11 | ✅ |
| rsi_dip_in_trend | trend=100, n=7, low=40, high=70 | 0.55 | -11.1% | -19.0% | -0.28 | 6 | ✅ |
| rsi_revert | n=7, low=30, high=55 | 0.28 | -13.7% | -54.8% | 0.02 | 14 | ✅ |
| sma_cross | fast=30, slow=50 | 0.52 | -53.7% | -60.1% | -0.81 | 8 | ✅ |
| donchian | entry=40, exit=10 | 0.53 | -53.8% | -53.8% | -1.31 | 5 | ✅ |
| ema_trend | fast=21, slow=34 | 0.84 | -59.0% | -63.4% | -1.08 | 8 | ✅ |
| macd | fast=12, slow=34, signal=9 | 0.29 | -86.4% | -87.2% | -1.79 | 33 | ❌ |

![ATOMUSDT](ATOMUSDT.png)

## NEARUSDT  (data from 2021-01-01, test 2025-02-21 → 2026-11-30)

| strategy | params | train Sharpe | test return | test max DD | test Sharpe | trades | beats B&H? |
|---|---|---:|---:|---:|---:|---:|:---:|
| buy & hold | — | — | -5.2% | -72.9% | 0.48 | 1 | — |
| sma_cross | fast=10, slow=50 | 0.85 | 108.1% | -44.5% | 0.93 | 9 | ✅ |
| bollinger_revert | n=50, k=2.5 | 0.01 | 36.7% | -35.7% | 0.63 | 3 | ✅ |
| rsi_revert | n=14, low=25, high=65 | 0.82 | 10.9% | -46.3% | 0.36 | 2 | ✅ |
| donchian | entry=20, exit=10 | 1.01 | -1.1% | -65.0% | 0.33 | 11 | ✅ |
| macd | fast=8, slow=34, signal=5 | 1.06 | -5.8% | -57.2% | 0.32 | 36 | ❌ |
| ema_trend | fast=8, slow=34 | 1.05 | -12.1% | -70.3% | 0.26 | 11 | ❌ |
| rsi_dip_in_trend | trend=200, n=14, low=40, high=70 | 0.46 | -29.9% | -43.5% | -0.7 | 2 | ❌ |

![NEARUSDT](NEARUSDT.png)

## UNIUSDT  (data from 2021-01-01, test 2025-02-21 → 2026-11-30)

| strategy | params | train Sharpe | test return | test max DD | test Sharpe | trades | beats B&H? |
|---|---|---:|---:|---:|---:|---:|:---:|
| buy & hold | — | — | -44.8% | -80.2% | 0.17 | 1 | — |
| ema_trend | fast=21, slow=34 | 0.60 | 57.4% | -48.6% | 0.72 | 5 | ✅ |
| rsi_revert | n=7, low=25, high=55 | 0.79 | 45.6% | -36.5% | 0.65 | 12 | ✅ |
| donchian | entry=20, exit=20 | 0.76 | 37.8% | -59.8% | 0.59 | 5 | ✅ |
| sma_cross | fast=10, slow=50 | 0.86 | 34.6% | -55.9% | 0.57 | 7 | ✅ |
| rsi_dip_in_trend | trend=100, n=7, low=40, high=60 | -0.42 | 27.7% | -38.8% | 0.6 | 8 | ✅ |
| bollinger_revert | n=50, k=2.5 | 0.58 | 3.4% | -54.7% | 0.34 | 5 | ✅ |
| macd | fast=8, slow=21, signal=5 | 0.18 | -33.0% | -71.1% | 0.09 | 43 | ✅ |

![UNIUSDT](UNIUSDT.png)

## AAVEUSDT  (data from 2021-01-01, test 2025-02-21 → 2026-11-30)

| strategy | params | train Sharpe | test return | test max DD | test Sharpe | trades | beats B&H? |
|---|---|---:|---:|---:|---:|---:|:---:|
| buy & hold | — | — | -60.6% | -83.0% | -0.14 | 1 | — |
| rsi_dip_in_trend | trend=100, n=7, low=30, high=60 | 1.10 | -18.0% | -31.5% | -0.57 | 4 | ✅ |
| bollinger_revert | n=30, k=1.5 | 0.71 | -23.4% | -51.8% | 0.08 | 14 | ✅ |
| macd | fast=8, slow=26, signal=5 | 0.68 | -32.4% | -58.0% | -0.02 | 40 | ✅ |
| ema_trend | fast=21, slow=144 | 0.26 | -39.8% | -53.5% | -0.31 | 3 | ✅ |
| donchian | entry=20, exit=10 | 0.58 | -41.6% | -69.5% | -0.43 | 10 | ✅ |
| rsi_revert | n=7, low=25, high=65 | 1.17 | -46.7% | -55.5% | -0.22 | 9 | ✅ |
| sma_cross | fast=20, slow=200 | 0.45 | -55.3% | -56.3% | -0.51 | 3 | ✅ |

![AAVEUSDT](AAVEUSDT.png)

## FILUSDT  (data from 2021-01-01, test 2025-02-21 → 2026-11-30)

| strategy | params | train Sharpe | test return | test max DD | test Sharpe | trades | beats B&H? |
|---|---|---:|---:|---:|---:|---:|:---:|
| buy & hold | — | — | -84.2% | -85.7% | -0.47 | 1 | — |
| bollinger_revert | n=20, k=2.5 | -0.03 | 2.4% | -39.6% | 0.23 | 9 | ✅ |
| rsi_revert | n=14, low=25, high=75 | 0.98 | -6.7% | -61.7% | 0.35 | 3 | ✅ |
| rsi_dip_in_trend | trend=100, n=7, low=30, high=60 | 0.33 | -10.8% | -10.8% | -0.84 | 1 | ✅ |
| donchian | entry=20, exit=20 | 0.67 | -64.7% | -74.5% | -0.42 | 7 | ✅ |
| sma_cross | fast=5, slow=50 | 0.91 | -73.7% | -78.7% | -1.27 | 10 | ✅ |
| ema_trend | fast=12, slow=34 | 0.82 | -79.0% | -83.2% | -1.53 | 11 | ✅ |
| macd | fast=8, slow=26, signal=5 | 0.99 | -79.1% | -81.2% | -0.63 | 39 | ✅ |

![FILUSDT](FILUSDT.png)

## INJUSDT  (data from 2021-01-01, test 2025-02-21 → 2026-11-30)

| strategy | params | train Sharpe | test return | test max DD | test Sharpe | trades | beats B&H? |
|---|---|---:|---:|---:|---:|---:|:---:|
| buy & hold | — | — | -60.1% | -83.1% | 0.0 | 1 | — |
| rsi_dip_in_trend | trend=100, n=7, low=30, high=70 | 0.86 | 15.6% | -23.2% | 0.42 | 4 | ✅ |
| donchian | entry=40, exit=20 | 0.51 | 14.3% | -46.2% | 0.44 | 4 | ✅ |
| sma_cross | fast=20, slow=150 | 0.93 | 10.0% | -41.6% | 0.42 | 3 | ✅ |
| bollinger_revert | n=30, k=2.0 | 0.44 | -13.9% | -42.4% | 0.14 | 9 | ✅ |
| ema_trend | fast=8, slow=144 | 0.92 | -42.5% | -54.2% | -0.18 | 6 | ✅ |
| rsi_revert | n=7, low=25, high=75 | 0.42 | -58.3% | -74.0% | -0.32 | 5 | ✅ |
| macd | fast=12, slow=26, signal=5 | 0.76 | -81.9% | -85.0% | -0.99 | 37 | ❌ |

![INJUSDT](INJUSDT.png)
