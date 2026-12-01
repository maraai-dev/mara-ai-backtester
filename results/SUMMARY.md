# Mara AI — summary across all coins

Run: 2026-12-01 21:20 UTC · data from 2021-01-01 · fee 0.10% per side · train/test 70/30 · 20 coins · computed in 14 min

Each strategy: params picked on train, judged on unseen test data, vs buy & hold of the same coin.

- **beats B&H** — share of coins where the strategy returned more than holding
- **profitable** — share of coins where the strategy made money at all
- **Sharpe decay** — median (train Sharpe − test Sharpe). Big number = curve-fitted

## 1h  ·  median buy & hold on test: -60.2%  ·  [details](1h/LEADERBOARD.md)

| strategy | beats B&H | profitable | median test return | median max DD | Sharpe decay |
|---|---:|---:|---:|---:|---:|
| rsi_revert | 80% of 20 | 40% | -4.8% | -34.5% | 0.73 |
| rsi_dip_in_trend | 75% of 20 | 20% | -23.4% | -33.6% | 1.48 |
| bollinger_revert | 75% of 20 | 25% | -24.0% | -48.7% | 0.79 |
| donchian | 65% of 20 | 10% | -41.3% | -58.1% | 1.22 |
| sma_cross | 40% of 20 | 5% | -58.4% | -68.0% | 1.63 |
| ema_trend | 40% of 20 | 5% | -59.7% | -71.6% | 1.70 |
| macd | 30% of 20 | 0% | -69.0% | -75.6% | 1.14 |

## 4h  ·  median buy & hold on test: -61.6%  ·  [details](4h/LEADERBOARD.md)

| strategy | beats B&H | profitable | median test return | median max DD | Sharpe decay |
|---|---:|---:|---:|---:|---:|
| rsi_revert | 90% of 20 | 60% | +8.9% | -31.5% | 0.52 |
| bollinger_revert | 90% of 20 | 45% | -2.6% | -42.9% | 0.31 |
| rsi_dip_in_trend | 90% of 20 | 35% | -10.8% | -21.2% | 1.21 |
| ema_trend | 80% of 20 | 20% | -27.1% | -60.2% | 1.01 |
| donchian | 85% of 20 | 15% | -36.8% | -52.9% | 1.13 |
| sma_cross | 90% of 20 | 25% | -38.5% | -65.1% | 1.22 |
| macd | 60% of 20 | 5% | -55.0% | -67.2% | 1.14 |

## 1d  ·  median buy & hold on test: -60.3%  ·  [details](1d/LEADERBOARD.md)

| strategy | beats B&H | profitable | median test return | median max DD | Sharpe decay |
|---|---:|---:|---:|---:|---:|
| rsi_dip_in_trend | 83% of 18 | 39% | -11.7% | -21.1% | 0.88 |
| bollinger_revert | 83% of 18 | 39% | -12.1% | -43.1% | 0.39 |
| sma_cross | 100% of 18 | 28% | -18.7% | -50.5% | 1.04 |
| ema_trend | 89% of 18 | 17% | -19.0% | -49.5% | 1.01 |
| donchian | 100% of 18 | 28% | -22.0% | -50.0% | 1.05 |
| rsi_revert | 89% of 18 | 22% | -24.7% | -55.9% | 0.71 |
| macd | 67% of 18 | 17% | -37.6% | -61.0% | 1.43 |
