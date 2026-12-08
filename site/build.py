"""Build the data files for the GitHub Pages dashboard (docs/).

Collects the paper bot journal and the latest research results into docs/data/*.json.
Run after the paper bot (the daily workflow does) or after a new research run.

Usage: python site/build.py
"""
from __future__ import annotations

import csv
import json
import shutil
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAPER = ROOT / "paper"
OUT = ROOT / "docs" / "data"


def read_csv(path: Path) -> list[dict]:
    if not path.exists():
        return []
    with path.open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def paper() -> dict:
    state = json.loads((PAPER / "state.json").read_text(encoding="utf-8")) if (PAPER / "state.json").exists() else {}
    coins = state.get("coins", {})
    equity = [{"t": r["time_utc"], "bot": float(r["portfolio"]), "hold": float(r["buy_hold"]),
               "open": int(r["open_positions"])} for r in read_csv(PAPER / "equity.csv")]
    trades = [{"symbol": t["symbol"], "entry": t["entry_time"], "exit": t["exit_time"],
               "entry_price": float(t["entry_price"]), "exit_price": float(t["exit_price"]),
               "pnl": float(t["pnl_pct"]) / 100, "hours": int(t["bars"])}
              for t in read_csv(PAPER / "trades.csv")]
    open_pos = [{"symbol": c["symbol"],
                 "since": datetime.fromtimestamp(c["entry_time"] / 1000, timezone.utc).strftime("%Y-%m-%d %H:%M"),
                 "entry_price": c["entry_price"], "last": c["last_close"],
                 "pnl": c["last_close"] / c["entry_price"] - 1}
                for c in coins.values() if c.get("pos") == 1]
    params = [{"symbol": c["symbol"], "stale": bool(c.get("stale")), **(c.get("params") or {})}
              for c in coins.values()]
    return {"started": state.get("started"), "strategy": state.get("strategy"),
            "equity": equity, "trades": trades, "open": open_pos, "params": params}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "paper.json").write_text(json.dumps(paper(), separators=(",", ":")), encoding="utf-8")
    for src in (ROOT / "results/walkforward/walkforward.json", ROOT / "results/monkey/monkey.json",
                ROOT / "results/seasonality/seasonality.json"):
        if src.exists():
            shutil.copyfile(src, OUT / src.name)
    (OUT / "meta.json").write_text(json.dumps(
        {"built": f"{datetime.now(timezone.utc):%Y-%m-%d %H:%M}"}), encoding="utf-8")
    print("site data ->", OUT)


if __name__ == "__main__":
    main()
