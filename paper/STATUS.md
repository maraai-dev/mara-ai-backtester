# 🤖 Mara AI paper bot: live forward test

**Strategy:** `rsi_dip_in_trend` on 1h · long or flat · 19 coins, equal weight · Binance spot prices · fee 0.1% per side · virtual money

Live since **2026-12-02 20:31 UTC** (19 days) · last update 2026-12-22 01:01 UTC

| | bot | buy & hold same coins |
|---|---:|---:|
| return since start | **-0.84%** | -16.22% |
| open positions | 4 / 19 | 19 / 19 |
| closed trades | 24 | — |
| win rate | 33% | — |

![equity](equity.png)

## Open positions

| coin | since (UTC) | entry | last | unrealised |
|---|---|---:|---:|---:|
| ETHUSDT | 2026-12-20 14:00 | 1524.51 | 1485 | -2.59% |
| DOGEUSDT | 2026-12-20 22:00 | 0.04835 | 0.04751 | -1.74% |
| LTCUSDT | 2026-12-21 06:00 | 42.47 | 41.59 | -2.07% |
| UNIUSDT | 2026-12-20 22:00 | 4.375 | 4.281 | -2.15% |

## Last 15 closed trades

| coin | entry (UTC) | exit (UTC) | hours | P&L |
|---|---|---|---:|---:|
| SUIUSDT | 2026-12-20 10:00 | 2026-12-21 12:00 | 26 | -4.44% |
| ADAUSDT | 2026-12-21 15:00 | 2026-12-21 16:00 | 1 | -0.28% |
| ADAUSDT | 2026-12-20 02:00 | 2026-12-21 14:00 | 36 | -4.07% |
| BTCUSDT | 2026-12-20 22:00 | 2026-12-21 02:00 | 4 | -0.93% |
| NEARUSDT | 2026-12-20 10:00 | 2026-12-20 15:00 | 5 | -1.56% |
| ATOMUSDT | 2026-12-20 02:00 | 2026-12-20 20:00 | 18 | -1.44% |
| LTCUSDT | 2026-12-20 03:00 | 2026-12-20 13:00 | 10 | +2.59% |
| DOTUSDT | 2026-12-20 21:00 | 2026-12-20 22:00 | 1 | -1.40% |
| AAVEUSDT | 2026-12-19 17:00 | 2026-12-19 22:00 | 5 | +1.45% |
| NEARUSDT | 2026-12-19 17:00 | 2026-12-19 22:00 | 5 | +3.28% |
| LTCUSDT | 2026-12-16 15:00 | 2026-12-17 11:00 | 20 | +1.16% |
| LTCUSDT | 2026-12-15 06:00 | 2026-12-15 13:00 | 7 | +1.56% |
| UNIUSDT | 2026-12-14 17:00 | 2026-12-14 20:00 | 3 | -2.24% |
| LTCUSDT | 2026-12-14 07:00 | 2026-12-14 14:00 | 7 | +1.58% |
| ETHUSDT | 2026-12-14 01:00 | 2026-12-14 10:00 | 9 | -0.37% |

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