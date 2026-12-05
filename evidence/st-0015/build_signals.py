"""st-0015 首板次日低开低吸 — research signal generation + daily event study.

BOUNDED DAILY APPROXIMATION. The strategy's D+1 11:28 take-profit and 14:50
clear need MINUTE bars; daily data cannot reproduce them. This script measures
the mechanism (first-board + 60d relative-low + 3-4% low-open -> next-day
rebound) on daily OHLC, with the exit approximated by D+1 close (14:50 proxy),
D+1 open (lower timing bound) and D+1 high (upper bound, NOT a fillable claim).

Data: ClickHouse ashare via SSH tunnel (see fetch.sh). Raw OHLC + pre_close +
adj_factor from stk_factor_pro; actual up/down limit from stk_limit; ST from
stk_st_daily; suspension from stk_suspend; listing date from stk_info; SSE
trade_calendar; index close from idx_factor_pro (regime).

Caliber: signal detection on RAW prices + actual limit prices (the rules are
defined on traded prices). Return computation on HFQ (后复权 = raw*adj_factor)
total-return basis to avoid ex-dividend distortion over the 1-2 day hold.
Costs: commission 0.025% bilateral (min 5 CNY ignored at full-position notional),
transfer 0.001% bilateral, stamp 0.05% sell-only, slippage 0.1% bilateral.

Fill model: entry is at the LOW OPEN (not a limit-up queue), so it is fillable
whenever the stock trades on D (vol>0, not suspended); a 3-4% low open is far
above the -10% limit-down band, so the entry is never price-blocked. Exit on D+1
is blocked if D+1 closes limit-down (no buyers) or is suspended -> forced hold;
if D+1 closes limit-up the strategy CHOOSES to hold until the board opens.
"""
import json
import os
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

pd.set_option("future.no_silent_downcasting", True)

DATA = Path(os.environ.get("ST0015_DATA", "/var/folders/1y/6fl87z5s1cdg4y564gbxsp2h0000gp/T/opencode/st0015-work/data"))
OUT = Path(os.environ.get("ST0015_OUT", "/Users/mgong/LegoNanoBot/vibetrading-strategy-library/evidence/st-0015"))
OUT.mkdir(parents=True, exist_ok=True)

SLIP = 0.001
COMM = 0.00025
TRANSFER = 0.00001
STAMP = 0.0005
FEE_FRAC = 2 * COMM + 2 * TRANSFER + STAMP  # round-trip fractional fee (min 5 ignored)
COST_FRAC = 2 * SLIP + FEE_FRAC
ANN = 252
RP_MAX = 0.50
GAP_LO, GAP_HI = 0.96, 0.97
MAX_HOLD = 20  # stock bars cap for forced liquidation (no stop-loss in strategy)
EVAL_START = "2016-01-01"
EVAL_END = "2026-12-03"


def rd(name, **kw):
    kw.setdefault("na_values", ["\\N"])
    return pd.read_csv(DATA / name, compression="gzip", **kw)


def load():
    fac = pd.concat([rd(f"factor-{t}.csv.gz") for t in ("2015-2019", "2020-2024", "2025-2026")], ignore_index=True)
    fac["trade_date"] = pd.to_datetime(fac["trade_date"])
    lim = pd.concat([rd(f"limit-{t}.csv.gz") for t in ("2015-2019", "2020-2024", "2025-2026")], ignore_index=True)
    lim["trade_date"] = pd.to_datetime(lim["trade_date"])
    st = rd("st.csv.gz"); st["trade_date"] = pd.to_datetime(st["trade_date"])
    su = rd("suspend.csv.gz"); su["trade_date"] = pd.to_datetime(su["trade_date"])
    info = rd("info.csv.gz")
    cal = rd("calendar.csv.gz")
    idx = rd("index.csv.gz"); idx["trade_date"] = pd.to_datetime(idx["trade_date"])

    df = fac.merge(lim, on=["ts_code", "trade_date"], how="left")
    # fallback limit from pre_close where stk_limit missing (main board 10%)
    miss = df["up_limit"].isna()
    df.loc[miss, "up_limit"] = (df.loc[miss, "pre_close"] * 1.1).round(2)
    df.loc[miss, "down_limit"] = (df.loc[miss, "pre_close"] * 0.9).round(2)
    df["is_st"] = df.set_index(["ts_code", "trade_date"]).index.isin(
        st.set_index(["ts_code", "trade_date"]).index).astype(int)
    sus = su[su["suspend_type"] == "S"]
    df["is_susp"] = df.set_index(["ts_code", "trade_date"]).index.isin(
        sus.set_index(["ts_code", "trade_date"]).index).astype(int)
    df = df.merge(info[["ts_code", "list_date"]], on="ts_code", how="left")
    df["list_date"] = pd.to_datetime(df["list_date"], format="%Y%m%d", errors="coerce")

    # calendar ordinal + next market day
    cal_dates = pd.to_datetime(cal["cal_date"], format="%Y%m%d").sort_values().reset_index(drop=True)
    ordinal = {d: i for i, d in enumerate(cal_dates)}
    nxt = {cal_dates[i]: cal_dates[i + 1] for i in range(len(cal_dates) - 1)}
    df["ord"] = df["trade_date"].map(ordinal)
    # listing age in trading days
    list_ord = df["list_date"].map(lambda d: ordinal.get(d, np.nan) if pd.notna(d) else np.nan)
    # first trading day >= list_date
    def first_ord(d):
        if pd.isna(d):
            return np.nan
        i = cal_dates.searchsorted(d)
        return i if i < len(cal_dates) else np.nan
    df["list_ord"] = df["list_date"].map(first_ord)
    df["age"] = df["ord"] - df["list_ord"]

    df = df.sort_values(["ts_code", "trade_date"]).reset_index(drop=True)
    # hfq total-return prices
    for c in ("open", "high", "low", "close"):
        df[c + "_hfq"] = df[c] * df["adj_factor"]
    return df, cal_dates, nxt, idx


def compute(df, nxt):
    g = df.groupby("ts_code", sort=False)
    # entry gap = open/昨日收盘价; source pre_close is ~84% NULL, so use prior raw close
    df["prev_close"] = g["close"].shift(1)
    mu = df["up_limit"].isna()
    df.loc[mu, "up_limit"] = (df.loc[mu, "prev_close"] * 1.1).round(2)
    df.loc[mu, "down_limit"] = (df.loc[mu, "prev_close"] * 0.9).round(2)
    df["lu"] = (df["close"] - df["up_limit"]).abs() < 0.005
    df["ld"] = (df["close"] - df["down_limit"]).abs() < 0.005
    df["lu_prev"] = g["lu"].shift(1).fillna(False).astype(bool)
    df["fb"] = df["lu"] & (~df["lu_prev"])  # first board at t
    df["low60"] = g["low"].rolling(60, min_periods=60).min().reset_index(level=0, drop=True)
    df["high60"] = g["high"].rolling(60, min_periods=60).max().reset_index(level=0, drop=True)
    denom = df["high60"] - df["low60"]
    df["rp"] = np.where(denom > 0, (df["close"] - df["low60"]) / denom, np.nan)
    df["gap"] = df["open"] / df["prev_close"]
    df["tradable"] = (df["vol"] > 0) & (df["open"] > 0) & (df["is_susp"] == 0)

    # align selection-day (D-1) conditions to entry day D
    df["fb_prev"] = g["fb"].shift(1).fillna(False).astype(bool)
    df["rp_prev"] = g["rp"].shift(1)
    df["st_prev"] = g["is_st"].shift(1).fillna(0)
    df["susp_prev"] = g["is_susp"].shift(1).fillna(0)
    df["age_prev"] = g["age"].shift(1)
    df["amount_prev"] = g["amount"].shift(1)
    df["pool_prev"] = (df["st_prev"] == 0) & (df["susp_prev"] == 0) & (df["age_prev"] >= 50)

    df["signal"] = (df["fb_prev"] & (df["rp_prev"] <= RP_MAX) & df["gap"].between(GAP_LO, GAP_HI)
                    & df["tradable"] & df["pool_prev"] & (df["is_st"] == 0))
    df["mirror_amount"] = df["amount_prev"] >= 1e5  # 千元 -> >=1亿 CNY

    # forward 1-bar (D+1) values, per stock
    for c in ("trade_date", "open", "high", "low", "close", "open_hfq", "high_hfq", "close_hfq",
              "up_limit", "down_limit", "vol", "is_susp", "lu", "ld"):
        df["n_" + c] = g[c].shift(-1)
    df["expected_next"] = df["trade_date"].map(nxt)
    df["d1_exists"] = df["n_trade_date"] == df["expected_next"]
    df["d1_tradable"] = (df["n_vol"] > 0) & (df["n_is_susp"] == 0)
    return df


def net(gross):
    return gross - COST_FRAC


def fwd_returns(df):
    o = df["open_hfq"]
    valid = df["d1_exists"] & df["d1_tradable"] & df["tradable"]
    df["r_d1_close"] = np.where(valid, df["n_close_hfq"] / o - 1.0, np.nan)
    df["r_d1_open"] = np.where(valid, df["n_open_hfq"] / o - 1.0, np.nan)
    df["r_d1_high"] = np.where(valid, df["n_high_hfq"] / o - 1.0, np.nan)
    df["r_d1_close_net"] = net(df["r_d1_close"])
    df["r_d1_open_net"] = net(df["r_d1_open"])
    df["r_d1_high_net"] = net(df["r_d1_high"])
    # exit-block flags on D+1
    df["d1_limit_up"] = df["n_lu"].fillna(False)
    df["d1_limit_down"] = df["n_ld"].fillna(False)
    df["d1_blocked"] = df["d1_exists"] & (~df["d1_tradable"] | df["d1_limit_down"])
    return df


def strategy_exit(df):
    """Per-signal walk: sell at first bar >=D+1 that is tradable, not limit-up
    (strategy choice) and not limit-down (can't sell). Daily proxy for 14:50."""
    cols = ["trade_date", "open_hfq", "close_hfq", "vol", "is_susp", "lu", "ld", "ord"]
    sig = df[df["signal"]][["ts_code", "trade_date", "open_hfq", "ord"]].copy()
    sig_codes = set(sig["ts_code"])
    groups = {code: sub[cols].reset_index(drop=True) for code, sub in df.groupby("ts_code", sort=False) if code in sig_codes}
    exits = []
    for code, d, entry_hfq, entry_ord in sig.itertuples(index=False, name=None):
        s = groups[code]
        pos = s.index[s["trade_date"] == d]
        if len(pos) == 0:
            exits.append((np.nan, np.nan, np.nan, "no_bar")); continue
        i = pos[0]
        j = i + 1
        exit_j = None
        reason = "cap"
        while j < len(s) and (j - i) <= MAX_HOLD:
            row = s.iloc[j]
            tradable = (row["vol"] > 0) and (row["is_susp"] == 0)
            if not tradable or row["ld"]:
                j += 1; continue
            if row["lu"]:
                j += 1; continue
            exit_j = j; reason = "normal"; break
        if exit_j is None:
            exit_j = min(i + MAX_HOLD, len(s) - 1); reason = "forced_cap"
        sell_hfq = s.iloc[exit_j]["close_hfq"]
        r = sell_hfq * (1 - SLIP) / (entry_hfq * (1 + SLIP)) - 1.0 - FEE_FRAC
        mkt_days = s.iloc[exit_j]["ord"] - entry_ord
        exits.append((r, exit_j - i, mkt_days, reason))
    sig[["r_exit_net", "hold_bars", "hold_mkt_days", "exit_reason"]] = pd.DataFrame(exits, index=sig.index)
    return sig


def tstats(x):
    x = pd.Series(x).dropna()
    n = len(x)
    if n < 2:
        return {"n": int(n), "mean": None, "median": None, "std": None, "win_rate": None, "t_naive": None, "p_naive": None}
    m = float(x.mean()); sd = float(x.std(ddof=1))
    t = m / (sd / np.sqrt(n)) if sd > 0 else 0.0
    p = 2 * stats.t.sf(abs(t), n - 1)
    return {"n": int(n), "mean": round(m, 6), "median": round(float(x.median()), 6),
            "std": round(sd, 6), "win_rate": round(float((x > 0).mean()), 4),
            "t_naive": round(float(t), 4), "p_naive": round(float(p), 6)}


def nw_mean_t(x, lag):
    x = np.asarray(pd.Series(x).dropna(), dtype=float)
    n = len(x)
    if n < 3:
        return None
    m = x.mean(); e = x - m
    s = e @ e / n
    for l in range(1, lag + 1):
        w = 1.0 - l / (lag + 1.0)
        s += 2 * w * (e[l:] @ e[:-l]) / n
    se = np.sqrt(s / n)
    return {"mean": round(float(m), 6), "t_nw": round(float(m / se), 4) if se > 0 else None,
            "se": round(float(se), 6), "lag": lag, "n": int(n)}


def greedy_nonoverlap(dates, cal_ord, spacing=2):
    picked = []; last = -10**9
    for d in sorted(dates):
        i = cal_ord.get(d, -10**9)
        if i - last >= spacing:
            picked.append(d); last = i
    return set(picked)


def main():
    df, cal_dates, nxt, idx = load()
    df = compute(df, nxt)
    df = fwd_returns(df)
    cal_ord = {d: i for i, d in enumerate(cal_dates)}

    ev = df[df["signal"] & (df["trade_date"] >= EVAL_START) & (df["trade_date"] <= EVAL_END)].copy()
    sig_exit = strategy_exit(df)
    sig_exit = sig_exit[(sig_exit["trade_date"] >= EVAL_START) & (sig_exit["trade_date"] <= EVAL_END)]
    ev = ev.merge(sig_exit[["ts_code", "trade_date", "r_exit_net", "hold_bars", "hold_mkt_days", "exit_reason"]],
                  on=["ts_code", "trade_date"], how="left")

    # baselines (same days, equal weight)
    base_all = df[df["tradable"] & df["d1_exists"] & df["d1_tradable"] &
                  (df["trade_date"] >= EVAL_START) & (df["trade_date"] <= EVAL_END)]
    uni_daily = base_all.groupby("trade_date")["r_d1_close_net"].mean()
    fb = df[df["fb_prev"] & df["tradable"] & df["d1_exists"] & df["d1_tradable"] &
            (df["trade_date"] >= EVAL_START) & (df["trade_date"] <= EVAL_END)]
    fb_daily = fb.groupby("trade_date")["r_d1_close_net"].mean()
    # decomposition subsets
    lo_only = df[df["fb_prev"] & df["gap"].between(GAP_LO, GAP_HI) & (df["rp_prev"] > RP_MAX) &
                 df["tradable"] & df["pool_prev"] & (df["is_st"] == 0) & df["d1_exists"] & df["d1_tradable"] &
                 (df["trade_date"] >= EVAL_START)]
    rp_only = df[df["fb_prev"] & (df["rp_prev"] <= RP_MAX) & ~df["gap"].between(GAP_LO, GAP_HI) &
                 df["tradable"] & df["pool_prev"] & (df["is_st"] == 0) & df["d1_exists"] & df["d1_tradable"] &
                 (df["trade_date"] >= EVAL_START)]

    # regime from Shanghai Composite 20d momentum
    sh = idx[idx["ts_code"] == "000001.SH"].sort_values("trade_date").set_index("trade_date")["close"]
    mom20 = sh / sh.shift(20) - 1.0
    ev["regime"] = ev["trade_date"].map(lambda d: "weak" if mom20.get(d, np.nan) < 0 else "hot")

    # day-aggregated event series
    ev_daily = ev.groupby("trade_date")["r_d1_close_net"].mean()
    ev_daily_exit = ev.groupby("trade_date")["r_exit_net"].mean()
    common = ev_daily.index.intersection(uni_daily.index)
    excess = (ev_daily.loc[common] - uni_daily.loc[common])

    results = {
        "entry": "st-0015",
        "grade": "bounded daily approximation; D+1 11:28/14:50 intraday exit NOT reproducible",
        "window": [EVAL_START, EVAL_END],
        "caliber": {"signal": "raw OHLC + stk_limit actual prices", "return": "hfq total return (raw*adj_factor)",
                    "cost_round_trip_frac": round(COST_FRAC, 6), "slippage_per_side": SLIP,
                    "commission_rate": COMM, "transfer_fee": TRANSFER, "stamp_tax_sell": STAMP,
                    "commission_min_5CNY": "ignored at full-position notional"},
        "fill_model": {
            "entry": "buy at D open (low-open 3-4%, NOT limit-up queue); fillable if D tradable; never price-blocked (open>limit-down)",
            "exit": "D+1 close proxy for 14:50; hold if D+1 closes limit-up (strategy choice) or limit-down/suspended (can't sell); cap 20 bars",
            "yaogu_reference": "ksmarisa520/AShare-yaogu-screening: 506 first-board samples/14 days, assume-all-fill +1.44%/trade vs actually-fillable -0.06%/trade (limit-up QUEUE entry tax; our low-open entry avoids the worst of it)",
        },
        "counts": {
            "raw_signals": int(len(ev)),
            "mirror_amount_ge_1e8": int(ev["mirror_amount"].sum()),
            "universe_stock_days": int(len(base_all)),
            "firstboard_stock_days": int(len(fb)),
            "signal_days": int(ev["trade_date"].nunique()),
        },
        "headline": {
            "r_d1_close_net": tstats(ev["r_d1_close_net"]),
            "r_d1_open_net": tstats(ev["r_d1_open_net"]),
            "r_d1_high_net": tstats(ev["r_d1_high_net"]),
            "r_exit_net_strategy": tstats(ev["r_exit_net"]),
            "r_d1_close_gross": tstats(ev["r_d1_close"]),
        },
        "baseline_comparison": {
            "universe_daily_mean": round(float(uni_daily.mean()), 6),
            "firstboard_daily_mean": round(float(fb_daily.mean()), 6),
            "signal_day_mean": round(float(ev_daily.mean()), 6),
            "excess_vs_universe_day_paired": tstats(excess),
            "excess_nw_lag2": nw_mean_t(excess, 2),
            "low_open_only_rp_gt05": tstats(lo_only["r_d1_close_net"]),
            "rp_only_gap_outside": tstats(rp_only["r_d1_close_net"]),
        },
        "statistical_robustness": {
            "naive_per_event": tstats(ev["r_d1_close_net"]),
            "naive_caveat": "per-event t inflated by same-day cross-sectional correlation and 1-day overlap",
            "day_aggregated": tstats(ev_daily),
            "day_aggregated_exit": tstats(ev_daily_exit),
            "non_overlapping_spacing2": None,
            "excess_nw_lag2": nw_mean_t(excess, 2),
        },
        "fillability": {
            "entry_fill_rate": round(float(ev["tradable"].mean()), 4),
            "d1_limit_up_hold_frac": round(float(ev["d1_limit_up"].mean()), 4),
            "d1_blocked_frac": round(float(ev["d1_blocked"].mean()), 4),
            "exit_reason_counts": ev["exit_reason"].value_counts().to_dict(),
            "mean_hold_mkt_days": round(float(ev["hold_mkt_days"].mean()), 3),
            "assume_all_fill_mean": round(float(ev["r_d1_close_net"].mean()), 6),
            "fillable_strategy_exit_mean": round(float(ev["r_exit_net"].mean()), 6),
        },
        "subperiods": {},
    }
    # non-overlapping greedy on signal days spacing>=2
    no_days = greedy_nonoverlap(ev["trade_date"].unique(), cal_ord, spacing=2)
    ev_no = ev[ev["trade_date"].isin(no_days)]
    results["statistical_robustness"]["non_overlapping_spacing2"] = tstats(ev_no["r_d1_close_net"])
    results["statistical_robustness"]["non_overlapping_n_days"] = len(no_days)

    # subperiods: regime, halves, years
    for label, mask in (("weak_market", ev["regime"] == "weak"), ("hot_market", ev["regime"] == "hot")):
        sub = ev[mask]
        results["subperiods"][label] = {"r_d1_close_net": tstats(sub["r_d1_close_net"]),
                                        "r_exit_net": tstats(sub["r_exit_net"]), "n_days": int(sub["trade_date"].nunique())}
    mid = pd.Timestamp(EVAL_START) + (pd.Timestamp(EVAL_END) - pd.Timestamp(EVAL_START)) / 2
    for label, mask in (("first_half", ev["trade_date"] <= mid), ("second_half", ev["trade_date"] > mid)):
        sub = ev[mask]
        results["subperiods"][label] = {"r_d1_close_net": tstats(sub["r_d1_close_net"]),
                                        "r_exit_net": tstats(sub["r_exit_net"]), "n_days": int(sub["trade_date"].nunique())}
    yearly = {}
    for y, sub in ev.groupby(ev["trade_date"].dt.year):
        yearly[str(y)] = {"n": int(len(sub)), "mean_d1_close_net": round(float(sub["r_d1_close_net"].mean()), 6) if len(sub) else None,
                          "win_rate": round(float((sub["r_d1_close_net"] > 0).mean()), 4) if len(sub) else None,
                          "mean_exit_net": round(float(sub["r_exit_net"].mean()), 6) if len(sub) else None}
    results["subperiods"]["calendar_years"] = yearly

    # mirror amount filter sensitivity
    mir = ev[ev["mirror_amount"]]
    results["mirror_amount_sensitivity"] = {"n": int(len(mir)), "r_d1_close_net": tstats(mir["r_d1_close_net"]),
                                            "r_exit_net": tstats(mir["r_exit_net"])}

    # write artifacts
    ev_out = ev[["ts_code", "trade_date", "rp_prev", "gap", "amount_prev", "mirror_amount", "regime",
                 "r_d1_close", "r_d1_close_net", "r_d1_open_net", "r_d1_high_net", "r_exit_net",
                 "hold_mkt_days", "exit_reason", "d1_limit_up", "d1_blocked"]].copy()
    ev_out["trade_date"] = ev_out["trade_date"].dt.strftime("%Y-%m-%d")
    ev_out.to_csv(OUT / "signals.csv", index=False)
    pd.DataFrame({"date": uni_daily.index.strftime("%Y-%m-%d"), "universe_d1_close_net": uni_daily.values}).to_csv(OUT / "baseline_universe_daily.csv", index=False)
    pd.DataFrame({"date": ev_daily.index.strftime("%Y-%m-%d"), "signal_d1_close_net": ev_daily.values,
                  "signal_exit_net": ev_daily_exit.reindex(ev_daily.index).values}).to_csv(OUT / "signal_daily_mean.csv", index=False)
    (OUT / "analysis.json").write_text(json.dumps(results, ensure_ascii=False, indent=2, default=str), encoding="utf-8")
    print(json.dumps(results, ensure_ascii=False, indent=2, default=str))


if __name__ == "__main__":
    main()
