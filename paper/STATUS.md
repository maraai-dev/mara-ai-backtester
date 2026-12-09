# 🤖 Mara AI paper bot: live forward test

**Strategy:** `rsi_dip_in_trend` on 1h · long or flat · 19 coins, equal weight · Binance spot prices · fee 0.1% per side · virtual money

Live since **2026-12-02 20:31 UTC** (6 days) · last update 2026-12-09 01:25 UTC

| | bot | buy & hold same coins |
|---|---:|---:|
| return since start | **-0.24%** | -15.99% |
| open positions | 2 / 19 | 19 / 19 |
| closed trades | 2 | — |
| win rate | 0% | — |

![equity](equity.png)

## Open positions

| coin | since (UTC) | entry | last | unrealised |
|---|---|---:|---:|---:|
| BTCUSDT | 2026-12-08 15:00 | 46371.9 | 47370.9 | +2.15% |
| DOTUSDT | 2026-12-09 00:00 | 0.524 | 0.524 | +0.00% |

## Last 15 closed trades

| coin | entry (UTC) | exit (UTC) | hours | P&L |
|---|---|---|---:|---:|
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