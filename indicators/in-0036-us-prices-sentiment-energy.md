---
id: in-0036
type: indicator
title: 美国物价、信心与能源系列（datahub CPI/PPI/通胀率/密歇根信心/WTI/原油ETF波动率，12 key + 1 pending_audit）
status: candidate
markets: [us]
asset_classes: [macro, inflation, energy]
horizon: 月频统计为主（部分 key 返回日频尺度或混合密度点），中期通胀与能源风险观察
related: [in-0034]
formula: |
  按 registry name 定义各序列（语义未声明处标注推断）：
  university_of_michigan_consumer_sentiment = 密歇根消费者信心指数（月度调查综合指数，description 明示）；
  us_ppi_final_demand_aggregation_service = 美国ppi（最终需求 PPI，description 明示 PPIFIS 季调、基期 2009-11=100）；
  us_ppi_final_demand_yoy = 美国ppi（name 与前者相同但 key 带 _yoy，推断为同比口径；与 aggregation 窗口不同，
  口径差异站点未声明，不得混用）；
  ppi_portfolio_management_and_investment_advice = 美国劳工统计局生产者价格指数：投资组合管理和投资建议（BLS PPI 分项，name 明示）；
  us_cpi_yoy_service = 美国cpi同比(%)；
  us_cpi_energy_service = 美国能源cpi（指数水平，description 明示 CPI-U energy）；
  us_cpi_service = 美国cpi（指数水平，CPI-U 全项目，description 明示取自 FRED）；
  wti_service = wti原油价格（期货/现货口径站点未声明，原始源 NYMEX/CME 推断）；
  cboe_grude_oil_etf_volatility_index = cboe 原油 波动率指数（key 拼写 grude 为站点原值，照抄；解读为原油 ETF 波动率指数，名称明示 cboe）。
  b3 补录（2026-11-29，2 key，窗口未实测）：us_ppi = 美国ppi同比(%)（name 原值；与 us_ppi_final_demand_* 两 key 同名不同口径，不得混用）；
  us_inflation_service = 美国年通货膨胀率(%)（name 原值；CPI 同比口径推断，站点未声明计算式）。
  **pending_audit（不计入 free）**：us_cpi_energy_yoy = 美国能源cpi同比(%)，pass2 精审响应形状不符/未核验，
  registry access_status=pending_audit；与 us_cpi_energy_service（能源CPI水平，free）不同 key 不同口径。
data_source: |
  legulegu data-hub 聚合探针端点 POST /api/get-aggregation-data/preview?token=<MD5(当天 YYYY-MM-DD)>，
  须带 X-CSRF-TOKEN 头（取法见 ACCESS.md），body {"requestedDataKeys":[...]}（每批 ≤20 key）；
  响应 xAxis/series/yAxisNames 与 keys 顺序对齐。本族 chartKey（=series_id 原值）共 12 free key + 1 pending_audit key，
  glob：us_cpi_*（机械匹配 4 key：us_cpi_yoy_service、us_cpi_energy_service、us_cpi_service 3 key free_json
  + us_cpi_energy_yoy pending_audit，见下）、us_ppi_*（3 key：b2 2 key + b3 pass2 新 us_ppi_minus_cpi 美国ppi同比−cpi同比差值，窗口未实测）；
  显式：university_of_michigan_consumer_sentiment、ppi_portfolio_management_and_investment_advice、
  wti_service、cboe_grude_oil_etf_volatility_index；
  b3 补录显式 2 key（pass2 精审 free_json，窗口未实测，无 window_facts 记录）：us_ppi、us_inflation_service。
  **pending_audit（不请求、不计入 free）**：us_cpi_energy_yoy（美国能源cpi同比(%)），pass2 精审响应形状不符/未核验，
  registry access_status=pending_audit；us_cpi_* glob 机械匹配含此 key 但权限事实未定，复审通过前不得当 free key 使用。
  频率与窗口以 2026-11-28 preview 审计实测（window_facts.json，与数据表一致）为准，按 key 分组：
  - 9930 点组：university_of_michigan_consumer_sentiment，1952-11-01→2026-04-24，135.1 点/年
    → 混合/不规则密度，不得断言单一频率；密歇根信心为月度调查（description 明示），135.1 点/年远高于月频，
    推断站点统一采样/回填，待核。起点 1952-11-01 与 NFCI/OAS 组相同，疑统一网格，早期段须核实。末端滞后约 7 个月。
  - 1592 点组：us_ppi_final_demand_aggregation_service，1959-01-31→2025-10-31，23.9 点/年
    → 混合/不规则密度，不得断言单一频率；推断早年稀疏+后段密集或站点统一采样/回填，待核。停更/滞后 2025-10。
    起点 1959 异常早（description 明示基期 2009-11=100 的最终需求指数，早期段疑站点回填/占位，推断）。
  - 8199 点组：us_ppi_final_demand_yoy、ppi_portfolio_management_and_investment_advice，1972-03-31→2026-11-27，150.0 点/年
    → 混合/不规则密度，不得断言单一频率；推断站点统一采样/回填，待核。起点 1972 异常早，早期段须核实。末端距审计日 1 天。
  - 2559 点组：us_cpi_yoy_service、wti_service，2017-02-28→2026-11-27，262.6 点/年
    → 日频尺度（≈250 交易日/年）；CPI 月度统计按日频尺度前向填充（推断，须采样核实）；WTI 为日频交易价格（推断）。
  - 4941 点组：us_cpi_energy_service、us_cpi_service、cboe_grude_oil_etf_volatility_index，2007-05-31→2026-10-14，255.0 点/年
    → 日频尺度；CPI 月度统计前向填充（推断，须采样核实）；波动率指数日频（推断）。末端 2026-10-14 滞后审计日约 6 周。
  命名陷阱：us_ppi_final_demand_aggregation_service 与 us_ppi_final_demand_yoy 同名"美国ppi"但窗口不同（1592 vs 8199），
  口径差异站点未声明，不得混用。cboe_grude_oil_etf_volatility_index 拼写 grude 为站点原值，照抄 key，解读写原油。
  ClickHouse 映射：legulegu.series，datahub 系列 series_id=chartKey 原值（如 us_cpi_yoy_service、cboe_grude_oil_etf_volatility_index），
  与产品页端点族的 <endpoint_slug>:<param>:<field> 约定不同（ch-legulegu-sync 管道建设中，仅引用约定）。
computation: |
  1. 按 ACCESS.md 配方取会话 cookie 与 _csrf（GET /stockdata/a-ttm-lyr 取 meta），token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)；
  2. POST preview，requestedDataKeys 按 ≤20 key/批 分批（本族 12 free key 一批；pending_audit 的 us_cpi_energy_yoy 不请求），限速 ≤1 请求/3 秒；
  3. 解析 xAxis/series，series 与 keys 顺序对齐；restrict=true 表示无权限（本族已审计 free_json）；
  4. 各序列按 chartKey 落库，附窗口起点/末端与频率标签（日频尺度前向填充待核/混合密度/停更）；
  5. 日频尺度点先采样核实是否月度前向填充再用于日度分析；混合密度窗口先采样定频；
  6. 同名 PPI 两 key 分别落库、分别标注口径（aggregation 水平/季调 vs yoy 同比推断），不得合并；
  7. 输出附数据日期与末端滞后/停更说明。
unit: "混合：%（us_cpi_yoy_service）；指数点（CPI/能源CPI/PPI/密歇根信心/波动率指数，基期站点未声明，除 PPIFIS 2009-11=100）；WTI 价格单位站点未声明（惯例美元/桶，推断）"
sources:
  - title: 乐咕乐股网：数据中心 data-hub（美国物价信心能源 12 free key（b2 9 + us_ppi_* glob 计数核对 us_ppi_minus_cpi 1 + b3 pass2 新 2，新 key 窗口未实测）+ us_cpi_energy_yoy pending_audit）
    url: https://www.legulegu.com/stockdata/data-hub
    date: 2026-11-29
  - title: 美国劳工统计局 BLS（CPI/PPI 原始发布机构；转引，站点未声明转引路径，部分 description 明示取自 FRED）
    url: https://www.bls.gov/
    date: 2026-11-29
  - title: 密歇根大学消费者信心（名称明示 university of michigan；转引，站点未声明转引路径）
    url: http://www.sca.isr.umich.edu/
    date: 2026-11-29
  - title: CBOE（原油 ETF 波动率指数，名称明示 cboe；转引，站点未声明转引路径）
    url: https://www.cboe.com/
    date: 2026-11-29
  - title: NYMEX/CME（WTI 原油期货原始源，期货/现货口径站点未声明，推断；转引，站点未声明转引路径）
    url: https://www.cmegroup.com/
    date: 2026-11-29
intended_use: 美国通胀（CPI/PPI 及能源分项）、消费者信心与能源价格/波动率的联合观察，供通胀交易、能源风险与风险偏好判断（与 in-0034 货币金融条件互补）。
limitations: |
  candidate 未验证。preview 窗口非全历史（1592/2559/4941/8199/9930 点五组），不是全量数据。
  末端滞后/停更：us_ppi_final_demand_aggregation_service 2025-10-31（停更/滞后 2025-10）；
  密歇根信心 2026-04-24（滞后约 7 个月）；CPI水平/能源CPI/原油波动率 2026-10-14（滞后约 6 周）。
  同名 PPI 两 key（aggregation 1592 点 vs yoy 8199 点）口径差异站点未声明，不得混用。
  日频尺度点是否月度前向填充未采样核实；混合密度窗口频率未定。1952/1959/1972 早期段疑站点回填/占位，引用须核实。
  WTI 期货/现货口径站点未声明；CPI/PPI 基期与季调细节站点未声明（除 PPIFIS 2009-11=100）。
  b3 补录（2026-11-29）：us_ppi/us_inflation_service/us_ppi_minus_cpi 窗口未实测，停更/滞后以实测为准；
  us_ppi 与同名 PPI 两 key（aggregation/yoy）口径差异未声明，不得混用；us_inflation_service 计算式未声明（CPI 同比推断）。
  **us_cpi_energy_yoy 为 pending_audit**（响应形状不符/未核验），不是 free 也不是 vip 结论，复审前不得引用。
  站点免责声明：数据来自第三方自动采集，不保证准确。
created: 2026-11-29
updated: 2026-11-29
---

# 美国物价、信心与能源系列（datahub 9 key）

## 口径说明

- 覆盖（glob 机械匹配 registry free_json key）：`us_cpi_*`（机械匹配 4 key，其中 3 key free_json：us_cpi_yoy_service、us_cpi_energy_service、us_cpi_service；**us_cpi_energy_yoy 为 pending_audit**，响应形状不符/未核验，不计入 free）+ `us_ppi_*`（3 key，b3 新增 us_ppi_minus_cpi 窗口未实测）+ 显式 4 key（university_of_michigan_consumer_sentiment、ppi_portfolio_management_and_investment_advice、wti_service、cboe_grude_oil_etf_volatility_index）+ b3 补录显式 2 key（`us_ppi`、`us_inflation_service`，窗口未实测），共 **12 free key + 1 pending_audit**。
- 窗口分组（2026-11-28 preview 审计实测，频率按点数/年推断）：

| 窗口组 | key | points | first→last | 点/年 | 频率推断 |
| --- | --- | --- | --- | --- | --- |
| 9930 点 | university_of_michigan_consumer_sentiment | 9930 | 1952-11-01→2026-04-24 | 135.1 | 混合/不规则密度；月度调查远高于月频密度，疑站点统一采样/回填，待核；末端滞后约 7 个月 |
| 1592 点 | us_ppi_final_demand_aggregation_service | 1592 | 1959-01-31→2025-10-31 | 23.9 | 混合/不规则密度，待核；停更/滞后 2025-10；起点 1959 疑回填 |
| 8199 点 | us_ppi_final_demand_yoy、ppi_portfolio_management_and_investment_advice | 8199 | 1972-03-31→2026-11-27 | 150.0 | 混合/不规则密度，待核；起点 1972 疑回填；末端距审计日 1 天 |
| 2559 点 | us_cpi_yoy_service、wti_service | 2559 | 2017-02-28→2026-11-27 | 262.6 | 日频尺度；CPI 月度统计前向填充（推断，须采样核实）；WTI 日频交易价格（推断） |
| 4941 点 | us_cpi_energy_service、us_cpi_service、cboe_grude_oil_etf_volatility_index | 4941 | 2007-05-31→2026-10-14 | 255.0 | 日频尺度；CPI 月度统计前向填充（推断）；波动率指数日频（推断）；末端滞后约 6 周 |

- b3 补录 3 key（us_ppi、us_inflation_service、us_ppi_minus_cpi）窗口未实测（无 window_facts 记录），不得类比上表五组窗口；us_ppi 与同名 PPI 两 key 不得混用；us_cpi_energy_yoy（pending）与 us_cpi_energy_service（free 水平值）不同 key 不同口径。
- 命名陷阱：us_ppi_final_demand_aggregation_service 与 us_ppi_final_demand_yoy 同名"美国ppi"但窗口不同（1592 vs 8199），口径差异站点未声明，不得混用；cboe_grude_oil_etf_volatility_index 拼写 grude 为站点原值，照抄 key，解读写原油；ppi_portfolio_management_and_investment_advice name 明示 BLS PPI 投资组合管理分项（金融服务价格，非商品通胀）。
- 异常起点：1952/1959/1972 起点极早，早于部分相应统计实际存在年代（最终需求 PPI 基期 2009-11，description 明示），推断站点回填/占位，引用早期段须核实。
- ClickHouse 映射：`legulegu.series`，series_id=chartKey 原值（`us_cpi_yoy_service`、`cboe_grude_oil_etf_volatility_index`…；datahub 约定，与产品页 `<endpoint_slug>:<param>:<field>` 不同，管道建设中仅引用约定）。

## 计算步骤

1. 按 ACCESS.md 配方建立会话（浏览器 UA GET 页面取 cookie，GET /stockdata/a-ttm-lyr 取 _csrf meta），token=MD5(当天日期，Asia/Shanghai)。
2. POST `/api/get-aggregation-data/preview`，带 X-CSRF-TOKEN 头，9 key 一批（≤20/批），限速 ≤1 请求/3 秒。
3. 按 keys 顺序对齐 series 与 xAxis；restrict=true 表示无权限（本族已审计 free_json）；检查末端日期（停更/滞后）。
4. 各序列按 chartKey 落库，频率标签随 key 落库；日频尺度点先采样核实是否月度前向填充再用于日度分析；混合密度窗口先采样定频。
5. 同名 PPI 两 key 分别落库、分别标注口径（aggregation 水平/季调 vs yoy 同比推断），不得合并；输出附 chartKey、区间与数据日期。

## 解读注意

- 方向性：CPI/PPI 同比上行=通胀压力；能源 CPI 与 WTI 共线（能源价格传导）；密歇根信心为调查软数据，领先/滞后性随阶段变化；波动率指数上升=能源价格不确定性上升（高波动≠方向）。
- 滞后性：PPI aggregation 停更/滞后 2025-10，不得外推最新通胀；密歇根信心滞后约 7 个月；CPI水平/能源CPI/原油波动率滞后约 6 周。
- 口径陷阱：同名 PPI 两 key 窗口/口径不同，不得混用或拼接；PPI 投资组合管理分项是金融服务价格，与商品通胀不同；WTI 期货/现货口径未声明，跨源比较须核实。
- 误用：CPI 日频尺度点若为月度前向填充，日度"变化"多为填充伪影，不得当日度信号；1952/1959/1972 早期回填段不得用于长周期分位；停更段不得外推。
- 本条目 candidate，引用须标注未验证；preview 窗口不是全历史，长周期分位须另取全量数据。
