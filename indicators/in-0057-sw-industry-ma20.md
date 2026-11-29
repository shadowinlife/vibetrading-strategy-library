---
id: in-0057
type: indicator
title: 申万行业20日均线统计系列（自持可得 ashare 自算：宽度占比/指数MA20，原 datahub sw_ma20 族 31 key）
status: candidate
markets:
- ashare
asset_classes:
- equity
- industry
horizon: 日频（ashare.stk_daily / idx_sw_daily 自算，窗口 20 日），行业宽度/趋势观察
related:
- in-0049
- in-0048
formula: |
  原 legulegu 语义双推断（占比 vs 均线值），自持两种均可计算，明确给出计算式（均为**自算**口径）：
  (a) 行业宽度占比（主口径，与 in-0049 同构）= 行业当日成分股中 close > MA20(close,20) 的家数占比 ×100%。
      MA20(close,20) = 个股 stk_daily.close 的滚动 20 日均值（含当日）；
      当日成分按 ashare.idx_sw_member_all 的 in_date/out_date point-in-time 取（in_date<=t 且 out_date 为空或 >t）。
  (b) 行业指数 MA20（备选）= ashare.idx_sw_daily.close 的滚动 20 日均值（含当日），指数点。
  自算口径自定义（窗口 20 日、成分按 point-in-time），与 legulegu 原值口径可能不同，须标注"自算"，不声称还原原值。
  参数维度：申万行业（原 legulegu 族为一级 31 行业；自持可按 idx_sw_member_all 层级扩展到二/三级）。
data_source: |
  自持 ClickHouse（宿主 47.98.53.40，库 ashare，ch-ashare-sync 经 Tushare 官方源同步）：
  **ashare.stk_daily**（个股日线）：ts_code, trade_date, open, high, low, close, pre_close, change, pct_chg, vol, amount。
  **ashare.idx_sw_member_all**（申万成分股，point-in-time）：l1_code, l1_name, l2_code, l2_name, l3_code, l3_name,
  ts_code, name, in_date, out_date, is_new；实测 5919 行。
  **ashare.idx_sw_daily**（申万行业指数日线，官方申万宏源指数）：ts_code, trade_date, name, close 等；
  实测 2,397,839 行 / 689 指数 / 2000-01-04→2026-11-27（一级 59 + 二级 238 + 三级 573，idx_sw_classify）。
  series_id 映射：legulegu chartKey sw_ma20_801150.si ↔ ashare idx_sw_daily.ts_code='801150.SI'
  （代码段相同，后缀 .si↔.SI）；行业名以 idx_sw_daily.name / idx_sw_classify 为准。
  legulegu 降为**方法参考**（指标定义/口径学习来源，非数据源，ADR-0007）：原 datahub sw_ma20_*.si 共 31 key
  均 vip_blocked 为历史权限事实，语义双推断（占比 vs 均线值）保留为方法参考，不再爬取核实。
computation: |
  主口径 (a) 行业宽度占比（自算，窗口 20 日）：
  1. 对每个交易日 t，从 ashare.idx_sw_member_all 取行业当日成分：in_date<=t 且（out_date 为空或 out_date>t），
     按 l1_code/l2_code/l3_code 选定行业层级；
  2. 对每只成分股从 ashare.stk_daily 取 close 序列，计算 MA20 = 最近 20 个交易日 close 均值（含当日，不足 20 日的新股剔除并声明）；
  3. 停牌剔除规则（自定义，须声明）：当日无交易记录或 vol=0 的个股视为停牌，从分子分母同时剔除；
  4. 宽度占比 = count(close_t > MA20_t) / 当日有效成分家数 ×100%，按行业逐日输出，标注"自算/窗口20日/成分point-in-time"。
  备选 (b) 行业指数 MA20（自算）：
  5. SELECT ts_code, trade_date, close FROM ashare.idx_sw_daily WHERE ts_code=<行业指数代码>，
     MA20 = close 滚动 20 日均值（含当日），指数点；
  6. 输出附数据日期、口径标签（a 占比% / b 指数点）与停牌/新股剔除规则声明；不声称还原 legulegu 原值。
unit: '%（宽度占比，主口径 a，自算）；备选 b 为指数点（行业指数 MA20，自算）'
sources:
- title: Tushare 申万行业日线行情接口文档（sw_daily，ashare.idx_sw_daily 官方同源；自持 CH 宿主 47.98.53.40 库 ashare 经 ch-ashare-sync 同步）
  url: https://tushare.pro/document/2?doc_id=327
  date: '2026-11-29'
- title: Tushare 申万行业成分构成(分级)接口文档（index_member_all，ashare.idx_sw_member_all 同源，point-in-time 成分）
  url: https://tushare.pro/document/2?doc_id=335
  date: '2026-11-29'
- title: 乐咕乐股网：数据中心 data-hub（方法参考：指标定义/口径学习来源，非数据源，ADR-0007；原 sw_ma20 族 31 key vip_blocked、语义双推断为历史事实）
  url: https://www.legulegu.com/stockdata/data-hub
  date: '2026-11-29'
intended_use: 观察行业层面宽度/均线状态，判断行业趋势参与度（与 in-0049 全市场宽度、in-0056 行业价格组合）；主口径取 (a) 宽度占比（与 in-0049 同构），(b) 备选。
limitations: |
  ADR-0007 自持转向：本族由 blocked_by_permission 转 candidate——自持 ashare 可计算两种口径，
  legulegu 会员墙对申万族形同虚设；legulegu 仅作方法参考，不再爬数据。
  **自算口径**：窗口 20 日、成分按 idx_sw_member_all point-in-time、停牌/新股剔除规则均为自定义并须声明；
  与 legulegu 原值口径可能不同，不声称还原原值，读数必须标注"自算"。
  原语义双推断（占比 vs 均线值）不再需要解锁核实：自持两种都算，主口径 (a) 宽度占比、备选 (b) 指数 MA20，
  但不得把自算值当作 legulegu 原序列的替代读数直接互比。
  与 in-0049 免费 ma20_*（全市场/指数池）池不同（行业 vs 全市场），数值不可直接互比；
  行业分类版本修订断点按 idx_sw_classify 对齐；成分表 is_new/out_date 边界须按 point-in-time 严格执行，避免前视。
created: '2026-11-29'
updated: '2026-11-29'
---

# 申万行业20日均线统计系列（自持可得 ashare 自算：宽度占比/指数MA20，原 datahub sw_ma20 族 31 key）

## 口径说明

- ADR-0007 自持转向：外部站点（legulegu）只作指标方法参考，不再爬数据；本族改由自持 ClickHouse ashare 自算，status 由 blocked_by_permission 转 candidate。
- 原语义双推断（占比 vs 均线值）自持两种均可计算：主口径 (a) 行业宽度占比（与 in-0049 同构），备选 (b) 行业指数 MA20；均为**自算**口径（窗口 20 日、成分 point-in-time），与 legulegu 原值口径可能不同，不声称还原原值。
- 数据事实（brain 2026-11-29 实测）：ashare.idx_sw_member_all 5919 行（l1/l2/l3 分级 + in_date/out_date/is_new）；ashare.idx_sw_daily 2,397,839 行 / 689 指数 / 2000-01-04→2026-11-27（一级 59 + 二级 238 + 三级 573，idx_sw_classify）。
- series_id 映射：legulegu chartKey `sw_ma20_801150.si` ↔ ashare `idx_sw_daily.ts_code='801150.SI'`（代码段相同，后缀 .si↔.SI）；行业名以 idx_sw_daily.name / idx_sw_classify 为准。
- 命名陷阱（方法参考）：key 名 sw_ma20 与 in-0049 的 ma20_*（above-MA 占比）同构但池不同（行业 vs 全市场/指数）；自算主口径取宽度占比即沿用该同构定义。

## 计算步骤

主口径 (a) 行业宽度占比（自算，窗口 20 日）：

1. 对每个交易日 t，从 `ashare.idx_sw_member_all` 取行业当日成分：`in_date<=t` 且（`out_date` 为空或 `out_date>t`），按 l1_code/l2_code/l3_code 选定行业层级；
2. 对每只成分股从 `ashare.stk_daily` 取 close 序列，计算 MA20 = 最近 20 个交易日 close 均值（含当日，不足 20 日的新股剔除并声明）；
3. 停牌剔除规则（自定义，须声明）：当日无交易记录或 vol=0 的个股视为停牌，从分子分母同时剔除；
4. 宽度占比 = count(close_t > MA20_t) / 当日有效成分家数 ×100%，按行业逐日输出，标注"自算/窗口20日/成分point-in-time"。

备选 (b) 行业指数 MA20（自算）：

5. `SELECT ts_code, trade_date, close FROM ashare.idx_sw_daily WHERE ts_code=<行业指数代码>`，MA20 = close 滚动 20 日均值（含当日），指数点；
6. 输出附数据日期、口径标签（a 占比% / b 指数点）与停牌/新股剔除规则声明；不声称还原 legulegu 原值。

## 解读注意

- 宽度占比（主口径 a）：行业宽度极高=行业内普涨过热，极低=冰点；与行业指数点位背离是抱团/宽度恶化线索（参照 in-0049 解读）。
- 指数 MA20（备选 b）：只作趋势参考，均线信号滞后。
- 自算值必须标注"自算/窗口自定义"，不得当作 legulegu 原序列读数引用；与 in-0049 全市场宽度池不同，数值不可直接互比。
- 成分 point-in-time 严格执行（in_date/out_date），避免前视偏差；行业分类版本修订处历史不可比，先按 idx_sw_classify 对齐版本。
