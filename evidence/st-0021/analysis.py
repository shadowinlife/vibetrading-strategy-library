"""st-0021 分析：机制声明检验 + regime 子周期 + 成本敏感性 + 完整性核对。

预声明机制声明（验证目标，非作者宣称的"年化100%"）：
  小市值轮动赚取规模溢价（size premium），但伴随严重的 regime 依赖回撤。
预声明判定规则（先于结果写定）：
  size_premium_holds := 月度十分位 D1(最小)-D10(最大) 价差均值>0 且 NW lag3 t>2
                        且 base 成本后策略 CAGR > 同口径 EW 合格宇宙 CAGR
  regime_fragility_confirmed := 2017、2024-02 危机、2024-04 国九条三个窗口内
                        策略 MDD<=-15% 或 策略收益 < EW合格宇宙收益-10pp（每个窗口都须满足）
  validated := size_premium_holds AND regime_fragility_confirmed（真实成本、hfq 总收益口径）
  research_only := 溢价弱/混合 或 fragility 未确认 或 宇宙偏差过大不足以结论
  rejected := D1-D10 均值<0 且 NW t<-2 且 策略 CAGR < EW CAGR
  结论只适用于 PIT 重构宇宙（002/003 逐日 bar 存在性），非官方成分文件逐字复现。

基准口径：
  EW_all / EW_eligible：hfq 总收益、逐日等权再平衡、无摩擦、停牌持仓按最后收盘估值；
    与策略同口径（总收益），但策略有成本且次日开盘成交（1 bar 延迟），EW 收盘对收盘。
  000300.SH：价格指数 B&H（价格口径，不含分红；与策略 hfq 总收益口径差异已声明，
    相对表现对策略偏乐观约 HS300 股息率 ~2%/年）。
  H00300.CSI：沪深300全收益（2010-2024 完整，2025-26 有缺口，仅作子周期交叉核对）。
  399101.SZ：中小板综指本身（价格口径，参考）。

运行：VT venv python（pandas/numpy/scipy）；输入 work/panel.pkl + run artifacts。
"""
import json
import os
from pathlib import Path

import numpy as np
import pandas as pd

RUNS = Path(os.environ.get("ST0021_RUNS", str(Path.home() / ".vibe-trading/runs/lib-st0021")))
WORK = RUNS / "work"
EVIDENCE = Path(__file__).resolve().parent
INITIAL = 1_000_000.0
ANN = 252.0

WINDOWS = {
    "2013_2015_bull": ("2013-01-01", "2015-06-12"),
    "2015_crash": ("2015-06-12", "2015-09-30"),
    "2017_pretty50": ("2017-01-01", "2017-12-31"),
    "2018_bear": ("2018-01-01", "2018-12-31"),
    "2019_2021": ("2019-01-01", "2021-12-31"),
    "2022_2023": ("2022-01-01", "2023-12-31"),
    "2024_02_microcap_crisis": ("2024-01-01", "2024-02-29"),
    "2024_02_crash_to_bottom": ("2024-01-01", "2024-02-08"),
    "2024_04_guojiutiao": ("2024-04-12", "2024-09-23"),
    "2024_09_rally": ("2024-09-24", "2024-12-31"),
    "2025_2026": ("2025-01-01", "2026-12-03"),
}
REGIME_WINDOWS = ["2017_pretty50", "2024_02_microcap_crisis", "2024_04_guojiutiao"]


def nw_mean_t(x, lag):
    x = np.asarray(x, dtype=float)
    x = x[np.isfinite(x)]
    n = len(x)
    if n < 3:
        return {"n": n, "mean": None, "t_nw": None}
    e = x - x.mean()
    s = float(e @ e) / n
    for l in range(1, min(lag, n - 1) + 1):
        w = 1.0 - l / (lag + 1.0)
        s += 2.0 * w * float(e[l:] @ e[:-l]) / n
    se = float(np.sqrt(max(s, 1e-18) / n))
    return {"n": n, "mean": round(float(x.mean()), 6),
            "t_nw": round(float(x.mean() / se), 4), "se_nw": round(se, 6)}


def perf_stats(equity):
    equity = equity.dropna()
    ret = equity.pct_change().dropna()
    n = len(equity)
    days = (equity.index[-1] - equity.index[0]).days
    total = float(equity.iloc[-1] / equity.iloc[0] - 1)
    cagr = float((equity.iloc[-1] / equity.iloc[0]) ** (365.25 / max(days, 1)) - 1)
    peak = equity.cummax()
    dd = (equity - peak) / peak
    vol = float(ret.std() * np.sqrt(ANN))
    sharpe = float(ret.mean() / ret.std() * np.sqrt(ANN)) if ret.std() > 0 else None
    downside = ret[ret < 0].std()
    sortino = float(ret.mean() / downside * np.sqrt(ANN)) if downside and downside > 0 else None
    return {"total_return": round(total, 6), "cagr_calendar": round(cagr, 6),
            "max_drawdown": round(float(dd.min()), 6),
            "vol_annual": round(vol, 6), "sharpe": round(sharpe, 4) if sharpe else None,
            "sortino": round(sortino, 4) if sortino else None,
            "calmar": round(cagr / abs(float(dd.min())), 4) if dd.min() < 0 else None,
            "n_bars": n, "start": str(equity.index[0].date()),
            "end": str(equity.index[-1].date())}


def window_stats(equity, start, end):
    eq = equity.loc[start:end]
    if len(eq) < 2:
        return None
    st = perf_stats(eq)
    return {"return": st["total_return"], "max_drawdown": st["max_drawdown"],
            "cagr_calendar": st["cagr_calendar"], "n_bars": st["n_bars"]}


def main():
    panel = pd.read_pickle(WORK / "panel.pkl")
    close = panel.pivot(index="trade_date", columns="ts_code", values="close_hfq").sort_index()
    cm = panel.pivot(index="trade_date", columns="ts_code", values="circ_mv").sort_index()
    amount = panel.pivot(index="trade_date", columns="ts_code", values="amount").sort_index()
    has_bar = close.notna()
    elig = (has_bar
            & ~panel.pivot(index="trade_date", columns="ts_code", values="is_st").sort_index().fillna(False).astype(bool)
            & ~panel.pivot(index="trade_date", columns="ts_code", values="is_delist").sort_index().fillna(False).astype(bool)
            & (panel.pivot(index="trade_date", columns="ts_code", values="listed_days").sort_index().fillna(0) >= 50))
    dates = close.index

    close_ff = close.ffill()
    ret = close_ff.pct_change()
    ew_all_ret = ret.where(has_bar).mean(axis=1)
    ew_elig_ret = ret.where(elig).mean(axis=1)
    ew_all_eq = INITIAL * (1 + ew_all_ret.fillna(0)).cumprod()
    ew_elig_eq = INITIAL * (1 + ew_elig_ret.fillna(0)).cumprod()

    bench = {}
    hs = pd.read_csv(RUNS / "frozen/benchmark_prices.csv", index_col=0, parse_dates=True)["close"]
    bench["hs300_price"] = INITIAL * hs / hs.iloc[0]
    for code, label in (("399101.SZ", "sme_composite_price"), ("H00300.CSI", "hs300_tr")):
        b = pd.read_csv(WORK / f"bench_{code}.csv", parse_dates=["trade_date"]).set_index("trade_date")["close"]
        bench[label] = INITIAL * b / b.iloc[0]

    runs = {}
    for name in ("base", "zerocost", "stress"):
        eq = pd.read_csv(EVIDENCE / f"equity-{name}.csv", index_col=0, parse_dates=True)
        met = pd.read_csv(EVIDENCE / f"metrics-{name}.csv").iloc[0].to_dict()
        runs[name] = {"equity": eq["equity"], "metrics": met,
                      "stats": perf_stats(eq["equity"])}

    report = {"claim": "小市值轮动赚取规模溢价，但 regime 依赖回撤严重（非作者宣称年化100%）",
              "verdict_rules_predeclared": {
                  "size_premium_holds": "D1-D10 月价差均值>0 且 NW lag3 t>2 且 base CAGR > EW_eligible CAGR",
                  "regime_fragility_confirmed": "2017/2024-02/2024-04 每窗口 MDD<=-15% 或 收益<EW-10pp",
                  "validated": "两者同时成立", "research_only": "溢价弱/混合或fragility未确认",
                  "rejected": "价差显著为负且策略跑输EW"},
              "caliber": {
                  "strategy": "hfq 总收益，次日开盘成交，真实成本（base）",
                  "ew_benchmarks": "hfq 总收益，逐日等权再平衡，无摩擦，收盘对收盘",
                  "hs300_price": "价格指数，不含分红（对策略相对表现偏乐观 ~2%/年）",
                  "hs300_tr": "H00300.CSI 全收益，2025-26 有缺口（仅交叉核对）"},
              "window": {"start": str(dates[0].date()), "end": str(dates[-1].date()),
                         "n_trading_days": len(dates)},
              "universe": {"n_codes": int(close.shape[1]),
                           "n_eligible_mean": round(float(elig.sum(axis=1).mean()), 1)},
              "runs": {}}

    for name, r in runs.items():
        met = {k: v for k, v in r["metrics"].items()
               if k not in ("rebalance_mask", "dropped_target_adjustments", "by_symbol", "by_exit_reason")}
        report["runs"][name] = {"engine_metrics": met, "recomputed": r["stats"]}

    base_eq = runs["base"]["equity"]
    report["benchmarks"] = {}
    for label, eq in [("ew_all", ew_all_eq), ("ew_eligible", ew_elig_eq), *bench.items()]:
        eq = eq.reindex(dates).ffill()
        report["benchmarks"][label] = perf_stats(eq)

    report["subperiods"] = {}
    for label, (s, e) in WINDOWS.items():
        row = {"strategy_base": window_stats(base_eq, s, e),
               "ew_eligible": window_stats(ew_elig_eq, s, e),
               "hs300_price": window_stats(bench["hs300_price"], s, e)}
        if row["strategy_base"] and row["ew_eligible"]:
            row["excess_vs_ew_pp"] = round(
                (row["strategy_base"]["return"] - row["ew_eligible"]["return"]) * 100, 2)
        report["subperiods"][label] = row

    years = {}
    for y in range(2010, 2027):
        s, e = f"{y}-01-01", f"{y}-12-31"
        years[str(y)] = {"strategy_base": window_stats(base_eq, s, e),
                         "ew_eligible": window_stats(ew_elig_eq, s, e),
                         "hs300_price": window_stats(bench["hs300_price"], s, e)}
    report["calendar_years"] = years

    # 月度十分位规模价差（非重叠：月末形成，次月持有）
    me_dates = pd.Series(dates, index=dates).groupby(dates.to_period("M")).max().to_numpy()
    me_close = close_ff.loc[me_dates]
    me_cm = cm.loc[me_dates]
    me_elig = elig.loc[me_dates]
    fwd = me_close.shift(-1) / me_close - 1.0
    rows, decile_rets = [], {d: [] for d in range(1, 11)}
    for i in range(len(me_dates) - 1):
        valid = me_cm.iloc[i][me_elig.iloc[i] & me_cm.iloc[i].notna() & (me_cm.iloc[i] > 0)]
        if len(valid) < 50:
            continue
        ordered = valid.sort_values(ascending=True, kind="mergesort")
        groups = np.array_split(np.arange(len(ordered)), 10)
        f = fwd.iloc[i]
        legs = []
        for d, g in enumerate(groups, 1):
            codes_d = ordered.index[g]
            r = f[codes_d]
            r = r[np.isfinite(r)]
            legs.append(float(r.mean()) if len(r) else np.nan)
            if np.isfinite(legs[-1]):
                decile_rets[d].append(legs[-1])
        if not all(np.isfinite(x) for x in legs):
            continue
        rows.append({"formation_month_end": str(pd.Timestamp(me_dates[i]).date()),
                     "holding_month": str(pd.Timestamp(me_dates[i]).to_period("M") + 1),
                     "n_valid": int(len(valid)),
                     **{f"D{d}": round(legs[d - 1], 6) for d in range(1, 11)},
                     "D1_minus_D10": round(legs[0] - legs[9], 6)})
    dec = pd.DataFrame(rows)
    dec.to_csv(EVIDENCE / "decile-monthly.csv", index=False)
    x = dec["D1_minus_D10"].to_numpy()
    t_naive = float(x.mean() / (x.std(ddof=1) / np.sqrt(len(x))))
    report["size_decile_spread"] = {
        "n_months": len(dec), "mean_monthly_D1_minus_D10": round(float(x.mean()), 6),
        "t_naive": round(t_naive, 4), "nw_lag1": nw_mean_t(x, 1), "nw_lag3": nw_mean_t(x, 3),
        "decile_mean_monthly": {f"D{d}": round(float(np.mean(v)), 6) for d, v in decile_rets.items()},
        "decile_annualized_approx": {f"D{d}": round(float((1 + np.mean(v)) ** 12 - 1), 4)
                                     for d, v in decile_rets.items()},
        "first_half_mean": round(float(x[:len(x) // 2].mean()), 6),
        "second_half_mean": round(float(x[len(x) // 2:].mean()), 6),
        "note": "月末形成/次月持有，前向窗口不重叠；NW 防残余序列相关；宇宙=399101 PIT 重构合格池"}

    # 成本敏感性
    report["cost_sensitivity"] = {
        name: {"cagr_calendar": runs[name]["stats"]["cagr_calendar"],
               "max_drawdown": runs[name]["stats"]["max_drawdown"],
               "sharpe": runs[name]["stats"]["sharpe"]}
        for name in runs}
    report["cost_sensitivity"]["cost_drag_cagr_pp"] = round(
        (runs["zerocost"]["stats"]["cagr_calendar"] - runs["base"]["stats"]["cagr_calendar"]) * 100, 2)
    report["cost_sensitivity"]["slippage_stress_drag_cagr_pp"] = round(
        (runs["base"]["stats"]["cagr_calendar"] - runs["stress"]["stats"]["cagr_calendar"]) * 100, 2)

    # 容量：买入成交对应 circ_mv / amount
    trades = pd.read_csv(EVIDENCE / "trades-base.csv", parse_dates=["timestamp"])
    buys = trades[trades["side"] == "buy"].copy()
    key = panel.set_index(["ts_code", "trade_date"])
    buys["circ_mv_wan"] = [key["circ_mv"].get((c, d), np.nan)
                           for c, d in zip(buys["code"], buys["timestamp"])]
    buys["amount_qian"] = [key["amount"].get((c, d), np.nan)
                           for c, d in zip(buys["code"], buys["timestamp"])]
    med_mv = float(buys["circ_mv_wan"].median())
    med_amt = float(buys["amount_qian"].median())
    report["capacity"] = {
        "median_circ_mv_yi": round(med_mv / 1e4, 3),
        "p10_circ_mv_yi": round(float(buys["circ_mv_wan"].quantile(0.1)) / 1e4, 3),
        "median_daily_amount_wan": round(med_amt / 10, 1),
        "p10_daily_amount_wan": round(float(buys["amount_qian"].quantile(0.1)) / 10, 1),
        "capacity_1pct_participation_5slots_wan": round(5 * 0.01 * med_amt / 10, 1),
        "note": "1% 参与率假设下 5 槽总容量（万元）；微盘实际冲击成本远超常数滑点，克隆拥挤未建模"}

    # 完整性核对
    integrity = {}
    sample = ["002001.SZ", "002475.SZ", "002087.SZ", "002717.SZ", "003816.SZ"]
    ident = {}
    for code in sample:
        art = pd.read_csv(RUNS / "base/artifacts" / f"ohlcv_{code}.csv", index_col=0, parse_dates=True)
        prep = close[code].reindex(art.index)
        ok = np.isfinite(art["close"]) & np.isfinite(prep)
        rel = float(np.max(np.abs(art["close"][ok] / prep[ok] - 1))) if ok.any() else None
        ident[code] = {"rows": int(ok.sum()), "max_rel_err": rel}
    integrity["data_identity_prep_vs_artifact"] = ident

    fills = pd.read_json(RUNS / "base/artifacts/fills.jsonl", lines=True)
    fills["date"] = pd.to_datetime(fills["timestamp"]).dt.normalize()
    mask = set(pd.to_datetime(json.loads((RUNS / "base/config.json").read_text())["rebalance_mask"]))
    integrity["fills_total"] = int(len(fills))
    integrity["fills_outside_mask"] = int((~fills["date"].isin(mask)).sum())
    sig = fills[fills["reason"] != "end_of_backtest"]
    day_side = sig.groupby(["symbol", "date"])["action"].apply(set)
    same_day = day_side[day_side.apply(lambda s: len(s) > 1)]
    integrity["t_plus_1_same_day_multi_action_signal_fills"] = int(len(same_day))
    integrity["terminal_liquidation_fills"] = int((fills["reason"] == "end_of_backtest").sum())
    integrity["fill_actions"] = sorted(fills["action"].unique().tolist())

    pos = pd.read_csv(RUNS / "base/artifacts/positions.csv", index_col=0, parse_dates=True)
    held = pos > 1e-9
    integrity["max_concurrent_positions"] = int(held.sum(axis=1).max())
    integrity["days_with_gt5_positions"] = int((held.sum(axis=1) > 5).sum())
    integrity["gt5_note"] = "超 5 持仓 = 跌停/停牌卖不出而保留的旧仓（引擎真实约束），非目标变更"
    delist_pivot = panel.pivot(index="trade_date", columns="ts_code", values="is_delist").sort_index().fillna(False).astype(bool)
    held_delist = held & delist_pivot.reindex_like(held).fillna(False)
    integrity["held_delist_period_days"] = int(held_delist.to_numpy().sum())
    integrity["held_delist_codes"] = sorted(held_delist.columns[held_delist.any()].tolist())
    listing = pd.read_csv(WORK / "prep/listing.tsv", sep="\t", header=None,
                          names=["ts_code", "first_bar", "last_bar", "bars"], parse_dates=["first_bar", "last_bar"])
    delisted = set(listing.loc[listing["last_bar"] < pd.Timestamp("2026-11-01"), "ts_code"])
    traded_codes = set(trades["code"])
    integrity["delisted_codes_in_universe"] = len(delisted)
    integrity["delisted_codes_ever_traded"] = len(delisted & traded_codes)
    tp = pd.read_csv(RUNS / "base/artifacts/target_positions.csv", index_col=0, parse_dates=True)
    integrity["target_weight_sum_max"] = round(float(tp.sum(axis=1).max()), 6)
    report["integrity"] = integrity

    # 判定
    sp = report["size_decile_spread"]
    prem = (sp["mean_monthly_D1_minus_D10"] > 0
            and sp["nw_lag3"]["t_nw"] is not None and sp["nw_lag3"]["t_nw"] > 2
            and runs["base"]["stats"]["cagr_calendar"] > report["benchmarks"]["ew_eligible"]["cagr_calendar"])
    frag = {}
    for w in REGIME_WINDOWS:
        row = report["subperiods"][w]
        sb, ew = row["strategy_base"], row["ew_eligible"]
        frag[w] = bool(sb and ew and (sb["max_drawdown"] <= -0.15
                                      or sb["return"] < ew["return"] - 0.10))
    fragility = all(frag.values())
    contrary = (sp["mean_monthly_D1_minus_D10"] < 0
                and sp["nw_lag3"]["t_nw"] is not None and sp["nw_lag3"]["t_nw"] < -2
                and runs["base"]["stats"]["cagr_calendar"] < report["benchmarks"]["ew_eligible"]["cagr_calendar"])
    verdict = "validated" if (prem and fragility) else ("rejected" if contrary else "research_only")
    report["verdict"] = {
        "result": verdict,
        "size_premium_holds": bool(prem),
        "regime_fragility_confirmed": bool(fragility),
        "regime_window_checks": frag,
        "reasoning": {
            "D1_minus_D10_mean": sp["mean_monthly_D1_minus_D10"],
            "D1_minus_D10_nw_lag3_t": sp["nw_lag3"]["t_nw"],
            "strategy_cagr": runs["base"]["stats"]["cagr_calendar"],
            "ew_eligible_cagr": report["benchmarks"]["ew_eligible"]["cagr_calendar"],
            "strategy_mdd": runs["base"]["stats"]["max_drawdown"]}}

    pd.DataFrame({"ew_all": ew_all_eq, "ew_eligible": ew_elig_eq,
                  "hs300_price": bench["hs300_price"].reindex(dates),
                  "sme_composite_price": bench["sme_composite_price"].reindex(dates)}).to_csv(
        EVIDENCE / "equity-benchmarks.csv")
    (EVIDENCE / "analysis.json").write_text(json.dumps(report, ensure_ascii=False, indent=2, default=str))
    print(json.dumps({"verdict": report["verdict"],
                      "base": runs["base"]["stats"],
                      "ew_eligible": report["benchmarks"]["ew_eligible"],
                      "spread_nw3": sp["nw_lag3"],
                      "regime": frag}, ensure_ascii=False, indent=2))
    print("ANALYSIS_OK")


if __name__ == "__main__":
    main()
