# 🤖 Mara AI paper bot: live forward test

**Strategy:** `rsi_dip_in_trend` on 1h · long or flat · 19 coins, equal weight · Binance spot prices · fee 0.1% per side · virtual money

Live since **2026-12-02 20:31 UTC** (23 days) · last update 2026-12-26 01:00 UTC

| | bot | buy & hold same coins |
|---|---:|---:|
| return since start | **+0.14%** | -12.00% |
| open positions | 5 / 19 | 19 / 19 |
| closed trades | 34 | — |
| win rate | 38% | — |

![equity](equity.png)

## Open positions

| coin | since (UTC) | entry | last | unrealised |
|---|---|---:|---:|---:|
| DOGEUSDT | 2026-12-25 17:00 | 0.04977 | 0.05021 | +0.88% |
| DOTUSDT | 2026-12-25 18:00 | 0.557 | 0.56 | +0.54% |
| ATOMUSDT | 2026-12-25 15:00 | 0.953 | 0.965 | +1.26% |
| NEARUSDT | 2026-12-25 14:00 | 2.221 | 2.264 | +1.94% |
| UNIUSDT | 2026-12-25 17:00 | 4.415 | 4.499 | +1.90% |

## Last 15 closed trades

| coin | entry (UTC) | exit (UTC) | hours | P&L |
|---|---|---|---:|---:|
| ATOMUSDT | 2026-12-24 19:00 | 2026-12-25 01:00 | 6 | +3.41% |
| DOGEUSDT | 2026-12-24 19:00 | 2026-12-25 05:00 | 10 | +2.21% |
| UNIUSDT | 2026-12-20 22:00 | 2026-12-24 07:00 | 81 | +2.26% |
| ATOMUSDT | 2026-12-24 04:00 | 2026-12-24 15:00 | 11 | +2.99% |
| ATOMUSDT | 2026-12-24 02:00 | 2026-12-24 03:00 | 1 | -0.62% |
| DOGEUSDT | 2026-12-23 14:00 | 2026-12-23 20:00 | 6 | +1.83% |
| FILUSDT | 2026-12-22 05:00 | 2026-12-22 13:00 | 8 | -1.76% |
| LTCUSDT | 2026-12-21 06:00 | 2026-12-22 02:00 | 20 | -1.30% |
| DOGEUSDT | 2026-12-20 22:00 | 2026-12-22 03:00 | 29 | -0.61% |
| ETHUSDT | 2026-12-20 14:00 | 2026-12-22 05:00 | 39 | -4.38% |
| SUIUSDT | 2026-12-20 10:00 | 2026-12-21 12:00 | 26 | -4.44% |
| ADAUSDT | 2026-12-21 15:00 | 2026-12-21 16:00 | 1 | -0.28% |
| ADAUSDT | 2026-12-20 02:00 | 2026-12-21 14:00 | 36 | -4.07% |
| BTCUSDT | 2026-12-20 22:00 | 2026-12-21 02:00 | 4 | -0.93% |
| NEARUSDT | 2026-12-20 10:00 | 2026-12-20 15:00 | 5 | -1.56% |

## This month's parameters (picked on the previous 6 months only)

| coin | trend SMA | RSI period | buy below | sell above |
|---|---:|---:|---:|---:|
| BTCUSDT | 100 | 14 | 40 | 70 |
| ETHUSDT | 200 | 14 | 40 | 60 |
| SOLUSDT | 200 | 14 | 30 | 70 |
| BNBUSDT | 200 | 14 | 30 | 60 |
| XRPUSDT | 200 | 14 | 30 | 60 |
| ADAUSDT | 200 | 14 | 40 | 70 |
| DOGEUSDT | 200 | 7 | 30 | 60 |
| AVAXUSDT | 200 | 14 | 30 | 70 |
| LINKUSDT | 200 | 14 | 30 | 70 |
| DOTUSDT | 100 | 7 | 30 | 70 |
| LTCUSDT | 200 | 7 | 30 | 60 |
| TRXUSDT | 200 | 14 | 30 | 70 |
| ATOMUSDT | 100 | 7 | 30 | 70 |
| NEARUSDT | 100 | 7 | 30 | 70 |
| UNIUSDT | 200 | 14 | 40 | 70 |
| AAVEUSDT | 100 | 7 | 30 | 60 |
| FILUSDT | 200 | 14 | 30 | 70 |
| INJUSDT | 200 | 7 | 30 | 60 |
| SUIUSDT | 200 | 14 | 40 | 60 |

## Notes from the last run

- TONUSDT: no fresh spot data on Binance (delisted?), skipped

Full history: [trades.csv](trades.csv) · [equity.csv](equity.csv) · state the bot runs on: [state.json](state.json)