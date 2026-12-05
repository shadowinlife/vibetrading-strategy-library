"""st-0021 数据获取与冻结快照构建：ClickHouse ashare（SSH 隧道 127.0.0.1:18124）。

宇宙口径（PIT 399101 重构，声明见 README.md）：
  399101 中小板综指为综指，样本 = 中小板全部股票（002xxx/003xxx）。CH 无官方
  逐日成分表（idx_member_daily 仅东财板块；idx_weight 399101 仅 267 只部分样本，
  其 con_code 前缀 266×002 + 1×003 佐证板块身份）。故用 stk_factor_pro 中
  002/003 代码的逐日 bar 存在性重构 PIT 成分：first_bar <= t <= last_bar。
  含退市股（55 只 last_bar < 2026-11），无幸存者偏差。

数据口径：
  价格 = stk_factor_pro 后复权 open_hfq/high_hfq/low_hfq/close_hfq（总收益口径，
  含分红送转）；pre_close = close_hfq.shift(1)（除权日 hfq 比值 = 真实涨跌幅，
  涨跌停带判定正确）。close_raw 保留用于与 stk_limit 精确涨跌停价比较。
  circ_mv 万元、vol 手、amount 千元（tushare 口径）。
  ST/*ST = stk_st_daily 逐日存在 ∪ stk_name_history 区间名含 ST（PIT，start_date 生效）。
  退市整理 = stk_name_history 区间名含"退"。
  停牌 = 当日无 bar（主判据，已验证停牌股无 bar）；stk_suspend 仅作交叉核对。
  上市天数 = SSE 交易日历上 first_bar（全历史 min trade_date）至 t 的交易日数。

输出：
  work/prep/*.tsv          原始 CH 查询结果（可复核）
  work/panel.pkl           全宇宙逐日面板（分析用：decile/EW 基准）
  work/build_report.json   完整性核对计数
  frozen/frames/*.csv      每代码冻结帧（hfq OHLC + 信号列）
  frozen/manifest.json     schema_version=1 哈希封印 + data_provenance
  frozen/benchmark_prices.csv  000300.SH 价格指数（引擎外部基准，价格口径已声明）
  work/pools.json          宇宙快照元数据

运行：VT venv python；env CLICKHOUSE_HOST=127.0.0.1 CLICKHOUSE_PORT=18124
CLICKHOUSE_DATABASE=ashare CLICKHOUSE_USER/PASSWORD（取自服务器 .env，不打印）。
隧道：ssh -f -N -L 18124:172.24.165.51:8123 prod-ecs-156
"""
import hashlib
import io
import json
import os
import time
from pathlib import Path

import numpy as np
import pandas as pd
import requests

RUNS = Path(os.environ.get("ST0021_RUNS", str(Path.home() / ".vibe-trading/runs/lib-st0021")))
WORK = RUNS / "work"
PREP = WORK / "prep"
FROZEN = RUNS / "frozen"
START = "2010-01-01"
END = "2026-12-03"          # 昨日已收盘 bar；今日 2026-12-04 bar 未定型，不取
START_YMD = "20100101"
END_YMD = "20261203"
BOARD = "(ts_code LIKE '002%.SZ' OR ts_code LIKE '003%.SZ')"

CH_URL = f"http://{os.environ['CLICKHOUSE_HOST']}:{os.environ['CLICKHOUSE_PORT']}/"
CH_AUTH = (os.environ["CLICKHOUSE_USER"], os.environ["CLICKHOUSE_PASSWORD"])
CH_DB = os.environ.get("CLICKHOUSE_DATABASE", "ashare")

QUERIES = {
    "panel": f"""SELECT ts_code, trade_date, open_hfq, high_hfq, low_hfq, close_hfq,
       close, adj_factor, circ_mv, vol, amount, pct_chg
FROM stk_factor_pro
WHERE {BOARD} AND trade_date >= '{START}' AND trade_date <= '{END}'
ORDER BY ts_code, trade_date FORMAT TSV""",
    "limits": f"""SELECT ts_code, trade_date, up_limit, down_limit
FROM stk_limit
WHERE {BOARD} AND trade_date >= '{START}' AND trade_date <= '{END}'
ORDER BY ts_code, trade_date FORMAT TSV""",
    "st": f"""SELECT ts_code, trade_date, name FROM stk_st_daily
WHERE {BOARD} AND trade_date >= '{START}' AND trade_date <= '{END}' FORMAT TSV""",
    "names": f"""SELECT ts_code, name, start_date, end_date FROM stk_name_history
WHERE {BOARD} FORMAT TSV""",
    "suspend": f"""SELECT ts_code, trade_date, suspend_type FROM stk_suspend
WHERE {BOARD} AND trade_date >= '{START}' AND trade_date <= '{END}' FORMAT TSV""",
    "listing": f"""SELECT ts_code, min(trade_date) AS first_bar, max(trade_date) AS last_bar,
       count() AS bars
FROM stk_factor_pro WHERE {BOARD} GROUP BY ts_code FORMAT TSV""",
    "calendar": """SELECT cal_date, is_open, pretrade_date FROM trade_calendar
WHERE exchange = 'SSE' AND cal_date >= '20040101' AND cal_date <= '20261203'
ORDER BY cal_date FORMAT TSV""",
    "bench": f"""SELECT ts_code, trade_date, close FROM idx_factor_pro
WHERE ts_code IN ('000300.SH', '399101.SZ', 'H00300.CSI')
  AND trade_date >= '{START}' AND trade_date <= '{END}'
ORDER BY ts_code, trade_date FORMAT TSV""",
}


def fetch_all():
    PREP.mkdir(parents=True, exist_ok=True)
    report = {}
    for name, sql in QUERIES.items():
        dest = PREP / f"{name}.tsv"
        if dest.exists() and dest.stat().st_size > 0:
            print(f"SKIP {name} (cached {dest.stat().st_size} bytes)", flush=True)
            continue
        t0 = time.time()
        with requests.post(CH_URL, params={"database": CH_DB}, auth=CH_AUTH,
                           data=sql.encode("utf-8"), stream=True,
                           timeout=(30, 1800)) as r:
            r.raise_for_status()
            with open(dest, "wb") as f:
                for chunk in r.iter_content(1 << 20):
                    f.write(chunk)
        head = dest.open("rb").read(200)
        if head.startswith(b"Code:") or b"DB::Exception" in head:
            raise RuntimeError(f"CH error in {name}: {head[:200]!r}")
        report[name] = {"bytes": dest.stat().st_size,
                        "seconds": round(time.time() - t0, 1)}
        print(f"FETCH {name}: {report[name]['bytes']} bytes in "
              f"{report[name]['seconds']}s", flush=True)
    (WORK / "fetch_report.json").write_text(json.dumps(report, indent=2))


COLUMNS = {
    "panel": ["ts_code", "trade_date", "open_hfq", "high_hfq", "low_hfq",
              "close_hfq", "close", "adj_factor", "circ_mv", "vol", "amount", "pct_chg"],
    "limits": ["ts_code", "trade_date", "up_limit", "down_limit"],
    "st": ["ts_code", "trade_date", "name"],
    "names": ["ts_code", "name", "start_date", "end_date"],
    "suspend": ["ts_code", "trade_date", "suspend_type"],
    "listing": ["ts_code", "first_bar", "last_bar", "bars"],
    "calendar": ["cal_date", "is_open", "pretrade_date"],
    "bench": ["ts_code", "trade_date", "close"],
}


def read_tsv(name, **kw):
    # CH FORMAT TSV 无表头（TSVWithNames 才有），显式列名
    return pd.read_csv(PREP / f"{name}.tsv", sep="\t", header=None,
                       names=COLUMNS[name], **kw)


def build():
    report = {}
    panel = read_tsv("panel", parse_dates=["trade_date"])
    report["panel_rows"] = int(len(panel))
    report["panel_codes"] = int(panel["ts_code"].nunique())

    # hfq 完整性：close_hfq ≈ close × adj_factor
    ok = panel["close"].notna() & (panel["close"] > 0) & panel["adj_factor"].notna()
    rel = (panel.loc[ok, "close_hfq"] /
           (panel.loc[ok, "close"] * panel.loc[ok, "adj_factor"]) - 1.0).abs()
    report["hfq_adj_max_rel_err"] = float(rel.max())
    report["hfq_adj_violations_gt_1e-3"] = int((rel > 1e-3).sum())

    # hfq OHLC 完整性
    o, h, l, c = (panel[k] for k in ("open_hfq", "high_hfq", "low_hfq", "close_hfq"))
    bad = ((h < o) | (h < c) | (l > o) | (l > c) | (h < l) |
           (o <= 0) | (h <= 0) | (l <= 0) | (c <= 0) |
           o.isna() | h.isna() | l.isna() | c.isna())
    report["ohlc_hfq_violations"] = int(bad.sum())
    if bad.any():
        panel.loc[bad, ["ts_code", "trade_date"]].to_csv(
            WORK / "ohlc_violations.csv", index=False)
        raise RuntimeError(f"hfq OHLC violations: {int(bad.sum())} (see ohlc_violations.csv)")

    # 涨跌停价：stk_limit 精确价优先（CH 仅覆盖 454/1015 只）；缺失用
    # pre_ref = close_raw.shift × adj_factor.shift / adj_factor（除权参考价的
    # 精确重构）× (1±band) 半_tick 取整推导；band: ST 5% / 非 ST 10%（002/003 主板）。
    # 推导对 1.76M 精确行验证：涨停锁定误判 73/1.76M（漏 9 / 误 64），见 build_report。
    limits = read_tsv("limits", parse_dates=["trade_date"])
    panel = panel.merge(limits, on=["ts_code", "trade_date"], how="left")
    panel = panel.sort_values(["ts_code", "trade_date"]).reset_index(drop=True)
    grp = panel.groupby("ts_code", sort=False)
    panel["pre_ref"] = grp["close"].shift(1) * grp["adj_factor"].shift(1) / panel["adj_factor"]
    report["limit_rows_missing"] = int(panel["up_limit"].isna().sum())

    # ST：stk_st_daily 逐日 ∪ name_history 区间（PIT start_date 生效）
    st = read_tsv("st", parse_dates=["trade_date"])
    st_keys = set(zip(st["ts_code"], st["trade_date"]))
    panel["is_st_daily"] = [(c, d) in st_keys
                            for c, d in zip(panel["ts_code"], panel["trade_date"])]
    report["st_daily_rows"] = int(len(st))

    names = read_tsv("names", dtype=str).fillna("")
    names["start"] = pd.to_datetime(names["start_date"], format="%Y%m%d", errors="coerce")
    names["end"] = pd.to_datetime(names["end_date"], format="%Y%m%d", errors="coerce")
    report["name_history_rows"] = int(len(names))
    report["name_history_codes"] = int(names["ts_code"].nunique())

    panel["is_st_name"] = False
    panel["is_delist"] = False
    for code, grp in panel.groupby("ts_code", sort=False):
        nh = names[names["ts_code"] == code]
        if nh.empty:
            continue
        dates = grp["trade_date"]
        idx = grp.index
        st_mask = np.zeros(len(grp), dtype=bool)
        dl_mask = np.zeros(len(grp), dtype=bool)
        for row in nh.itertuples():
            if pd.isna(row.start):
                continue
            end = row.end if pd.notna(row.end) else pd.Timestamp("2100-01-01")
            within = (dates >= row.start) & (dates <= end)
            if "ST" in row.name:
                st_mask |= within.to_numpy()
            if "退" in row.name:
                dl_mask |= within.to_numpy()
        panel.loc[idx, "is_st_name"] = st_mask
        panel.loc[idx, "is_delist"] = dl_mask
    panel["is_st"] = panel["is_st_daily"] | panel["is_st_name"]
    report["st_union_rows"] = int(panel["is_st"].sum())
    report["st_daily_only_rows"] = int((panel["is_st_daily"] & ~panel["is_st_name"]).sum())
    report["st_name_only_rows"] = int((panel["is_st_name"] & ~panel["is_st_daily"]).sum())
    report["delist_rows"] = int(panel["is_delist"].sum())
    report["delist_codes"] = int(panel.loc[panel["is_delist"], "ts_code"].nunique())

    band = np.where(panel["is_st"], 0.05, 0.10)
    up_est = np.floor(panel["pre_ref"] * (1 + band) * 100 + 0.5) / 100
    dn_est = np.floor(panel["pre_ref"] * (1 - band) * 100 + 0.5) / 100
    exact = panel["up_limit"].notna() & (panel["up_limit"] < 999999)
    val = panel[exact & panel["pre_ref"].notna()]
    if len(val):
        vband = np.where(val["is_st"], 0.05, 0.10)
        vup = np.floor(val["pre_ref"] * (1 + vband) * 100 + 0.5) / 100
        vdn = np.floor(val["pre_ref"] * (1 - vband) * 100 + 0.5) / 100
        le = val["close"] >= val["up_limit"] - 0.005
        ld_ = val["close"] >= vup - 0.005
        de = val["close"] <= val["down_limit"] + 0.005
        dd = val["close"] <= vdn + 0.005
        report["limit_derive_validation"] = {
            "rows": int(len(val)),
            "up_lock_mismatch": int((le != ld_).sum()),
            "up_lock_missed": int((le & ~ld_).sum()),
            "up_lock_false": int((~le & ld_).sum()),
            "down_lock_mismatch": int((de != dd).sum()),
            "exact_up_locks": int(le.sum()),
        }
    panel["up_limit_eff"] = panel["up_limit"].where(panel["up_limit"].notna(), up_est)
    panel["down_limit_eff"] = panel["down_limit"].where(panel["down_limit"].notna(), dn_est)
    report["limit_exact_rows"] = int(panel["up_limit"].notna().sum())
    report["limit_derived_rows"] = int((panel["up_limit"].isna() & up_est.notna()).sum())
    report["limit_unavailable_rows"] = int(panel["up_limit_eff"].isna().sum())
    tol = 0.005  # 半 tick：锁定收盘与限价差 < 0.005 视为锁定
    panel["limit_up_close"] = (panel["up_limit_eff"].notna() &
                               (panel["close"] >= panel["up_limit_eff"] - tol))
    panel["limit_down_close"] = (panel["down_limit_eff"].notna() &
                                 (panel["close"] <= panel["down_limit_eff"] + tol))

    # 停牌交叉核对（主判据 = 无 bar）
    susp = read_tsv("suspend", parse_dates=["trade_date"])
    susp_keys = set(zip(susp["ts_code"], susp["trade_date"]))
    panel["is_suspend_tbl"] = [(c, d) in susp_keys
                               for c, d in zip(panel["ts_code"], panel["trade_date"])]
    report["suspend_tbl_rows"] = int(len(susp))
    report["suspend_tbl_rows_with_bar"] = int(panel["is_suspend_tbl"].sum())

    # 上市天数（全历史 first_bar + SSE 日历）
    listing = read_tsv("listing", parse_dates=["first_bar", "last_bar"])
    cal = read_tsv("calendar", dtype={"cal_date": str})
    cal_open = pd.to_datetime(cal.loc[cal["is_open"] == 1, "cal_date"], format="%Y%m%d")
    cal_arr = cal_open.sort_values().to_numpy()
    first_map = dict(zip(listing["ts_code"], listing["first_bar"]))
    cal_pos = {c: int(np.searchsorted(cal_arr, np.datetime64(d)))
               for c, d in first_map.items()}
    date_pos = {d: i for i, d in enumerate(cal_arr)}
    panel["listed_days"] = [
        date_pos.get(np.datetime64(d), -1) - cal_pos.get(c, 0) + 1
        for c, d in zip(panel["ts_code"], panel["trade_date"])]
    report["listed_days_min"] = int(panel["listed_days"].min())
    report["rows_listed_lt_50"] = int((panel["listed_days"] < 50).sum())

    # 退市股统计（last_bar 早于窗口末 = 已退市/长停；用 name_history 退字区分）
    listing["delisted_in_window"] = listing["last_bar"] < pd.Timestamp(END) - pd.Timedelta(days=30)
    report["codes_last_bar_before_end"] = int(listing["delisted_in_window"].sum())

    panel = panel.sort_values(["ts_code", "trade_date"]).reset_index(drop=True)
    panel.to_pickle(WORK / "panel.pkl")

    # 冻结帧：hfq OHLC 为引擎价格；pre_close = hfq shift；信号列随帧携带
    FROZEN.mkdir(parents=True, exist_ok=True)
    (FROZEN / "frames").mkdir(exist_ok=True)
    frames_meta = {}
    provenance = {}
    for code, grp in panel.groupby("ts_code", sort=True):
        df = grp.set_index("trade_date")
        out = pd.DataFrame({
            "open": df["open_hfq"], "high": df["high_hfq"],
            "low": df["low_hfq"], "close": df["close_hfq"],
            "pre_close": df["close_hfq"].shift(1),
            "volume": df["vol"], "amount": df["amount"],
            "circ_mv": df["circ_mv"], "close_raw": df["close"],
            "up_limit": df["up_limit_eff"], "down_limit": df["down_limit_eff"],
            "pct_chg": df["pct_chg"],
            "is_st": df["is_st"].astype(int),
            "is_delist": df["is_delist"].astype(int),
            "is_suspend_tbl": df["is_suspend_tbl"].astype(int),
            "listed_days": df["listed_days"],
            "limit_up_close": df["limit_up_close"].astype(int),
            "limit_down_close": df["limit_down_close"].astype(int),
        })
        out.index.name = "trade_date"
        rel_path = f"frames/{code}.csv"
        out.to_csv(FROZEN / rel_path, float_format="%.6g")
        raw = (FROZEN / rel_path).read_bytes()
        frames_meta[code] = {
            "path": rel_path,
            "sha256": hashlib.sha256(raw).hexdigest(),
            "attrs": {"quote_currency": "CNY", "adjustment": "hfq"},
        }
        provenance[code] = {
            "source": "clickhouse", "adjustment": "hfq", "fallback_attempts": [],
            "attrs": {"quote_currency": "CNY", "adjustment": "hfq"},
        }
    report["frozen_frames"] = len(frames_meta)

    # 基准：000300.SH 价格指数（完整覆盖）；H00300.CSI 全收益 2025-26 有缺口，仅分析参考
    bench = read_tsv("bench", parse_dates=["trade_date"])
    hs300 = bench[bench["ts_code"] == "000300.SH"].set_index("trade_date")[["close"]]
    hs300.index.name = "timestamp"
    hs300.to_csv(FROZEN / "benchmark_prices.csv")
    bench_raw = (FROZEN / "benchmark_prices.csv").read_bytes()
    report["benchmark_rows"] = int(len(hs300))
    for code in ("399101.SZ", "H00300.CSI"):
        sub = bench[bench["ts_code"] == code]
        report[f"bench_{code}_rows"] = int(len(sub))
        sub.to_csv(WORK / f"bench_{code}.csv", index=False)

    manifest = {
        "schema_version": 1,
        "interval": "1D",
        "sources": ["clickhouse"],
        "created": "2026-12-04",
        "window": {"start": START, "end": END},
        "caliber": "hfq total-return prices; pre_close=hfq shift; circ_mv 万元; vol 手; amount 千元",
        "universe": "PIT 399101 reconstruction: 002xxx/003xxx board codes with a bar on t",
        "frames": frames_meta,
        "data_provenance": provenance,
        "benchmark_input": {
            "path": "benchmark_prices.csv",
            "ticker": "000300.SH",
            "sha256": hashlib.sha256(bench_raw).hexdigest(),
            "timezone": None,
        },
    }
    (FROZEN / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=1))

    pools = {
        "universe": "399101.XSHE PIT reconstruction (SME board 002/003, bar presence)",
        "window": [START, END],
        "codes": sorted(frames_meta),
        "n_codes": len(frames_meta),
        "listing": [
            {"ts_code": r.ts_code, "first_bar": str(r.first_bar.date()),
             "last_bar": str(r.last_bar.date()), "bars": int(r.bars)}
            for r in listing.itertuples()],
        "idx_weight_399101_note": "CH idx_weight 399101.SZ 仅 267 只部分样本（2016-05→2026-10，月度 4-9 只），不可作全成分；con_code 前缀 266×002+1×003 佐证综指=中小板全部股票",
        "delisted_codes_last_bar_before_end": report["codes_last_bar_before_end"],
    }
    (WORK / "pools.json").write_text(json.dumps(pools, ensure_ascii=False, indent=1))
    (WORK / "build_report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2))
    print(json.dumps(report, ensure_ascii=False, indent=2), flush=True)
    print("BUILD_OK", flush=True)


if __name__ == "__main__":
    fetch_all()
    build()
