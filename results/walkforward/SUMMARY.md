# Mara AI — walk-forward on perpetual futures

Run: 2026-12-01 21:53 UTC · computed in 11 min

Every month the parameters are **re-picked using only past data**, then traded for the next month. The monthly pieces are stitched into one out-of-sample curve: this is how a bot would actually have run.

Binance USDT-M perps from 2021-01-01 · taker fee 0.05% per side · **real historical funding** included (longs pay, shorts receive) · no leverage, no slippage.

- `*_ls` strategies can go **short**; the rest are long or flat
- **BEST long-only / BEST long+short**: each month pick whichever strategy+params had the best Sharpe over the training window (a simple strategy-selector bot)

## 1h  ·  20 coins  ·  median buy & hold: -59.7%  ·  median funding paid by a holder: +34.6%  ·  [details](1h/LEADERBOARD.md)

| strategy | profitable | beats B&H | median return | median CAGR | median max DD | median Sharpe |
|---|---:|---:|---:|---:|---:|---:|
| rsi_dip_in_trend | 16/20 | 14/20 | +30.8% | +5.1% | -37.4% | 0.33 |
| rsi_revert | 8/20 | 12/20 | -18.3% | -4.4% | -64.1% | 0.14 |
| sma_cross | 9/20 | 13/20 | -30.4% | -8.1% | -79.2% | 0.16 |
| **BEST long-only** | 8/20 | 10/20 | -33.8% | -7.3% | -63.0% | -0.01 |
| donchian | 5/20 | 8/20 | -45.4% | -14.9% | -77.7% | -0.02 |
| rsi_ls | 3/20 | 9/20 | -47.3% | -12.9% | -76.4% | -0.13 |
| bollinger_revert | 5/20 | 11/20 | -52.8% | -14.0% | -72.8% | -0.02 |
| **buy & hold (perp)** | 8/20 | — | -59.7% | -15.7% | -91.1% | 0.25 |
| ema_trend | 4/20 | 9/20 | -62.9% | -18.0% | -86.0% | -0.05 |
| **BEST long+short** | 2/20 | 8/20 | -73.0% | -22.6% | -84.3% | -0.18 |
| sma_ls | 1/20 | 5/20 | -86.9% | -33.6% | -93.7% | -0.01 |
| macd | 1/20 | 3/20 | -88.1% | -36.9% | -92.3% | -0.29 |
| donchian_ls | 0/20 | 3/20 | -91.0% | -35.9% | -96.9% | -0.36 |
| bollinger_ls | 1/20 | 5/20 | -92.3% | -39.3% | -95.9% | -0.31 |
| ema_ls | 1/20 | 4/20 | -92.4% | -38.9% | -96.2% | -0.24 |
| macd_ls | 0/20 | 0/20 | -99.2% | -62.8% | -99.6% | -0.69 |

What the long+short selector picked (share of months): rsi_revert 31%, rsi_dip_in_trend 19%, rsi_ls 15%, sma_ls 6%, sma_cross 5%

## 4h  ·  20 coins  ·  median buy & hold: -70.9%  ·  median funding paid by a holder: +24.2%  ·  [details](4h/LEADERBOARD.md)

| strategy | profitable | beats B&H | median return | median CAGR | median max DD | median Sharpe |
|---|---:|---:|---:|---:|---:|---:|
| ema_trend | 12/20 | 17/20 | +13.9% | +3.2% | -71.6% | 0.32 |
| rsi_revert | 9/20 | 16/20 | -17.0% | -3.9% | -61.5% | 0.14 |
| donchian | 8/20 | 17/20 | -17.2% | -6.0% | -71.3% | 0.15 |
| rsi_dip_in_trend | 5/20 | 14/20 | -18.5% | -5.2% | -44.8% | -0.13 |
| sma_cross | 8/20 | 18/20 | -23.5% | -6.4% | -74.0% | 0.18 |
| macd | 2/20 | 16/20 | -41.6% | -11.3% | -75.8% | 0.07 |
| sma_ls | 2/20 | 9/20 | -49.9% | -18.1% | -93.5% | 0.16 |
| ema_ls | 7/20 | 11/20 | -50.6% | -15.7% | -85.8% | 0.27 |
| **BEST long-only** | 5/20 | 13/20 | -51.4% | -13.7% | -68.7% | -0.16 |
| bollinger_revert | 4/20 | 12/20 | -53.7% | -16.6% | -67.9% | -0.10 |
| rsi_ls | 5/20 | 13/20 | -54.6% | -14.9% | -74.2% | -0.08 |
| **BEST long+short** | 4/20 | 10/20 | -63.1% | -21.0% | -82.6% | -0.16 |
| **buy & hold (perp)** | 2/20 | — | -70.9% | -24.1% | -89.5% | 0.16 |
| macd_ls | 2/20 | 8/20 | -80.3% | -28.3% | -92.3% | -0.05 |
| bollinger_ls | 0/20 | 5/20 | -81.0% | -36.9% | -92.2% | -0.30 |
| donchian_ls | 2/20 | 12/20 | -81.8% | -29.5% | -92.8% | -0.09 |

What the long+short selector picked (share of months): rsi_revert 33%, rsi_dip_in_trend 15%, rsi_ls 14%, sma_ls 10%, macd_ls 8%

## 1d  ·  20 coins  ·  median buy & hold: -72.1%  ·  median funding paid by a holder: +24.1%  ·  [details](1d/LEADERBOARD.md)

| strategy | profitable | beats B&H | median return | median CAGR | median max DD | median Sharpe |
|---|---:|---:|---:|---:|---:|---:|
| ema_trend | 10/20 | 17/20 | -8.4% | -2.7% | -68.4% | 0.24 |
| donchian | 8/20 | 17/20 | -21.8% | -6.2% | -69.3% | 0.09 |
| macd | 6/20 | 17/20 | -23.5% | -5.3% | -71.0% | 0.20 |
| rsi_dip_in_trend | 3/20 | 17/20 | -24.5% | -7.9% | -44.6% | -0.20 |
| rsi_revert | 6/20 | 16/20 | -30.8% | -8.0% | -62.8% | 0.11 |
| sma_cross | 7/20 | 17/20 | -35.6% | -11.5% | -70.2% | 0.12 |
| rsi_ls | 5/20 | 11/20 | -36.4% | -11.4% | -78.1% | -0.01 |
| bollinger_revert | 6/20 | 14/20 | -41.2% | -13.7% | -61.5% | -0.07 |
| donchian_ls | 5/20 | 15/20 | -47.4% | -15.8% | -85.7% | 0.07 |
| **BEST long-only** | 5/20 | 13/20 | -51.0% | -19.0% | -69.8% | -0.13 |
| macd_ls | 7/20 | 13/20 | -52.7% | -14.1% | -90.4% | 0.20 |
| **BEST long+short** | 7/20 | 11/20 | -55.2% | -21.9% | -79.9% | -0.07 |
| ema_ls | 1/20 | 9/20 | -62.7% | -22.4% | -94.3% | 0.13 |
| sma_ls | 3/20 | 11/20 | -70.5% | -23.3% | -92.9% | 0.15 |
| **buy & hold (perp)** | 2/20 | — | -72.1% | -24.6% | -88.8% | 0.14 |
| bollinger_ls | 0/20 | 8/20 | -83.5% | -36.5% | -89.7% | -0.25 |

What the long+short selector picked (share of months): rsi_revert 26%, rsi_ls 20%, macd_ls 11%, rsi_dip_in_trend 7%, bollinger_revert 6%
