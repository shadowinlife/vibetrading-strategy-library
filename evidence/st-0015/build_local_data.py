import json
from pathlib import Path
import pandas as pd

DATA = Path("/var/folders/1y/6fl87z5s1cdg4y564gbxsp2h0000gp/T/opencode/st0015-work/data")
EV = Path("/Users/mgong/LegoNanoBot/vibetrading-strategy-library/evidence/st-0015")
OUT = Path("/var/folders/1y/6fl87z5s1cdg4y564gbxsp2h0000gp/T/opencode/st0015-work/vtdata")
OUT.mkdir(parents=True, exist_ok=True)

sig = pd.read_csv(EV / "signals.csv")
codes = sorted(sig["ts_code"].unique())
fac = pd.concat([pd.read_csv(DATA / f"factor-{t}.csv.gz", compression="gzip", na_values=["\\N"])
                 for t in ("2015-2019", "2020-2024", "2025-2026")], ignore_index=True)
fac = fac[fac["ts_code"].isin(codes)].copy()
fac["date"] = pd.to_datetime(fac["trade_date"]).dt.strftime("%Y-%m-%d")
fac = fac.rename(columns={"vol": "volume"})
entries = []
for code, sub in fac.groupby("ts_code"):
    sub = sub.sort_values("date")
    p = OUT / f"{code.replace('.', '_')}.csv"
    sub[["date", "open", "high", "low", "close", "volume"]].to_csv(p, index=False)
    entries.append({"symbol": code, "type": "csv", "path": str(p),
                    "columns": {"date": "date", "open": "open", "high": "high", "low": "low",
                                "close": "close", "volume": "volume"},
                    "date_format": "%Y-%m-%d"})
cfg = Path.home() / ".vibe-trading" / "data-bridge" / "config.yaml"
backup = cfg.with_suffix(".yaml.st0015bak")
if cfg.exists() and not backup.exists():
    backup.write_text(cfg.read_text(encoding="utf-8"), encoding="utf-8")
import yaml
cfg.write_text(yaml.safe_dump({"sources": entries}, allow_unicode=True, sort_keys=False), encoding="utf-8")
print(f"wrote {len(entries)} local CSVs + config.yaml (backup {backup.name})")
