# 🤖 Mara AI paper bot: live forward test

**Strategy:** `rsi_dip_in_trend` on 1h · long or flat · 19 coins, equal weight · Binance spot prices · fee 0.1% per side · virtual money

Live since **2026-12-02 20:31 UTC** (30 days) · last update 2027-01-02 05:56 UTC

| | bot | buy & hold same coins |
|---|---:|---:|
| return since start | **+0.04%** | -17.79% |
| open positions | 1 / 19 | 19 / 19 |
| closed trades | 57 | — |
| win rate | 39% | — |

![equity](equity.png)

## Open positions

| coin | since (UTC) | entry | last | unrealised |
|---|---|---:|---:|---:|
| NEARUSDT | 2027-01-02 02:00 | 2.536 | 2.519 | -0.67% |

## Last 15 closed trades

| coin | entry (UTC) | exit (UTC) | hours | P&L |
|---|---|---|---:|---:|
| UNIUSDT | 2026-12-31 17:00 | 2027-01-02 00:00 | 31 | -4.31% |
| NEARUSDT | 2026-12-31 16:00 | 2027-01-01 06:00 | 14 | +3.62% |
| ETHUSDT | 2026-12-31 16:00 | 2027-01-01 10:00 | 18 | +1.82% |
| BTCUSDT | 2026-12-31 16:00 | 2027-01-01 14:00 | 22 | -0.63% |
| INJUSDT | 2026-12-31 15:00 | 2026-12-31 16:00 | 1 | -1.47% |
| DOTUSDT | 2026-12-31 14:00 | 2026-12-31 15:00 | 1 | -2.06% |
| ADAUSDT | 2026-12-31 15:00 | 2026-12-31 17:00 | 2 | -2.10% |
| UNIUSDT | 2026-12-29 20:00 | 2026-12-30 14:00 | 18 | +5.95% |
| UNIUSDT | 2026-12-28 06:00 | 2026-12-28 07:00 | 1 | -1.14% |
| TRXUSDT | 2026-12-28 07:00 | 2026-12-28 12:00 | 5 | -0.72% |
| BNBUSDT | 2026-12-28 02:00 | 2026-12-28 07:00 | 5 | -1.61% |
| ETHUSDT | 2026-12-28 13:00 | 2026-12-28 14:00 | 1 | -0.44% |
| ETHUSDT | 2026-12-28 01:00 | 2026-12-28 07:00 | 6 | -2.38% |
| BTCUSDT | 2026-12-26 06:00 | 2026-12-28 01:00 | 43 | -0.53% |
| INJUSDT | 2026-12-27 13:00 | 2026-12-27 17:00 | 4 | +1.86% |

## This month's parameters (picked on the previous 6 months only)

| coin | trend SMA | RSI period | buy below | sell above |
|---|---:|---:|---:|---:|
| BTCUSDT | 100 | 14 | 40 | 70 |
| ETHUSDT | 200 | 7 | 30 | 70 |
| SOLUSDT | 200 | 14 | 30 | 70 |
| BNBUSDT | 200 | 14 | 30 | 60 |
| XRPUSDT | 200 | 14 | 30 | 60 |
| ADAUSDT | 100 | 7 | 30 | 70 |
| DOGEUSDT | 100 | 7 | 30 | 70 |
| AVAXUSDT | 200 | 7 | 30 | 60 |
| LINKUSDT | 200 | 14 | 30 | 70 |
| DOTUSDT | 100 | 7 | 30 | 70 |
| LTCUSDT | 200 | 7 | 30 | 60 |
| TRXUSDT | 200 | 14 | 30 | 70 |
| ATOMUSDT | 100 | 7 | 30 | 60 |
| NEARUSDT | 100 | 7 | 30 | 70 |
| UNIUSDT | 200 | 14 | 40 | 70 |
| AAVEUSDT | 200 | 14 | 30 | 70 |
| FILUSDT | 200 | 14 | 30 | 70 |
| INJUSDT | 100 | 7 | 30 | 60 |
| SUIUSDT | 200 | 14 | 40 | 60 |

## Notes from the last run

- TONUSDT: no fresh spot data on Binance (delisted?), skipped

Full history: [trades.csv](trades.csv) · [equity.csv](equity.csv) · state the bot runs on: [state.json](state.json)