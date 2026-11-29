---
id: in-0034
type: indicator
title: 美国货币与金融条件系列（datahub 联邦基金利率上下限/M1/M2同比/货币基础/NFCI/圣路易斯联储压力指数/投资级OAS/30年抵押贷款利率，12 key）
status: candidate
markets: [us]
asset_classes: [macro, rates, credit]
horizon: 月频统计为主（部分 key 返回混合/不规则密度点），中期流动性与金融条件观察
related: [in-0011]
formula: |
  按 registry name 定义各序列（语义未声明处标注推断）：
  federal_funds_effective_rate = 联邦基金实际利率（description 明示为联邦基金有效利率 EFFR，银行间隔夜借贷联邦基金利率；
  name"实际利率"按 description 推断为 effective rate 译法，非通胀调整后的实际利率）；
  monetary_base_total_yoy = 美国货币基础总量同比(%)（description 仅残句"bogmbase数据代表的是"，完整语义未声明，按 name 推断）；
  us_m2 = 美国 m2(十亿美元)；us_m1 = 美国 m1(十亿美元)；us_m1_yoy = 美国 m1 同比(%)；
  us_m1_yoy_minus_m2_yoy = 美国 m1-m2（name 原值；按 name 与 key 推断为 M1同比−M2同比 剪刀差，站点未声明计算式）；
  chicago_fed_national_financial_conditions_index = 芝加哥联邦储备银行国家金融状况指数（NFCI，description 明示周度更新、
  涵盖货币市场/债务和股票市场等）；
  us_corporate_index_option_adjusted_spread = ice bofa 美国投资级公司指数期权调整利差（description 明示 BAMLCC0A0CM，
  投资级公司债与国债利差）；
  fixed_rate_mortgage_average_yoy = 美国30年期固定利率抵押贷款平均值（同比）（name 带"同比"，description 写水平值
  30-year fixed rate mortgage average，水平/同比口径按 name 推断为同比，待核）。
  b3 补录（2026-11-29，3 key，窗口未实测）：fed_interest_rate_low = 联邦基金基准利率下限（name 原值；FOMC 目标区间下限，通用知识推断，
  与 federal_funds_effective_rate 有效利率不同口径）；financial_stress_index = 圣路易斯联储金融压力指数（name 明示，STLFSI 推断，
  与芝加哥联储 NFCI 不同机构不同口径）；us_m2_yoy = 美国 m2 同比(%)（name 原值；与 us_m2 水平值自算同比可交叉核对）。
data_source: |
  legulegu data-hub 聚合探针端点 POST /api/get-aggregation-data/preview?token=<MD5(当天 YYYY-MM-DD)>，
  须带 X-CSRF-TOKEN 头（取法见 ACCESS.md），body {"requestedDataKeys":[...]}（每批 ≤20 key）；
  响应 xAxis/series/yAxisNames 与 keys 顺序对齐。本族 chartKey（=series_id 原值）共 12 key，
  glob：us_m1*（us_m1、us_m1_yoy、us_m1_yoy_minus_m2_yoy）、us_m2；
  显式：federal_funds_effective_rate、monetary_base_total_yoy、chicago_fed_national_financial_conditions_index、
  us_corporate_index_option_adjusted_spread、fixed_rate_mortgage_average_yoy；
  b3 补录显式 3 key（pass2 精审 free_json，窗口未实测，无 window_facts 记录）：fed_interest_rate_low、
  financial_stress_index、us_m2_yoy。
  频率与窗口以 2026-11-28 preview 审计实测（window_facts.json，与数据表一致）为准，按 key 分组：
  - 1193 点组：federal_funds_effective_rate，1954-07-31→2026-11-30，16.5 点/年 → 混合/不规则密度，不得断言单一频率；
    推断早年稀疏+后段密集或站点统一采样/回填，待核。末端 2026-11-30 晚于审计日 2026-11-28，为未来月末，推断前向填充占位。
  - 9930 点组：chicago_fed_national_financial_conditions_index、us_corporate_index_option_adjusted_spread，
    1952-11-01→2026-04-24，135.1 点/年 → 混合/不规则密度，不得断言单一频率。NFCI 通用知识为周频发布、OAS 日频发布（推断），
    但窗口密度混合，须以实际采样定频。末端 2026-04-24 滞后审计日约 7 个月。
  - 1591 点组：monetary_base_total_yoy、us_m2、us_m1_yoy，1959-01-31→2025-10-01，23.9 点/年 → 混合/不规则密度
    （高于月频 12 点/年），不得断言单一频率；推断早年稀疏+后段密集或站点统一采样/回填，待核。停更/滞后 2025-10。
  - 1592 点组：us_m1、us_m1_yoy_minus_m2_yoy，1959-01-31→2025-10-31，23.9 点/年 → 同上混合密度。停更/滞后 2025-10。
    注意本组比 1591 点组多 1 点且末端晚 30 天（2025-10-31 vs 2025-10-01），组内窗口不完全一致，引用须按 key 记录。
  - 8199 点组：fixed_rate_mortgage_average_yoy，1972-03-31→2026-11-27，150.0 点/年 → 混合/不规则密度，不得断言单一频率；
    推断早年稀疏+后段密集或站点统一采样/回填，待核。末端 2026-11-27 距审计日 1 天。
  异常起点：1952/1954/1959/1972 起点极早，早于部分相应统计实际存在年代（NFCI 1970 年代起发布、ICE BofA OAS 系列 1996 年末起，
  通用知识，推断），推断为站点回填/占位，引用早期段须核实。
  ClickHouse 映射：legulegu.series，datahub 系列 series_id=chartKey 原值（如 us_m1_yoy、federal_funds_effective_rate），
  与产品页端点族的 <endpoint_slug>:<param>:<field> 约定不同（ch-legulegu-sync 管道建设中，仅引用约定）。
computation: |
  1. 按 ACCESS.md 配方取会话 cookie 与 _csrf（GET /stockdata/a-ttm-lyr 取 meta），token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)；
  2. POST preview，requestedDataKeys 按 ≤20 key/批 分批（本族 12 key 一批），限速 ≤1 请求/3 秒；
  3. 解析 xAxis/series，series 与 keys 顺序对齐；restrict=true 表示无权限（本族已审计 free_json）；
  4. 各序列按 chartKey 落库，附窗口起点/末端与频率标签（混合密度/停更/未来月末占位）；
  5. 混合密度窗口先采样核实实际频率（NFCI 周频/OAS 日频为推断）再用于对应粒度分析；
  6. M1-M2 剪刀差若自算，用 us_m1_yoy−us_m2 同比（注意 us_m2 为水平值，须先自算同比），并与 us_m1_yoy_minus_m2_yoy 核对；
  7. 输出附数据日期与末端滞后/停更说明。
unit: "混合：%（联邦基金利率、货币基础/M1 同比、剪刀差、抵押贷款利率同比）；十亿美元（us_m1、us_m2）；指数点（NFCI，量纲站点未声明）；利差（OAS，基点或百分点站点未声明）"
sources:
  - title: 乐咕乐股网：数据中心 data-hub（美国货币与金融条件 12 key（b2 9 key 实测窗口 + b3 pass2 新 3 key 窗口未实测））
    url: https://www.legulegu.com/stockdata/data-hub
    date: 2026-11-29
  - title: 美联储 Federal Reserve（联邦基金实际利率、M1/M2、货币基础原始发布机构；转引，站点未声明转引路径）
    url: https://www.federalreserve.gov/
    date: 2026-11-29
  - title: 芝加哥联储 NFCI（名称明示 chicago fed；转引，站点未声明转引路径）
    url: https://www.chicagofed.org/
    date: 2026-11-29
  - title: 圣路易斯联储金融压力指数 STLFSI（b3 补录 financial_stress_index，名称明示圣路易斯联储；转引，站点未声明转引路径）
    url: https://www.stlouisfed.org/
    date: 2026-11-29
  - title: ICE Data Services（ICE BofA 美国投资级公司债 OAS 原始发布机构，名称明示 ice bofa；转引，站点未声明转引路径）
    url: https://www.ice.com/
    date: 2026-11-29
  - title: Freddie Mac PMMS（30年固定抵押贷款利率常见发布机构，name 未声明发布机构，推断；转引，站点未声明转引路径）
    url: https://www.freddiemac.com/
    date: 2026-11-29
intended_use: 观察美国货币供给（M1/M2/货币基础）与金融条件（联邦基金利率、NFCI、投资级 OAS、30年抵押贷款利率）的松紧变化，供跨市场流动性与风险偏好判断；M1-M2 剪刀差辅助观察资金活化（与 in-0011 中国国债收益率倒数互补）。
limitations: |
  candidate 未验证。preview 窗口非全历史（1193/9930/1591/1592/8199 点五组），不是全量数据。
  末端滞后/停更：货币基础/M2/M1同比 2025-10-01、us_m1/剪刀差 2025-10-31（停更/滞后 2025-10）；
  NFCI/OAS 2026-04-24（滞后约 7 个月）；联邦基金利率末端 2026-11-30 为未来月末占位（推断）；
  抵押贷款利率 2026-11-27 距审计日 1 天。混合密度窗口频率未采样核实，不得断言单一频率。
  1952/1954/1959/1972 早期段疑站点回填/占位，引用须核实。M1/M2 是否季调等口径细节站点未声明；
  剪刀差计算式按 name 推断；联邦基金"实际利率"为 effective 译法（推断），非通胀调整实际利率。
  b3 补录（2026-11-29）：fed_interest_rate_low/financial_stress_index/us_m2_yoy 窗口未实测，停更/滞后以实测为准；
  联邦基金下限（目标区间）与有效利率（EFFR）不同口径；STLFSI（圣路易斯联储）与 NFCI（芝加哥联储）不同机构，不得混用。
  站点免责声明：数据来自第三方自动采集，不保证准确。
created: 2026-11-29
updated: 2026-11-29
---

# 美国货币与金融条件系列（datahub 9 key）

## 口径说明

- 覆盖（glob 机械匹配 registry free_json key）：`us_m1*`（us_m1、us_m1_yoy、us_m1_yoy_minus_m2_yoy）+ `us_m2` + 显式 5 key（federal_funds_effective_rate、monetary_base_total_yoy、chicago_fed_national_financial_conditions_index、us_corporate_index_option_adjusted_spread、fixed_rate_mortgage_average_yoy）+ b3 补录显式 3 key（`fed_interest_rate_low`、`financial_stress_index`、`us_m2_yoy`，pass2 精审 free_json，窗口未实测），共 **12 key**。
- 窗口分组（2026-11-28 preview 审计实测，频率按点数/年推断）：

| 窗口组 | key | points | first→last | 点/年 | 频率推断 |
| --- | --- | --- | --- | --- | --- |
| 1193 点 | federal_funds_effective_rate | 1193 | 1954-07-31→2026-11-30 | 16.5 | 混合/不规则密度，不得断言单一频率；早年稀疏+后段密集或站点统一采样/回填（推断，待核）；末端未来月末占位（推断） |
| 9930 点 | chicago_fed_national_financial_conditions_index、us_corporate_index_option_adjusted_spread | 9930 | 1952-11-01→2026-04-24 | 135.1 | 混合/不规则密度；NFCI 周频/OAS 日频为通用知识推断，须实际采样定频；末端滞后约 7 个月 |
| 1591 点 | monetary_base_total_yoy、us_m2、us_m1_yoy | 1591 | 1959-01-31→2025-10-01 | 23.9 | 混合/不规则密度（高于月频 12 点/年），待核；停更/滞后 2025-10 |
| 1592 点 | us_m1、us_m1_yoy_minus_m2_yoy | 1592 | 1959-01-31→2025-10-31 | 23.9 | 同上混合密度；停更/滞后 2025-10；比 1591 组多 1 点、末端晚 30 天 |
| 8199 点 | fixed_rate_mortgage_average_yoy | 8199 | 1972-03-31→2026-11-27 | 150.0 | 混合/不规则密度，待核；末端距审计日 1 天 |

- b3 补录 3 key 窗口未实测（无 window_facts 记录），不得类比上表五组窗口；联邦基金下限为目标区间下限（推断），与 EFFR 不同；STLFSI 与 NFCI 不同机构。
- 命名陷阱：federal_funds_effective_rate name"实际利率"按 description 推断为 effective rate（有效利率），非通胀调整实际利率；us_m1_yoy_minus_m2_yoy name"美国 m1-m2"按 name/key 推断为 M1同比−M2同比 剪刀差（站点未声明计算式）；monetary_base_total_yoy description 为残句，语义按 name 推断；fixed_rate_mortgage_average_yoy name 带"同比"而 description 写水平值，口径按 name 推断待核。
- 异常起点：1952/1954/1959/1972 起点极早，早于部分相应统计实际存在年代（NFCI 1970 年代起、ICE BofA OAS 1996 年末起，通用知识，推断），推断站点回填/占位，引用早期段须核实。
- ClickHouse 映射：`legulegu.series`，series_id=chartKey 原值（`us_m1_yoy`、`federal_funds_effective_rate`…；datahub 约定，与产品页 `<endpoint_slug>:<param>:<field>` 不同，管道建设中仅引用约定）。

## 计算步骤

1. 按 ACCESS.md 配方建立会话（浏览器 UA GET 页面取 cookie，GET /stockdata/a-ttm-lyr 取 _csrf meta），token=MD5(当天日期，Asia/Shanghai)。
2. POST `/api/get-aggregation-data/preview`，带 X-CSRF-TOKEN 头，9 key 一批（≤20/批），限速 ≤1 请求/3 秒。
3. 按 keys 顺序对齐 series 与 xAxis；restrict=true 表示无权限（本族已审计 free_json）；检查末端日期（停更/滞后/未来月末占位）。
4. 各序列按 chartKey 落库，频率标签随 key 落库；混合密度窗口先采样核实实际频率再用于对应粒度分析。
5. 剪刀差自算须用同比口径（us_m2 为水平值，先自算同比），并与 us_m1_yoy_minus_m2_yoy 核对；输出附 chartKey、区间与数据日期。

## 解读注意

- 方向性：联邦基金利率上行=货币收紧；NFCI 正值=金融条件紧于历史平均、负值=宽松（通用知识，推断）；OAS 走阔=信用风险上升；M1-M2 剪刀差走阔=资金活化；抵押贷款利率上行=购房成本上升。
- 滞后性：货币供给为月度统计且停更/滞后 2025-10，不得外推最新流动性；NFCI/OAS 末端滞后约 7 个月；联邦基金利率末端 2026-11-30 为未来月末占位（推断），不得当最新读数。
- 口径陷阱：1591 与 1592 点组窗口不一致（多 1 点、末端差 30 天），跨 key 比较须先对齐区间；"实际利率"是 effective 译法，勿当通胀调整实际利率；剪刀差计算式未声明，自算须核对。
- 误用：混合密度点不得当日频信号；1952/1954/1959/1972 早期回填段不得用于长周期分位；停更段不得外推。
- 本条目 candidate，引用须标注未验证；preview 窗口不是全历史，长周期分位须另取全量数据。
