# 🤖 Mara AI paper bot: live forward test

**Strategy:** `rsi_dip_in_trend` on 1h · long or flat · 19 coins, equal weight · Binance spot prices · fee 0.1% per side · virtual money

Live since **2026-12-02 20:31 UTC** (18 days) · last update 2026-12-21 01:30 UTC

| | bot | buy & hold same coins |
|---|---:|---:|
| return since start | **-0.04%** | -14.18% |
| open positions | 6 / 19 | 19 / 19 |
| closed trades | 20 | — |
| win rate | 40% | — |

![equity](equity.png)

## Open positions

| coin | since (UTC) | entry | last | unrealised |
|---|---|---:|---:|---:|
| BTCUSDT | 2026-12-20 22:00 | 45982.8 | 45993.6 | +0.02% |
| ETHUSDT | 2026-12-20 14:00 | 1524.51 | 1523.49 | -0.07% |
| ADAUSDT | 2026-12-20 02:00 | 0.1314 | 0.1308 | -0.46% |
| DOGEUSDT | 2026-12-20 22:00 | 0.04835 | 0.04814 | -0.43% |
| UNIUSDT | 2026-12-20 22:00 | 4.375 | 4.386 | +0.25% |
| SUIUSDT | 2026-12-20 10:00 | 0.5928 | 0.5789 | -2.34% |

## Last 15 closed trades

| coin | entry (UTC) | exit (UTC) | hours | P&L |
|---|---|---|---:|---:|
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
| AAVEUSDT | 2026-12-10 22:00 | 2026-12-11 04:00 | 6 | -1.27% |
| DOTUSDT | 2026-12-10 22:00 | 2026-12-11 07:00 | 9 | -0.76% |
| BTCUSDT | 2026-12-10 08:00 | 2026-12-10 15:00 | 7 | -1.01% |
| AAVEUSDT | 2026-12-09 02:00 | 2026-12-09 12:00 | 10 | +2.85% |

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