"""st-0020 验证分析：MDD 排序、子周期、成本敏感性、鞭打计数。

所有数字来自 VT 回测引擎真实输出（equity.csv / ohlcv_*.csv / trades.csv /
target_positions.csv）。B&H 基准按 batch1 约定从各 run 自己的 ohlcv artifact
计算（首评估 bar 开盘建仓、末日收盘、零成本），与策略同数据 basis。
机制主张（预先声明）：指数级 MA250 年线择时（100%/0%、次日开盘执行、含真实
成本）相对买入持有降低最大回撤（timing MDD < B&H MDD），不要求跑赢 B&H 收益。
"""
import json
import os
from pathlib import Path

import numpy as np
import pandas as pd

RUNS = Path(os.environ.get("ST0020_RUNS", str(Path.home() / ".vibe-trading/runs")))
OUT = Path(os.environ.get("ST0020_OUT", "/Users/mgong/LegoNanoBot/vibetrading-strategy-library/evidence/st-0020"))
ANN = 252
VARIANTS = {
    "confirm3": "lib-st0020-confirm3",
    "cross1": "lib-st0020-cross1",
    "confirm3_cost10": "lib-st0020-confirm3-cost10",
    "cross1_cost10": "lib-st0020-cross1-cost10",
}


def mdd(s):
    return float((s / s.cummax() - 1.0).min())


def perf(eq):
    rets = eq.pct_change().dropna()
    years = (eq.index[-1] - eq.index[0]).days / 365.25
    total = float(eq.iloc[-1] / eq.iloc[0] - 1.0)
    cagr = float((eq.iloc[-1] / eq.iloc[0]) ** (1 / years) - 1.0) if years > 0 else 0.0
    sharpe = float(rets.mean() / rets.std() * np.sqrt(ANN)) if rets.std() > 0 else 0.0
    return {"total_return": round(total, 6), "cagr": round(cagr, 6),
            "max_drawdown": round(mdd(eq), 6), "sharpe": round(sharpe, 4)}


def load(name):
    rd = RUNS / name / "artifacts"
    eq = pd.read_csv(rd / "equity.csv", index_col=0, parse_dates=True)["equity"]
    oh = pd.read_csv(rd / "ohlcv_000300.SH.csv", index_col=0, parse_dates=True)
    tp = pd.read_csv(rd / "target_positions.csv", index_col=0, parse_dates=True)["000300.SH"]
    tr = pd.read_csv(rd / "trades.csv")
    m = pd.read_csv(rd / "metrics.csv").iloc[0].to_dict()
    return eq, oh, tp, tr, m


def bh_equity(oh, window):
    o = oh["open"].reindex(window)
    c = oh["close"].reindex(window)
    first = o.first_valid_index()
    shares = 100_000_000.0 / float(o.loc[first])
    return (shares * c).loc[first:]


def sub(eq, lo, hi):
    seg = eq.loc[lo:hi]
    if len(seg) < 3:
        return None
    return {"start": str(seg.index[0].date()), "end": str(seg.index[-1].date()), **perf(seg)}


def halves(eq):
    mid = eq.index[0] + (eq.index[-1] - eq.index[0]) / 2
    return {"first_half": sub(eq, eq.index[0], mid), "second_half": sub(eq, mid, eq.index[-1])}


def years(eq):
    g = eq.groupby(eq.index.year)
    first, last = g.first(), g.last()
    return {int(y): round(float(last[y] / first[y] - 1.0), 6) for y in last.index}


def year_mdd(eq):
    out = {}
    for y, seg in eq.groupby(eq.index.year):
        if len(seg) > 2:
            out[int(y)] = round(mdd(seg), 6)
    return out


def flips(tp):
    return int((tp.diff().abs() > 0).sum())


def main():
    report = {"claim": "指数级 MA250 年线择时相对买入持有降低最大回撤（timing MDD < B&H MDD），不要求跑赢收益",
              "data": {"source": "tushare index_daily", "code": "000300.SH",
                       "caliber": "价格指数（不含分红），与条目引用 zpyztech 实测同口径",
                       "evaluation_window": "2015-01-05 → 2026-09-01", "warmup_from": "2013-06-03"},
              "variants": {}}

    # B&H 基准（用 confirm3 run 的 ohlcv，所有 run 同数据）
    eq0, oh0, _, _, _ = load(VARIANTS["confirm3"])
    bh = bh_equity(oh0, eq0.index)
    bh_perf = perf(bh)
    report["benchmark_buy_and_hold"] = {
        **bh_perf, "halves": halves(bh), "year_returns": years(bh), "year_mdd": year_mdd(bh),
        "sub_2016_2026": sub(bh, "2016-01-01", "2026-09-01"),
        "sub_2022": sub(bh, "2022-01-01", "2022-12-31"),
        "convention": "首评估 bar 开盘建仓、末日收盘、零成本、同 ohlcv artifact",
    }

    for label, name in VARIANTS.items():
        eq, oh, tp, tr, m = load(name)
        strat = perf(eq)
        flips_n = flips(tp)
        entries = int((tr["event"] == "entry").sum()) if "event" in tr.columns else len(tr) // 2
        rep = {
            "run": name,
            "confirm_days": 3 if "confirm3" in label else 1,
            "commission_rate": 0.001 if "cost10" in label else 0.0005,
            "engine_metrics": {k: m.get(k) for k in
                               ["total_return", "annual_return", "max_drawdown", "sharpe", "calmar",
                                "sortino", "trade_count", "avg_holding_days", "win_rate",
                                "risk_xray_avg_invested"]},
            "strategy_perf": strat,
            "target_flips": flips_n,
            "entry_fills": entries,
            "halves": halves(eq),
            "year_returns": years(eq),
            "year_mdd": year_mdd(eq),
            "sub_2016_2026": sub(eq, "2016-01-01", "2026-09-01"),
            "sub_2022": sub(eq, "2022-01-01", "2022-12-31"),
            "mdd_vs_bh_full": round(strat["max_drawdown"] - bh_perf["max_drawdown"], 6),
            "mdd_reduces_full": bool(strat["max_drawdown"] > bh_perf["max_drawdown"]),  # MDD 负值，更大=更浅
        }
        # 子窗口 MDD 排序（负值，strategy > bh 表示回撤更浅=改善）
        for wname, wlo, whi in [("first_half", None, None), ("second_half", None, None),
                                ("sub_2016_2026", "2016-01-01", "2026-09-01"),
                                ("sub_2022", "2022-01-01", "2022-12-31")]:
            if wname in ("first_half", "second_half"):
                s = rep["halves"][wname]
                b = report["benchmark_buy_and_hold"]["halves"][wname]
            else:
                s = rep[wname]
                b = report["benchmark_buy_and_hold"][wname]
            if s and b:
                rep.setdefault("mdd_reduces_by_window", {})[wname] = bool(s["max_drawdown"] > b["max_drawdown"])
        report["variants"][label] = rep

    # 成本敏感性：base vs cost10
    report["cost_sensitivity"] = {}
    for v in ["confirm3", "cross1"]:
        base = report["variants"][v]["strategy_perf"]
        high = report["variants"][v + "_cost10"]["strategy_perf"]
        report["cost_sensitivity"][v] = {
            "commission_0.05pct": base, "commission_0.10pct": high,
            "cagr_delta": round(high["cagr"] - base["cagr"], 6),
            "mdd_delta": round(high["max_drawdown"] - base["max_drawdown"], 6),
        }

    OUT.mkdir(parents=True, exist_ok=True)
    with open(OUT / "analysis.json", "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()