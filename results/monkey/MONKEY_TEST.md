# Mara AI — monkey test: skill or luck?

Run: 2026-12-04 12:01 UTC · 500 monkeys per coin

For each coin we take the strategy's real walk-forward trades and build random bots that make **the same number of trades with the same holding times**, just at random moments. Same coin, same period, same fees and funding.

- **percentile** — share of monkeys the strategy beat. 50% = coin-flip timing.
- **≥95th** — coins where the strategy beat at least 95% of monkeys (unlikely to be luck).

If the entry signal carried no information, you'd expect a median percentile near 50% and only ~1 coin in 20 above the 95th by chance.

| interval | strategy | median percentile | coins ≥95th | coins ≤5th | median strategy | median monkey |
|---|---|---:|---:|---:|---:|---:|
| 1h | rsi_dip_in_trend | 90% | 4/20 | 1/20 | +30.9% | -31.0% |
| 4h | ema_trend | 75% | 0/20 | 0/20 | +13.9% | -51.7% |
| 1d | ema_trend | 56% | 0/20 | 1/20 | -8.4% | -37.8% |
| 4h | BEST long+short | 36% | 1/20 | 2/20 | -63.1% | -45.7% |

Computed in 2 min.

## Details

![rsi_dip_in_trend 1h](BTC_1h_rsi_dip_in_trend.png)

### 1h · rsi_dip_in_trend

| coin | strategy | median monkey | beats monkeys | trades |
|---|---:|---:|---:|---:|
| NEARUSDT | +389.1% | -33.1% | 100% | 370 |
| INJUSDT | +256.4% | -19.0% | 99% | 288 |
| LTCUSDT | +30.8% | -42.5% | 96% | 401 |
| LINKUSDT | +51.6% | -33.9% | 95% | 359 |
| ATOMUSDT | +47.9% | -35.7% | 94% | 323 |
| UNIUSDT | +54.7% | -40.4% | 94% | 316 |
| SUIUSDT | +63.7% | -13.9% | 93% | 164 |
| DOGEUSDT | +48.1% | -28.9% | 93% | 215 |
| SOLUSDT | +118.5% | -18.4% | 91% | 356 |
| BNBUSDT | +36.8% | -17.9% | 90% | 302 |
| DOTUSDT | +30.9% | -36.1% | 89% | 245 |
| AAVEUSDT | +28.8% | -41.9% | 89% | 437 |
| BTCUSDT | +12.0% | -16.6% | 86% | 198 |
| TONUSDT | +4.1% | -17.2% | 84% | 113 |
| AVAXUSDT | +27.2% | -33.8% | 83% | 342 |
| TRXUSDT | +9.5% | -9.3% | 75% | 194 |
| ADAUSDT | -43.1% | -34.0% | 38% | 255 |
| FILUSDT | -73.9% | -43.2% | 7% | 255 |
| XRPUSDT | -53.0% | -19.4% | 6% | 188 |
| ETHUSDT | -66.8% | -26.4% | 2% | 238 |
![ema_trend 4h](BTC_4h_ema_trend.png)

### 4h · ema_trend

| coin | strategy | median monkey | beats monkeys | trades |
|---|---:|---:|---:|---:|
| DOGEUSDT | +122.7% | -52.2% | 93% | 91 |
| AVAXUSDT | +40.1% | -69.3% | 93% | 94 |
| ETHUSDT | +54.9% | -39.1% | 91% | 83 |
| NEARUSDT | +96.6% | -57.1% | 91% | 128 |
| BTCUSDT | +77.3% | -5.7% | 88% | 79 |
| SOLUSDT | +142.1% | -29.9% | 87% | 112 |
| DOTUSDT | -49.5% | -76.1% | 83% | 91 |
| UNIUSDT | +3.6% | -59.4% | 80% | 99 |
| SUIUSDT | +38.9% | -28.3% | 79% | 41 |
| LINKUSDT | -13.1% | -52.0% | 75% | 123 |
| ADAUSDT | -42.4% | -64.6% | 74% | 124 |
| FILUSDT | -71.8% | -82.4% | 67% | 125 |
| XRPUSDT | +8.1% | -21.6% | 65% | 116 |
| INJUSDT | +19.7% | -21.5% | 64% | 70 |
| AAVEUSDT | -33.8% | -51.3% | 61% | 105 |
| BNBUSDT | +29.1% | +10.5% | 60% | 108 |
| ATOMUSDT | -78.5% | -73.9% | 41% | 120 |
| TONUSDT | -43.4% | -21.5% | 21% | 34 |
| LTCUSDT | -80.3% | -53.9% | 16% | 116 |
| TRXUSDT | +25.5% | +145.4% | 10% | 92 |
![ema_trend 1d](BTC_1d_ema_trend.png)

### 1d · ema_trend

| coin | strategy | median monkey | beats monkeys | trades |
|---|---:|---:|---:|---:|
| BNBUSDT | +209.3% | +35.1% | 92% | 21 |
| NEARUSDT | +47.1% | -48.1% | 82% | 24 |
| ADAUSDT | +9.0% | -50.0% | 80% | 19 |
| UNIUSDT | +12.3% | -36.7% | 76% | 21 |
| LINKUSDT | +6.9% | -38.9% | 73% | 22 |
| SUIUSDT | +44.7% | -18.7% | 73% | 12 |
| ATOMUSDT | -52.0% | -64.8% | 65% | 20 |
| INJUSDT | +14.7% | -13.5% | 60% | 16 |
| SOLUSDT | +18.1% | -3.2% | 58% | 24 |
| BTCUSDT | +19.6% | +7.8% | 56% | 22 |
| AAVEUSDT | -29.0% | -39.5% | 56% | 18 |
| AVAXUSDT | -51.9% | -58.6% | 56% | 19 |
| DOTUSDT | -61.4% | -62.7% | 51% | 22 |
| FILUSDT | -72.0% | -68.5% | 44% | 16 |
| DOGEUSDT | -49.9% | -40.1% | 43% | 20 |
| ETHUSDT | -42.2% | -30.6% | 41% | 21 |
| TONUSDT | -23.8% | -14.4% | 34% | 4 |
| XRPUSDT | -42.0% | -0.5% | 29% | 21 |
| LTCUSDT | -81.3% | -45.6% | 6% | 25 |
| TRXUSDT | +59.7% | +221.3% | 5% | 25 |
![BEST long+short 4h](BTC_4h_BEST_longandshort.png)

### 4h · BEST long+short

| coin | strategy | median monkey | beats monkeys | trades |
|---|---:|---:|---:|---:|
| FILUSDT | +504.0% | -87.0% | 98% | 379 |
| TRXUSDT | +87.4% | -18.8% | 94% | 134 |
| TONUSDT | +10.1% | -21.7% | 77% | 25 |
| BTCUSDT | +18.1% | -27.6% | 74% | 120 |
| ATOMUSDT | -33.4% | -64.5% | 70% | 237 |
| LTCUSDT | -37.2% | -63.7% | 67% | 245 |
| ETHUSDT | -39.1% | -42.0% | 53% | 147 |
| AVAXUSDT | -74.4% | -76.1% | 52% | 283 |
| INJUSDT | -56.3% | -40.7% | 41% | 186 |
| LINKUSDT | -47.5% | -30.7% | 36% | 62 |
| NEARUSDT | -86.8% | -74.1% | 35% | 209 |
| ADAUSDT | -65.9% | -49.1% | 34% | 128 |
| DOGEUSDT | -87.9% | -68.3% | 24% | 292 |
| DOTUSDT | -78.4% | -51.2% | 22% | 144 |
| SUIUSDT | -80.7% | -38.7% | 14% | 83 |
| BNBUSDT | -60.3% | -19.3% | 12% | 89 |
| SOLUSDT | -89.2% | -48.7% | 11% | 204 |
| AAVEUSDT | -88.6% | -48.9% | 9% | 157 |
| UNIUSDT | -91.2% | -42.8% | 3% | 77 |
| XRPUSDT | -87.1% | -27.9% | 3% | 109 |