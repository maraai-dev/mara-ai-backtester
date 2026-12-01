# Mara AI — 1h leaderboard

Data from 2021-01-01 · fee 0.10% per side · params chosen on train (70%), shown on unseen test. Sorted by test return.

## BTCUSDT  (data from 2021-01-01, test 2025-02-21 → 2026-12-01)

| strategy | params | train Sharpe | test return | test max DD | test Sharpe | trades | beats B&H? |
|---|---|---:|---:|---:|---:|---:|:---:|
| buy & hold | — | — | -37.4% | -55.7% | -0.39 | 1 | — |
| rsi_dip_in_trend | trend=100, n=14, low=40, high=70 | 0.02 | 5.9% | -11.5% | 0.39 | 68 | ✅ |
| rsi_revert | n=14, low=20, high=55 | 0.17 | -7.0% | -21.6% | -0.18 | 25 | ✅ |
| sma_cross | fast=20, slow=100 | 0.63 | -40.3% | -46.9% | -0.86 | 106 | ❌ |
| bollinger_revert | n=50, k=2.0 | 0.03 | -42.0% | -49.2% | -0.99 | 142 | ❌ |
| donchian | entry=20, exit=30 | 0.43 | -42.8% | -48.4% | -0.88 | 143 | ❌ |
| ema_trend | fast=12, slow=89 | 0.72 | -52.2% | -56.3% | -1.34 | 154 | ❌ |
| macd | fast=12, slow=34, signal=9 | -0.88 | -68.2% | -74.0% | -2.01 | 563 | ❌ |

![BTCUSDT](BTCUSDT.png)

## ETHUSDT  (data from 2021-01-01, test 2025-02-21 → 2026-12-01)

| strategy | params | train Sharpe | test return | test max DD | test Sharpe | trades | beats B&H? |
|---|---|---:|---:|---:|---:|---:|:---:|
| buy & hold | — | — | -37.1% | -69.1% | -0.09 | 1 | — |
| donchian | entry=40, exit=10 | 0.70 | -12.6% | -34.6% | -0.1 | 154 | ✅ |
| rsi_revert | n=14, low=20, high=75 | 0.61 | -18.5% | -47.6% | -0.09 | 20 | ✅ |
| rsi_dip_in_trend | trend=100, n=14, low=40, high=70 | 0.52 | -23.9% | -25.8% | -0.99 | 64 | ✅ |
| ema_trend | fast=21, slow=55 | 0.86 | -49.5% | -61.0% | -0.71 | 148 | ❌ |
| bollinger_revert | n=30, k=2.5 | 0.08 | -51.6% | -59.0% | -0.97 | 148 | ❌ |
| sma_cross | fast=5, slow=100 | 0.79 | -53.9% | -67.9% | -0.84 | 194 | ❌ |
| macd | fast=12, slow=34, signal=9 | -0.01 | -69.6% | -79.6% | -1.32 | 552 | ❌ |

![ETHUSDT](ETHUSDT.png)

## SOLUSDT  (data from 2021-01-01, test 2025-02-21 → 2026-12-01)

| strategy | params | train Sharpe | test return | test max DD | test Sharpe | trades | beats B&H? |
|---|---|---:|---:|---:|---:|---:|:---:|
| buy & hold | — | — | -57.1% | -75.8% | -0.3 | 1 | — |
| bollinger_revert | n=50, k=2.5 | 0.77 | -33.4% | -48.9% | -0.37 | 107 | ✅ |
| rsi_revert | n=21, low=25, high=55 | 0.89 | -39.1% | -47.9% | -0.79 | 19 | ✅ |
| rsi_dip_in_trend | trend=200, n=7, low=40, high=70 | 1.05 | -56.2% | -57.2% | -1.55 | 170 | ✅ |
| donchian | entry=40, exit=30 | 1.13 | -57.8% | -67.8% | -0.82 | 104 | ❌ |
| sma_cross | fast=10, slow=150 | 1.70 | -59.3% | -71.1% | -0.86 | 121 | ❌ |
| ema_trend | fast=12, slow=144 | 1.76 | -59.9% | -68.7% | -0.92 | 116 | ❌ |
| macd | fast=12, slow=26, signal=9 | 0.63 | -69.8% | -78.9% | -1.06 | 590 | ❌ |

![SOLUSDT](SOLUSDT.png)

## BNBUSDT  (data from 2021-01-01, test 2025-02-21 → 2026-12-01)

| strategy | params | train Sharpe | test return | test max DD | test Sharpe | trades | beats B&H? |
|---|---|---:|---:|---:|---:|---:|:---:|
| buy & hold | — | — | -11.7% | -62.7% | 0.1 | 1 | — |
| donchian | entry=55, exit=30 | 0.79 | 7.6% | -24.6% | 0.29 | 88 | ✅ |
| ema_trend | fast=12, slow=89 | 1.54 | -20.2% | -44.5% | -0.24 | 139 | ❌ |
| rsi_revert | n=14, low=25, high=55 | 0.78 | -22.0% | -38.7% | -0.48 | 54 | ❌ |
| rsi_dip_in_trend | trend=100, n=14, low=40, high=60 | 1.17 | -23.2% | -25.3% | -1.49 | 72 | ❌ |
| sma_cross | fast=30, slow=150 | 1.49 | -27.2% | -56.6% | -0.37 | 72 | ❌ |
| bollinger_revert | n=30, k=2.0 | 0.32 | -39.7% | -54.5% | -0.79 | 213 | ❌ |
| macd | fast=12, slow=34, signal=9 | 0.62 | -54.3% | -68.6% | -1.21 | 554 | ❌ |

![BNBUSDT](BNBUSDT.png)

## XRPUSDT  (data from 2021-01-01, test 2025-02-21 → 2026-12-01)

| strategy | params | train Sharpe | test return | test max DD | test Sharpe | trades | beats B&H? |
|---|---|---:|---:|---:|---:|---:|:---:|
| buy & hold | — | — | -62.7% | -76.1% | -0.43 | 1 | — |
| rsi_revert | n=21, low=30, high=65 | 0.81 | 9.8% | -44.7% | 0.34 | 39 | ✅ |
| bollinger_revert | n=50, k=2.5 | 0.77 | -31.2% | -42.8% | -0.34 | 109 | ✅ |
| rsi_dip_in_trend | trend=100, n=7, low=30, high=70 | 0.24 | -39.8% | -42.0% | -1.66 | 76 | ✅ |
| donchian | entry=40, exit=30 | 0.63 | -45.9% | -60.0% | -0.52 | 102 | ✅ |
| sma_cross | fast=30, slow=100 | 0.93 | -50.6% | -62.3% | -0.6 | 102 | ✅ |
| ema_trend | fast=21, slow=34 | 0.93 | -54.3% | -70.2% | -0.68 | 190 | ✅ |
| macd | fast=12, slow=34, signal=9 | 0.28 | -63.7% | -72.6% | -0.9 | 556 | ❌ |

![XRPUSDT](XRPUSDT.png)

## ADAUSDT  (data from 2021-01-01, test 2025-02-21 → 2026-12-01)

| strategy | params | train Sharpe | test return | test max DD | test Sharpe | trades | beats B&H? |
|---|---|---:|---:|---:|---:|---:|:---:|
| buy & hold | — | — | -80.5% | -88.1% | -0.63 | 1 | — |
| rsi_dip_in_trend | trend=100, n=14, low=40, high=70 | 0.27 | 12.2% | -23.5% | 0.4 | 60 | ✅ |
| bollinger_revert | n=30, k=2.5 | 0.80 | -24.7% | -54.9% | -0.14 | 158 | ✅ |
| rsi_revert | n=21, low=30, high=55 | 1.25 | -33.4% | -49.1% | -0.34 | 47 | ✅ |
| donchian | entry=80, exit=30 | 0.84 | -41.8% | -62.2% | -0.42 | 67 | ✅ |
| ema_trend | fast=21, slow=89 | 1.03 | -56.0% | -77.2% | -0.49 | 109 | ✅ |
| sma_cross | fast=10, slow=100 | 1.16 | -58.2% | -79.3% | -0.53 | 137 | ✅ |
| macd | fast=12, slow=26, signal=9 | -0.04 | -80.3% | -87.9% | -1.27 | 601 | ✅ |

![ADAUSDT](ADAUSDT.png)

## DOGEUSDT  (data from 2021-01-01, test 2025-02-21 → 2026-12-01)

| strategy | params | train Sharpe | test return | test max DD | test Sharpe | trades | beats B&H? |
|---|---|---:|---:|---:|---:|---:|:---:|
| buy & hold | — | — | -75.9% | -82.7% | -0.64 | 1 | — |
| rsi_revert | n=21, low=20, high=55 | 1.12 | 80.6% | -16.4% | 1.6 | 11 | ✅ |
| rsi_dip_in_trend | trend=200, n=14, low=40, high=70 | 1.01 | -30.8% | -36.7% | -0.75 | 68 | ✅ |
| bollinger_revert | n=50, k=2.5 | 0.55 | -35.9% | -47.4% | -0.33 | 112 | ✅ |
| donchian | entry=80, exit=30 | 1.14 | -36.1% | -52.0% | -0.39 | 68 | ✅ |
| sma_cross | fast=30, slow=200 | 1.51 | -58.6% | -66.3% | -0.78 | 62 | ✅ |
| ema_trend | fast=12, slow=144 | 1.46 | -70.8% | -73.0% | -1.19 | 117 | ✅ |
| macd | fast=12, slow=26, signal=9 | 0.78 | -75.1% | -82.6% | -1.16 | 598 | ✅ |

![DOGEUSDT](DOGEUSDT.png)

## AVAXUSDT  (data from 2021-01-01, test 2025-02-21 → 2026-12-01)

| strategy | params | train Sharpe | test return | test max DD | test Sharpe | trades | beats B&H? |
|---|---|---:|---:|---:|---:|---:|:---:|
| buy & hold | — | — | -73.2% | -83.4% | -0.52 | 1 | — |
| macd | fast=12, slow=34, signal=9 | 0.22 | -30.1% | -65.9% | -0.07 | 559 | ✅ |
| bollinger_revert | n=30, k=2.0 | 0.36 | -43.8% | -62.6% | -0.42 | 217 | ✅ |
| rsi_revert | n=21, low=20, high=75 | 0.84 | -57.7% | -63.5% | -1.14 | 4 | ✅ |
| donchian | entry=80, exit=30 | 1.13 | -58.9% | -64.4% | -1.01 | 69 | ✅ |
| rsi_dip_in_trend | trend=100, n=7, low=40, high=70 | 1.14 | -74.7% | -75.5% | -2.7 | 175 | ❌ |
| ema_trend | fast=12, slow=89 | 1.87 | -79.7% | -82.7% | -1.52 | 161 | ❌ |
| sma_cross | fast=5, slow=100 | 1.67 | -79.9% | -82.7% | -1.48 | 202 | ❌ |

![AVAXUSDT](AVAXUSDT.png)

## LINKUSDT  (data from 2021-01-01, test 2025-02-21 → 2026-12-01)

| strategy | params | train Sharpe | test return | test max DD | test Sharpe | trades | beats B&H? |
|---|---|---:|---:|---:|---:|---:|:---:|
| buy & hold | — | — | -48.6% | -74.3% | -0.09 | 1 | — |
| rsi_revert | n=14, low=20, high=55 | 1.17 | 9.8% | -24.6% | 0.34 | 22 | ✅ |
| bollinger_revert | n=20, k=2.5 | 0.31 | -0.3% | -38.9% | 0.2 | 196 | ✅ |
| rsi_dip_in_trend | trend=100, n=14, low=40, high=60 | 0.44 | -21.9% | -26.4% | -0.76 | 71 | ✅ |
| donchian | entry=55, exit=30 | 0.37 | -40.9% | -52.4% | -0.44 | 85 | ✅ |
| macd | fast=12, slow=34, signal=9 | -0.23 | -56.5% | -73.0% | -0.6 | 582 | ❌ |
| sma_cross | fast=30, slow=100 | 0.66 | -62.8% | -71.6% | -0.82 | 99 | ❌ |
| ema_trend | fast=21, slow=55 | 0.55 | -77.4% | -82.0% | -1.38 | 153 | ❌ |

![LINKUSDT](LINKUSDT.png)

## DOTUSDT  (data from 2021-01-01, test 2025-02-21 → 2026-12-01)

| strategy | params | train Sharpe | test return | test max DD | test Sharpe | trades | beats B&H? |
|---|---|---:|---:|---:|---:|---:|:---:|
| buy & hold | — | — | -86.8% | -88.3% | -0.98 | 1 | — |
| bollinger_revert | n=30, k=2.5 | 0.70 | 58.2% | -27.9% | 0.81 | 156 | ✅ |
| rsi_revert | n=21, low=20, high=65 | 0.77 | -2.2% | -26.0% | 0.05 | 4 | ✅ |
| rsi_dip_in_trend | trend=100, n=14, low=40, high=70 | 0.27 | -30.0% | -36.5% | -1.16 | 51 | ✅ |
| sma_cross | fast=10, slow=200 | 0.75 | -63.4% | -67.3% | -0.89 | 83 | ✅ |
| donchian | entry=55, exit=30 | 0.23 | -68.7% | -70.2% | -1.25 | 90 | ✅ |
| ema_trend | fast=21, slow=55 | 0.54 | -81.3% | -82.5% | -1.63 | 143 | ✅ |
| macd | fast=12, slow=34, signal=9 | -0.37 | -84.5% | -87.9% | -1.55 | 574 | ✅ |

![DOTUSDT](DOTUSDT.png)

## LTCUSDT  (data from 2021-01-01, test 2025-02-21 → 2026-12-01)

| strategy | params | train Sharpe | test return | test max DD | test Sharpe | trades | beats B&H? |
|---|---|---:|---:|---:|---:|---:|:---:|
| buy & hold | — | — | -65.9% | -71.5% | -0.53 | 1 | — |
| bollinger_revert | n=50, k=2.0 | 0.11 | 26.2% | -31.2% | 0.52 | 160 | ✅ |
| rsi_revert | n=21, low=25, high=75 | 0.85 | -37.8% | -63.8% | -0.41 | 9 | ✅ |
| rsi_dip_in_trend | trend=100, n=7, low=40, high=60 | 0.56 | -52.8% | -61.0% | -1.55 | 210 | ✅ |
| ema_trend | fast=21, slow=89 | 0.20 | -76.2% | -79.7% | -1.55 | 117 | ❌ |
| donchian | entry=20, exit=30 | 0.06 | -80.9% | -81.1% | -1.52 | 153 | ❌ |
| macd | fast=12, slow=34, signal=9 | -0.97 | -85.7% | -87.9% | -2.02 | 603 | ❌ |
| sma_cross | fast=10, slow=50 | 0.36 | -86.7% | -87.5% | -2.1 | 250 | ❌ |

![LTCUSDT](LTCUSDT.png)

## TRXUSDT  (data from 2021-01-01, test 2025-02-21 → 2026-12-01)

| strategy | params | train Sharpe | test return | test max DD | test Sharpe | trades | beats B&H? |
|---|---|---:|---:|---:|---:|---:|:---:|
| buy & hold | — | — | 21.5% | -27.1% | 0.52 | 1 | — |
| rsi_revert | n=21, low=25, high=65 | 1.34 | 16.0% | -13.4% | 0.73 | 25 | ❌ |
| rsi_dip_in_trend | trend=200, n=14, low=30, high=70 | 0.58 | -2.2% | -6.4% | -0.24 | 25 | ❌ |
| bollinger_revert | n=50, k=2.5 | 0.31 | -14.7% | -27.0% | -0.52 | 83 | ❌ |
| ema_trend | fast=21, slow=55 | 0.85 | -29.8% | -30.8% | -0.78 | 152 | ❌ |
| sma_cross | fast=5, slow=100 | 1.03 | -30.4% | -33.7% | -0.81 | 195 | ❌ |
| donchian | entry=40, exit=10 | 0.75 | -32.9% | -35.7% | -1.38 | 176 | ❌ |
| macd | fast=12, slow=34, signal=9 | 0.37 | -53.7% | -59.0% | -2.07 | 562 | ❌ |

![TRXUSDT](TRXUSDT.png)

## ATOMUSDT  (data from 2021-01-01, test 2025-02-21 → 2026-12-01)

| strategy | params | train Sharpe | test return | test max DD | test Sharpe | trades | beats B&H? |
|---|---|---:|---:|---:|---:|---:|:---:|
| buy & hold | — | — | -75.2% | -79.1% | -0.68 | 1 | — |
| rsi_revert | n=14, low=25, high=55 | 1.11 | 50.2% | -26.1% | 0.91 | 57 | ✅ |
| bollinger_revert | n=30, k=2.5 | 0.67 | -12.6% | -32.1% | -0.01 | 130 | ✅ |
| rsi_dip_in_trend | trend=100, n=7, low=30, high=60 | 0.79 | -23.6% | -33.0% | -1.09 | 86 | ✅ |
| sma_cross | fast=20, slow=200 | 0.72 | -59.1% | -60.6% | -0.86 | 59 | ✅ |
| ema_trend | fast=8, slow=89 | 0.70 | -59.6% | -60.3% | -0.84 | 169 | ✅ |
| macd | fast=12, slow=26, signal=9 | -0.15 | -76.0% | -82.0% | -1.29 | 603 | ❌ |
| donchian | entry=40, exit=30 | 0.31 | -76.4% | -76.6% | -1.53 | 113 | ❌ |

![ATOMUSDT](ATOMUSDT.png)

## NEARUSDT  (data from 2021-01-01, test 2025-02-21 → 2026-12-01)

| strategy | params | train Sharpe | test return | test max DD | test Sharpe | trades | beats B&H? |
|---|---|---:|---:|---:|---:|---:|:---:|
| buy & hold | — | — | -2.4% | -73.9% | 0.49 | 1 | — |
| bollinger_revert | n=20, k=2.5 | 0.48 | 7.5% | -43.7% | 0.31 | 166 | ✅ |
| rsi_revert | n=21, low=20, high=65 | 0.55 | -2.7% | -23.5% | -0.03 | 2 | ❌ |
| macd | fast=12, slow=34, signal=9 | -0.38 | -7.2% | -70.2% | 0.3 | 561 | ❌ |
| donchian | entry=40, exit=30 | 0.67 | -28.3% | -56.2% | 0.09 | 111 | ❌ |
| rsi_dip_in_trend | trend=200, n=7, low=40, high=60 | 1.20 | -34.0% | -48.5% | -0.47 | 229 | ❌ |
| sma_cross | fast=30, slow=200 | 1.17 | -41.3% | -74.1% | -0.08 | 70 | ❌ |
| ema_trend | fast=21, slow=34 | 1.03 | -49.5% | -69.3% | -0.17 | 192 | ❌ |

![NEARUSDT](NEARUSDT.png)

## UNIUSDT  (data from 2021-01-01, test 2025-02-21 → 2026-12-01)

| strategy | params | train Sharpe | test return | test max DD | test Sharpe | trades | beats B&H? |
|---|---|---:|---:|---:|---:|---:|:---:|
| buy & hold | — | — | -44.1% | -80.8% | 0.16 | 1 | — |
| rsi_dip_in_trend | trend=100, n=14, low=40, high=60 | 1.05 | -14.0% | -34.3% | -0.4 | 67 | ✅ |
| donchian | entry=55, exit=30 | 0.47 | -14.0% | -66.4% | 0.17 | 84 | ✅ |
| bollinger_revert | n=30, k=2.5 | 0.33 | -40.1% | -57.4% | -0.38 | 136 | ✅ |
| rsi_revert | n=14, low=25, high=75 | 0.90 | -54.6% | -79.2% | -0.32 | 26 | ❌ |
| ema_trend | fast=12, slow=89 | 0.65 | -57.3% | -74.4% | -0.36 | 149 | ❌ |
| sma_cross | fast=10, slow=100 | 0.43 | -60.8% | -77.1% | -0.42 | 156 | ❌ |
| macd | fast=12, slow=26, signal=9 | -0.21 | -61.0% | -73.6% | -0.42 | 623 | ❌ |

![UNIUSDT](UNIUSDT.png)

## AAVEUSDT  (data from 2021-01-01, test 2025-02-21 → 2026-12-01)

| strategy | params | train Sharpe | test return | test max DD | test Sharpe | trades | beats B&H? |
|---|---|---:|---:|---:|---:|---:|:---:|
| buy & hold | — | — | -59.9% | -84.1% | -0.14 | 1 | — |
| bollinger_revert | n=50, k=2.0 | 0.29 | 7.4% | -56.0% | 0.34 | 148 | ✅ |
| rsi_dip_in_trend | trend=200, n=7, low=40, high=60 | 0.87 | -23.1% | -38.2% | -0.31 | 229 | ✅ |
| rsi_revert | n=14, low=25, high=75 | 0.77 | -29.2% | -66.5% | 0.02 | 32 | ✅ |
| sma_cross | fast=10, slow=200 | 0.98 | -30.2% | -68.2% | -0.06 | 90 | ✅ |
| donchian | entry=80, exit=20 | 0.35 | -53.2% | -66.9% | -0.83 | 86 | ✅ |
| macd | fast=12, slow=34, signal=9 | -0.16 | -57.9% | -73.5% | -0.48 | 547 | ✅ |
| ema_trend | fast=21, slow=55 | 0.64 | -73.4% | -83.6% | -0.99 | 153 | ❌ |

![AAVEUSDT](AAVEUSDT.png)

## FILUSDT  (data from 2021-01-01, test 2025-02-21 → 2026-12-01)

| strategy | params | train Sharpe | test return | test max DD | test Sharpe | trades | beats B&H? |
|---|---|---:|---:|---:|---:|---:|:---:|
| buy & hold | — | — | -84.3% | -86.2% | -0.59 | 1 | — |
| rsi_revert | n=14, low=20, high=55 | 0.24 | 56.1% | -13.1% | 1.17 | 23 | ✅ |
| rsi_dip_in_trend | trend=200, n=14, low=30, high=70 | 0.26 | 12.4% | -15.9% | 0.58 | 17 | ✅ |
| bollinger_revert | n=30, k=2.5 | -0.37 | 2.1% | -48.4% | 0.27 | 151 | ✅ |
| donchian | entry=80, exit=20 | 1.30 | -38.8% | -51.3% | -0.26 | 75 | ✅ |
| macd | fast=12, slow=34, signal=9 | -0.17 | -76.5% | -90.6% | -0.83 | 573 | ✅ |
| ema_trend | fast=21, slow=144 | 0.99 | -84.0% | -87.1% | -1.27 | 100 | ✅ |
| sma_cross | fast=20, slow=150 | 1.23 | -88.0% | -88.5% | -1.55 | 101 | ❌ |

![FILUSDT](FILUSDT.png)

## INJUSDT  (data from 2021-01-01, test 2025-02-21 → 2026-12-01)

| strategy | params | train Sharpe | test return | test max DD | test Sharpe | trades | beats B&H? |
|---|---|---:|---:|---:|---:|---:|:---:|
| buy & hold | — | — | -60.4% | -83.3% | 0.03 | 1 | — |
| rsi_revert | n=14, low=20, high=55 | 1.17 | 3.3% | -30.3% | 0.23 | 18 | ✅ |
| bollinger_revert | n=50, k=2.5 | 0.87 | -19.8% | -63.6% | 0.06 | 93 | ✅ |
| donchian | entry=20, exit=20 | 0.31 | -66.5% | -75.7% | -0.54 | 176 | ❌ |
| ema_trend | fast=21, slow=144 | 0.78 | -69.2% | -73.1% | -0.63 | 92 | ❌ |
| macd | fast=12, slow=34, signal=9 | 0.17 | -69.6% | -79.2% | -0.54 | 573 | ❌ |
| rsi_dip_in_trend | trend=200, n=7, low=40, high=70 | 0.79 | -74.2% | -74.1% | -1.68 | 160 | ❌ |
| sma_cross | fast=30, slow=150 | 0.90 | -76.7% | -77.4% | -0.85 | 70 | ❌ |

![INJUSDT](INJUSDT.png)

## SUIUSDT  (data from 2023-05-03, test 2025-11-04 → 2026-12-01)

| strategy | params | train Sharpe | test return | test max DD | test Sharpe | trades | beats B&H? |
|---|---|---:|---:|---:|---:|---:|:---:|
| buy & hold | — | — | -66.4% | -73.1% | -0.77 | 1 | — |
| rsi_dip_in_trend | trend=200, n=7, low=30, high=60 | 1.23 | -3.9% | -12.8% | -0.09 | 45 | ✅ |
| donchian | entry=80, exit=20 | 0.42 | -7.4% | -33.5% | 0.05 | 42 | ✅ |
| rsi_revert | n=21, low=25, high=65 | 1.37 | -17.4% | -47.9% | -0.16 | 13 | ✅ |
| bollinger_revert | n=30, k=2.0 | 0.58 | -23.3% | -50.1% | -0.27 | 144 | ✅ |
| sma_cross | fast=10, slow=150 | 0.86 | -40.0% | -52.2% | -0.57 | 66 | ✅ |
| ema_trend | fast=12, slow=34 | 0.32 | -66.3% | -67.6% | -1.47 | 159 | ✅ |
| macd | fast=12, slow=21, signal=9 | -0.12 | -75.3% | -77.2% | -1.81 | 394 | ❌ |

![SUIUSDT](SUIUSDT.png)

## TONUSDT  (data from 2024-08-08, test 2025-12-04 → 2026-06-30)

| strategy | params | train Sharpe | test return | test max DD | test Sharpe | trades | beats B&H? |
|---|---|---:|---:|---:|---:|---:|:---:|
| buy & hold | — | — | 0.2% | -49.4% | 0.43 | 1 | — |
| donchian | entry=40, exit=20 | -0.74 | 54.9% | -32.0% | 1.57 | 33 | ✅ |
| rsi_dip_in_trend | trend=200, n=7, low=30, high=60 | 1.25 | 34.7% | -9.9% | 2.44 | 34 | ✅ |
| sma_cross | fast=10, slow=200 | -0.74 | 28.2% | -42.1% | 1.01 | 25 | ✅ |
| rsi_revert | n=21, low=20, high=55 | 0.84 | 7.0% | -4.1% | 1.34 | 3 | ✅ |
| ema_trend | fast=21, slow=89 | -0.83 | 0.5% | -45.7% | 0.34 | 34 | ✅ |
| bollinger_revert | n=50, k=1.5 | -0.49 | -27.4% | -42.5% | -0.98 | 58 | ❌ |
| macd | fast=8, slow=34, signal=9 | -2.06 | -68.4% | -69.2% | -2.84 | 240 | ❌ |

![TONUSDT](TONUSDT.png)
