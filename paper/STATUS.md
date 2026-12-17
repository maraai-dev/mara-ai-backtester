# 🤖 Mara AI paper bot: live forward test

**Strategy:** `rsi_dip_in_trend` on 1h · long or flat · 19 coins, equal weight · Binance spot prices · fee 0.1% per side · virtual money

Live since **2026-12-02 20:31 UTC** (14 days) · last update 2026-12-17 00:59 UTC

| | bot | buy & hold same coins |
|---|---:|---:|
| return since start | **-0.10%** | -19.65% |
| open positions | 1 / 19 | 19 / 19 |
| closed trades | 13 | — |
| win rate | 31% | — |

![equity](equity.png)

## Open positions

| coin | since (UTC) | entry | last | unrealised |
|---|---|---:|---:|---:|
| LTCUSDT | 2026-12-16 15:00 | 40.39 | 40.3 | -0.22% |

## Last 15 closed trades

| coin | entry (UTC) | exit (UTC) | hours | P&L |
|---|---|---|---:|---:|
| LTCUSDT | 2026-12-15 06:00 | 2026-12-15 13:00 | 7 | +1.56% |
| UNIUSDT | 2026-12-14 17:00 | 2026-12-14 20:00 | 3 | -2.24% |
| LTCUSDT | 2026-12-14 07:00 | 2026-12-14 14:00 | 7 | +1.58% |
| ETHUSDT | 2026-12-14 01:00 | 2026-12-14 10:00 | 9 | -0.37% |
| AAVEUSDT | 2026-12-10 22:00 | 2026-12-11 04:00 | 6 | -1.27% |
| DOTUSDT | 2026-12-10 22:00 | 2026-12-11 07:00 | 9 | -0.76% |
| BTCUSDT | 2026-12-10 08:00 | 2026-12-10 15:00 | 7 | -1.01% |
| AAVEUSDT | 2026-12-09 02:00 | 2026-12-09 12:00 | 10 | +2.85% |
| DOTUSDT | 2026-12-09 03:00 | 2026-12-09 05:00 | 2 | -0.58% |
| DOTUSDT | 2026-12-09 00:00 | 2026-12-09 02:00 | 2 | -1.53% |
| BTCUSDT | 2026-12-08 15:00 | 2026-12-09 12:00 | 21 | +6.79% |
| ATOMUSDT | 2026-12-07 16:00 | 2026-12-08 14:00 | 22 | -2.31% |
| DOGEUSDT | 2026-12-02 22:00 | 2026-12-03 05:00 | 7 | -4.14% |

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