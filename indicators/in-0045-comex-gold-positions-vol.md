---
id: in-0045
type: indicator
title: COMEX 黄金期货持仓结构与黄金 ETF 波动率指数（datahub 净多头/持仓量/CBOE 波动率族，5 key）
status: candidate
markets: [us]
asset_classes: [commodity]
horizon: 周频发布（窗口日频尺度点），中期情绪与仓位观察
related: [in-0022, in-0044]
formula: |
  money_manager_net_long = COMEX 黄金期货基金经理持有的净多头头寸（对应 CFTC managed money 口径，推断）；
  total_net_long = COMEX 黄金期货总净多头头寸；other_net_long = 除基金经理持有外其他净多头头寸。
  净多头 = 多头头寸 − 空头头寸（推断，站点未随接口声明计算式）；total ≈ manager + other（推断，待采样核实）。
  gold_open_interest_volume = 全球黄金期货持仓量（name 称"全球"，统计范围未声明）。
  cboe_gold_etf_volatility_index = CBOE 黄金 ETF 波动率指数（name 明示 cboe）。
data_source: |
  legulegu data-hub 聚合探针端点 POST /api/get-aggregation-data/preview?token=<MD5(当天 YYYY-MM-DD)>，
  须带 X-CSRF-TOKEN 头（取法见 ACCESS.md），body {"requestedDataKeys":[...]}（每批 ≤20 key）；
  响应 xAxis/series/yAxisNames 与 keys 顺序对齐。本族 chartKey（=series_id 原值）共 5 key：
  money_manager_net_long、total_net_long、other_net_long、gold_open_interest_volume、cboe_gold_etf_volatility_index。
  频率与窗口以 window_facts.json（2026-11-28 preview 审计实测）为准，按 key 分组：
  - 日频尺度（260.7 点/年）：money_manager_net_long 1925 点 2019-04-30→2026-09-17。
  - 日频尺度（261.2 点/年）：other_net_long 3616 点 2012-12-04→2026-10-09。
  - 日频尺度（255.0 点/年）：total_net_long、gold_open_interest_volume、cboe_gold_etf_volatility_index
    各 14925 点 1968-04-01→2026-10-14。
  持仓本体为周频发布：description 明示 CFTC 每周发布交易商承诺（COT）报告（每周五发布为通用知识标注推断），
  窗口却为日频尺度 → 推断为周频值的前向填充，须采样核实，不得直接当日度变化使用。
  14925 点组 1968-04-01 起点早于 COMEX 黄金期货上市（1974 年，通用知识标注推断），早期段为回填/占位推断，
  引用须核实；与 b1 in-0022 金银比 1968 起点同源异常。cboe 黄金 ETF 波动率指数同组 1968 起点同样可疑
  （黄金 ETF 及其波动率指数为更晚年代产物，通用知识标注推断）。
  末端均滞后审计日 2026-11-28（2026-09-17 / 2026-10-09 / 2026-10-14 三组）。
  markets 标签说明：指标本体为国际贵金属期货/指数，schema 闭集内取 us 标签（沿 b1 in-0022 约定），非美股专属指标。
  ClickHouse 映射：legulegu.series，datahub 系列 series_id=chartKey 原值（如 money_manager_net_long、total_net_long），
  与产品页端点族的 <endpoint_slug>:<param>:<field> 约定不同（ch-legulegu-sync 管道并行建设中，仅引用约定）。
computation: |
  1. 按 ACCESS.md 配方取会话 cookie 与 _csrf（GET /stockdata/a-ttm-lyr 取 meta），token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)；
  2. POST preview，requestedDataKeys 按 ≤20 key/批 分批（本族 5 key 一批即可），限速 ≤1 请求/3 秒；
  3. 解析 xAxis/series，series 与 keys 顺序对齐；restrict=true 表示无权限（本族 5 key 已审计 free_json）；
  4. 按 key 落库，附 chartKey、窗口起点/末端与频率标签（周频发布/日频尺度前向填充待核）；
  5. 采样核实日频尺度点是否周频前向填充（相邻点重复模式）；核实前日度"变化"不作为信号；
  6. 14925 点组 1968 早期段（COMEX 黄金期货 1974 年上市前）核实前不引用；total ≈ manager + other 恒等式采样验证；
  7. 净多头分位/环比自算（窗口注明，周频对齐）；输出附数据日期与末端滞后说明。
unit: "净多头头寸/持仓量单位未声明（CFTC 惯例为期货合约张数，通用知识标注推断）；cboe_gold_etf_volatility_index 为指数点（推断）"
sources:
  - title: 乐咕乐股网：数据中心 data-hub（净多头/持仓量/CBOE 波动率族 5 key，2026-11-28 逐 key preview 权限审计 free_json）
    url: https://www.legulegu.com/stockdata/data-hub
    date: 2026-11-29
  - title: CFTC 美国商品期货交易委员会（COMEX 黄金期货持仓报告，description 明示每周 COT 报告；基金经理净多头对应 managed money 口径为推断；转引，站点未声明转引路径）
    url: https://www.cftc.gov/
    date: 2026-11-29
  - title: CBOE 芝加哥期权交易所（黄金 ETF 波动率指数，名称明示 cboe；转引，站点未声明转引路径）
    url: https://www.cboe.com/
    date: 2026-11-29
  - title: 乐咕乐股网：data-hub（全球黄金期货持仓量，name 称"全球"，统计范围未声明，无单一原始机构可标注）
    url: https://www.legulegu.com/stockdata/data-hub
    date: 2026-11-29
intended_use: COMEX 黄金期货投资者仓位结构（基金经理/其他/总净多头）与黄金 ETF 波动率的情绪观察，供贵金属看涨/看跌情绪与避险强度判断；与 in-0022 金银比、in-0044 价格水平互补。
limitations: |
  candidate 未验证。持仓本体周频发布（CFTC COT），窗口日频尺度点推断为前向填充，未采样核实；
  preview 窗口因 key 而异（1925/3616/14925 点三组），不是全历史；末端滞后审计日 2026-11-28
  （money_manager 至 2026-09-17，other 至 2026-10-09，total/持仓量/波动率至 2026-10-14）。
  14925 点组 1968 起点早于 COMEX 黄金期货上市（1974 年，推断），早期段为回填/占位推断，与 in-0022 同源异常；
  净多头计算式与单位未声明（合约张数为推断）；"全球黄金期货持仓量"统计范围未声明，不可默认等于 COMEX 持仓量。
  markets 闭集限制下取 us 标签，实际为全球宏观指标。站点免责声明：数据来自第三方自动采集，不保证准确。
created: 2026-11-29
updated: 2026-11-29
---

# COMEX 黄金期货持仓结构与黄金 ETF 波动率指数（datahub 净多头/持仓量/CBOE 波动率族）

## 口径说明

- 显式 key 清单（机械匹配 registry free_json，共 **5 key**）：`money_manager_net_long`、`total_net_long`、`other_net_long`、`gold_open_interest_volume`、`cboe_gold_etf_volatility_index`。
- name 对照（registry 原值）：money_manager_net_long=comex黄金期货基金经理持有的净多头头寸、total_net_long=comex黄金期货总净多头头寸、other_net_long=comex黄金期货除基金经理持有外其他净多头头寸、gold_open_interest_volume=全球黄金期货持仓量、cboe_gold_etf_volatility_index=cboe 黄金etf 波动率指数。
- 窗口分组（window_facts.json 实测，频率按点数/年推断）：

| 窗口组 | key | points | first→last | 点/年 | 频率推断 |
| --- | --- | --- | --- | --- | --- |
| 日频尺度 A | money_manager_net_long | 1925 | 2019-04-30→2026-09-17 | 260.7 | 周频发布（CFTC COT），日频尺度点推断前向填充，待核 |
| 日频尺度 B | other_net_long | 3616 | 2012-12-04→2026-10-09 | 261.2 | 同上推断 |
| 日频尺度 C | total_net_long、gold_open_interest_volume、cboe_gold_etf_volatility_index | 14925 | 1968-04-01→2026-10-14 | 255.0 | 日频尺度；1968 起点异常，见下 |

- 口径与命名陷阱：
  - 净多头 = 多头 − 空头（推断）；基金经理净多头对应 CFTC managed money 口径（推断，名称明示 comex，CFTC 持仓报告为通用知识标注）；total ≈ manager + other 为推断恒等式，待采样核实。
  - description 明示 CFTC 每周发布 COT 报告（每周五发布为通用知识标注推断），但三组窗口均为日频尺度 → 前向填充推断待核，日度"变化"多为填充伪影。
  - **14925 点组 1968-04-01 起点早于 COMEX 黄金期货上市（1974 年，通用知识标注推断）**，早期段为回填/占位推断，引用须核实；与 b1 in-0022 金银比 1968 起点同源异常。cboe 黄金 ETF 波动率指数落在同组，1968 起点同样可疑（黄金 ETF 为更晚年代产物，通用知识标注推断）。
  - gold_open_interest_volume 的 name 称"全球"，统计范围未声明，不可默认等于 COMEX 单一交易所持仓量。
  - 单位未声明：净多头/持仓量按 CFTC 惯例推断为合约张数；波动率指数为指数点（推断）。
- 与 in-0022/in-0044 的关系：in-0022 金银比（比值）、in-0044 价格水平与本地溢价、本条目持仓结构与波动率情绪，三者互补；本条目不重复编制金银比或价格序列。
- ClickHouse 映射：`legulegu.series`，series_id=chartKey 原值（`money_manager_net_long`、`total_net_long`…；datahub 约定，与产品页 `<endpoint_slug>:<param>:<field>` 约定不同，管道建设中仅引用约定）。

## 计算步骤

1. 按 ACCESS.md 配方建立会话（浏览器 UA GET 页面取 cookie，GET /stockdata/a-ttm-lyr 取 _csrf meta），token=MD5(当天日期，Asia/Shanghai)。
2. POST `/api/get-aggregation-data/preview`，带 X-CSRF-TOKEN 头，5 key 一批（≤20/批），限速 ≤1 请求/3 秒。
3. 按 keys 顺序对齐 series 与 xAxis；restrict=true 即无权限（本族已审计 free_json）；检查末端日期（三组均滞后审计日 2026-11-28）。
4. 按 key 落库并附窗口/频率标签（周频发布/日频尺度前向填充待核）。
5. 采样核实前向填充（相邻点重复模式）与 total ≈ manager + other 恒等式；1968 早期段（1974 上市前）核实前不引用。
6. 净多头环比/滚动分位自算（按周频对齐，窗口注明）；输出附 chartKey、区间、数据日期与末端滞后说明。

## 解读注意

- 净多头抬升 = 看涨情绪浓、净多头回落 = 看跌情绪浓（description 原值：空头仓位反映看跌情绪，多头仓位反映看涨情绪）；持仓是情绪指标，极端仓位常与价格拐点相邻但时点不可预测，不构成单独买卖依据。
- 黄金 ETF 波动率指数走高 = 避险情绪升温（解读标注）；与净多头同向抬升时情绪拥挤，反向时注意分歧。
- 周频发布对短期择时滞后；日频尺度点若为前向填充，日度"变化"多为填充伪影，不得当日度信号。
- 1968 早期段为回填/占位推断（COMEX 黄金期货 1974 年才上市），未核实前不得进入长历史分位；"全历史"统计须注明分段。
- "全球黄金期货持仓量"统计范围未声明，与 COMEX 净多头不可直接加总或比较。
- 三组窗口起点不同（2019/2012/1968），跨 key 比较须先对齐区间；末端滞后约 1.5–2.5 个月，不得当作最新仓位。
- 本条目 candidate，引用须标注未验证；preview 窗口不是全历史，长周期分位须另取全量数据。
