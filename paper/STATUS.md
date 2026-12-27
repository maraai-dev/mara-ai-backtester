# 🤖 Mara AI paper bot: live forward test

**Strategy:** `rsi_dip_in_trend` on 1h · long or flat · 19 coins, equal weight · Binance spot prices · fee 0.1% per side · virtual money

Live since **2026-12-02 20:31 UTC** (24 days) · last update 2026-12-27 01:00 UTC

| | bot | buy & hold same coins |
|---|---:|---:|
| return since start | **-0.06%** | -13.78% |
| open positions | 4 / 19 | 19 / 19 |
| closed trades | 39 | — |
| win rate | 38% | — |

![equity](equity.png)

## Open positions

| coin | since (UTC) | entry | last | unrealised |
|---|---|---:|---:|---:|
| BTCUSDT | 2026-12-26 06:00 | 48976.1 | 49239.9 | +0.54% |
| ETHUSDT | 2026-12-26 06:00 | 1559.35 | 1577.3 | +1.15% |
| UNIUSDT | 2026-12-25 17:00 | 4.415 | 4.486 | +1.61% |
| INJUSDT | 2026-12-26 11:00 | 5.107 | 5.117 | +0.20% |

## Last 15 closed trades

| coin | entry (UTC) | exit (UTC) | hours | P&L |
|---|---|---|---:|---:|
| AAVEUSDT | 2026-12-26 03:00 | 2026-12-26 17:00 | 14 | +0.81% |
| NEARUSDT | 2026-12-25 14:00 | 2026-12-26 01:00 | 11 | +2.09% |
| ATOMUSDT | 2026-12-25 15:00 | 2026-12-26 07:00 | 16 | -0.93% |
| DOTUSDT | 2026-12-25 18:00 | 2026-12-26 03:00 | 9 | -1.10% |
| DOGEUSDT | 2026-12-25 17:00 | 2026-12-26 09:00 | 16 | -1.72% |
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