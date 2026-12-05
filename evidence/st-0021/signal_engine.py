"""st-0021 小市值轮动原版（399101 最小流通市值 5 只日度轮动）截面信号引擎。

规则逐字实现（entry_rules / exit_rules / signal_definition）：
  1. 股票池 = 调仓日时点 399101 中小板综指成分（PIT 重构：002/003 代码当日有 bar）。
  2. 按流通市值 circ_mv 升序取前 20 只（buy_stock_count×4）。
  3. 剔除 ST/*ST（is_st）、退市整理（is_delist）、停牌（当日无 bar，天然不在排名内）、
     涨停收盘（limit_up_close）、跌停收盘（limit_down_close）；然后取最小的 5 只。
     顺序固定：先排名取 20 → 再过滤 → 再取 5（与全市场先过滤再取 5 不同）。
  4. 等权：每只目标权重 0.2（5 槽）；不足 5 只时余额持现金，不加杠杆。
  5. 出场由引擎 rebalance 执行：不在当日目标的持仓卖出（权重 0）。

操作化声明（与原版差异，详见 README.md）：
  - 原版每日 14:40 调仓；本引擎收盘计算信号，VT 日线引擎内置 1 bar 延迟 →
    次日开盘成交（rebalance_mask=全部交易日，逐日执行）。
  - 市值时间戳 = 信号日收盘 circ_mv（收盘时点已知，次日开盘成交，无未来函数）；
    原版用 14:40 盘中市值，iamquant 复测用昨日市值，本口径介于两者之间。
  - 涨跌停过滤用信号日收盘 vs stk_limit 精确涨跌停价（原版 14:40 盘中状态近似）；
    引擎另在次日开盘按涨跌停带二次拦截（买不进涨停开盘、卖不出跌停开盘）。
  - 新增上市 < 50 交易日剔除（原版无此过滤；避免 IPO 前 5 日无涨跌幅限制等
    引擎未建模的发行制度，方向上移除新股炒作暴露，已声明）。
  - 原版"持仓涨停保留（无法卖出）"为作者对撮合的误解；引擎按真实约束建模：
    跌停卖不出、涨停买不进（涨停持仓可卖，符合交易所撮合）。
  - 并列市值按代码升序稳定排序（确定性 tie-break）。

输入 data_map：code -> 冻结帧（hfq OHLC + circ_mv + is_st/is_delist/
limit_up_close/limit_down_close/listed_days 等信号列，见 fetch_data.py）。
输出：code -> 目标权重 Series（union 日历，信号日收盘值；引擎自带次日开盘延迟，
本引擎不做任何输出 shift）。
"""
import numpy as np
import pandas as pd

TOP_RANK = 20        # buy_stock_count × 4
N_SLOTS = 5          # 目标持仓数
SLOT_WEIGHT = 0.2    # 1/5 等权（AST  scrubber 仅允许字面量顶层赋值）
MIN_LISTED_DAYS = 50


class SignalEngine:
    def generate(self, data_map):
        codes = sorted(data_map)
        union = pd.DatetimeIndex(
            sorted(set().union(*(set(data_map[c].index) for c in codes))))

        def panel(col, fill):
            return pd.DataFrame(
                {c: data_map[c][col] for c in codes}).reindex(union).fillna(fill)

        cm = panel("circ_mv", np.nan).to_numpy(dtype=float)
        st = panel("is_st", 0).to_numpy(dtype=float) > 0.5
        dl = panel("is_delist", 0).to_numpy(dtype=float) > 0.5
        lu = panel("limit_up_close", 0).to_numpy(dtype=float) > 0.5
        ld = panel("limit_down_close", 0).to_numpy(dtype=float) > 0.5
        young = panel("listed_days", 0).to_numpy(dtype=float) < MIN_LISTED_DAYS

        rankable = np.isfinite(cm) & (cm > 0)
        vals = np.where(rankable, cm, np.inf)
        order = np.argsort(vals, axis=1, kind="stable")
        top = order[:, :TOP_RANK]

        eligible = rankable & ~st & ~dl & ~lu & ~ld & ~young
        top_elig = np.take_along_axis(eligible, top, axis=1)
        cs = np.cumsum(top_elig, axis=1)
        pick = top_elig & (cs <= N_SLOTS)
        selected = np.zeros_like(eligible)
        np.put_along_axis(selected, top, pick, axis=1)
        weights = np.where(selected, SLOT_WEIGHT, 0.0)

        return {c: pd.Series(weights[:, j], index=union, name=c)
                for j, c in enumerate(codes)}
