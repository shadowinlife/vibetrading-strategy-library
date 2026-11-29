---
id: in-0035
type: indicator
title: 美国就业、生产与零售系列（datahub 非农/职位空缺/失业率/耐用品订单/库存销售比/零售/GDP/萨姆法则/重卡/鸡蛋价格，22 key + 1 pending_audit）
status: candidate
markets: [us]
asset_classes: [macro, employment, retail]
horizon: 月频统计为主（部分 key 返回日频尺度或混合密度点），中期经济周期与库存周期观察
related: [in-0034]
formula: |
  按 registry name 定义各序列（语义未声明处标注推断）：
  job_openings_total_nonfarm = 职位空缺：非农总量（同比）(%)（JOLTS 口径，description 明示月末未填补职位）；
  all_employees_oil_and_gas_extraction = 所有员工: 石油和天然气开采（同比）(%)；
  motor_vehicle_retail_sales_heavy_weight_trucks_service = 美国重型卡车零售量同比(%)（description 写百万辆水平值，
  name 为同比，口径按 name 推断，待核）；
  retailers_inventories_to_sales_ratio = 美国零售: 库存销售比（比率）；
  total_business_inventories_to_sales_ratio = 美国总商业: 库存销售比（比率）；
  manufacturers_new_orders_primary_metals_aggregation = 美国制造商新订单：初级金属 同比(%)；
  manufacturers_new_orders_computers_and_electronic_products_yoy = 美国制造商的新订单：电脑和电子产品 同比(%)；
  manufacturers_total_inventories_computers_and_electronic_products_yoy = 美国制造商库存：电脑和电子产品 同比(%)；
  average_price_eggs_grade_a = 美国a级鸡蛋平均价格（同比）（description 明示 BLS 每打大型A级鸡蛋城市平均消费价格，
  name 带同比，水平/同比口径按 name 推断，待核）；
  us_durables_yoy_service = 美国制造商的新订单：耐用品 同比(%)；
  us_unemployment_service = 美国失业率（%，失业人数占劳动力百分比，description 明示）；
  us_non_farm_payroll_service = 美国非农总数(单位:千人)（水平值）；
  us_durables_service = 美国耐用品新订单(单位:百万美元)（水平值，description 明示 Census 取自 FRED UDMNO）；
  us_gdp_service = 美国季度实际gdp(单位:十亿美元)（季频统计，水平值，description 明示 BEA 取自 FRED）；
  us_retail_sales_service = 美国零售贸易数据(单位:百万美元)（水平值，description 明示 Census 高级零售销售 RSXFSN 取自 FRED）。
  b3 补录（2026-11-29，6 key，窗口未实测）：us_non_farm_payroll_yoy_service = 美国非农总数同比(%)；
  us_retail_sales_yoy_service = 美国零售贸易数据同比(%)；us_unemployment_rate_sam_rule = 萨姆法则(衰退指标)
  （name 原值；失业率 3 月移动平均相对前 12 个月低点的上升幅度，通用知识推断，阈值 0.5pp 为 Sahm 原始定义推断）；
  us_gdp_yoy_service = 美国季度实际gdp同比(%)；us_gdp_per_capita_service = 美国的季度人均实际gdp(单位:十亿美元)；
  us_gdp_per_capita_yoy_service = 美国的季度人均实际gdp(%)。
  **pending_audit（不计入 free）**：us_unemployment_yoy_service = 美国失业率同比(%)（description 明示 BLS 取自 FRED），
  pass2 精审响应形状不符/未核验，registry access_status=pending_audit，权限与窗口事实未定。
data_source: |
  legulegu data-hub 聚合探针端点 POST /api/get-aggregation-data/preview?token=<MD5(当天 YYYY-MM-DD)>，
  须带 X-CSRF-TOKEN 头（取法见 ACCESS.md），body {"requestedDataKeys":[...]}（每批 ≤20 key）；
  响应 xAxis/series/yAxisNames 与 keys 顺序对齐。本族 chartKey（=series_id 原值）共 22 free key + 1 pending_audit key，
  glob：manufacturers_*（4 key：b2 3 key + b3 pass2 新 manufacturers_new_orders_total_manufacturing_yoy 美国制造商新订单总制造业同比，窗口未实测）、
  us_durables_*（2 key）；
  显式：job_openings_total_nonfarm、all_employees_oil_and_gas_extraction、
  motor_vehicle_retail_sales_heavy_weight_trucks_service、retailers_inventories_to_sales_ratio、
  total_business_inventories_to_sales_ratio、average_price_eggs_grade_a、us_unemployment_service、
  us_non_farm_payroll_service、us_gdp_service、us_retail_sales_service；
  b3 补录显式 6 key（pass2 精审 free_json，窗口未实测，无 window_facts 记录）：us_non_farm_payroll_yoy_service、
  us_retail_sales_yoy_service、us_unemployment_rate_sam_rule、us_gdp_yoy_service、us_gdp_per_capita_service、
  us_gdp_per_capita_yoy_service。
  **pending_audit（不请求、不计入 free）**：us_unemployment_yoy_service（美国失业率同比(%)），pass2 精审响应形状不符/未核验，
  registry access_status=pending_audit，权限与窗口事实未定，复审通过前不得当 free key 使用。
  频率与窗口以 2026-11-28 preview 审计实测（window_facts.json，与数据表一致）为准，按 key 分组：
  - 1592 点组：job_openings_total_nonfarm、all_employees_oil_and_gas_extraction，1959-01-31→2025-10-31，23.9 点/年
    → 混合/不规则密度，不得断言单一频率；推断早年稀疏+后段密集或站点统一采样/回填，待核。停更/滞后 2025-10。
    起点 1959 异常：JOLTS 职位空缺调查 2000-12 才开始（通用知识，推断），早期段疑站点回填/占位。
  - 1591 点组：retailers_inventories_to_sales_ratio、total_business_inventories_to_sales_ratio，
    1959-01-31→2025-10-01，23.9 点/年 → 同上混合密度。停更/滞后 2025-10。
  - 9930 点组：motor_vehicle_retail_sales_heavy_weight_trucks_service、manufacturers_new_orders_primary_metals_aggregation，
    1952-11-01→2026-04-24，135.1 点/年 → 混合/不规则密度，不得断言单一频率；推断站点统一采样/回填，待核。
    起点 1952 异常早（重卡零售/初级金属订单统计不可能始于 1952，推断回填/占位）。末端滞后约 7 个月。
  - 8199 点组：manufacturers_new_orders_computers_and_electronic_products_yoy、
    manufacturers_total_inventories_computers_and_electronic_products_yoy、average_price_eggs_grade_a，
    1972-03-31→2026-11-27，150.0 点/年 → 混合/不规则密度，不得断言单一频率；推断站点统一采样/回填，待核。
    起点 1972 异常早（电脑电子产品订单统计不可能始于 1972-03，推断回填/占位）。末端距审计日 1 天。
  - 2559 点组：us_durables_yoy_service、us_unemployment_service，2017-02-28→2026-11-27，262.6 点/年
    → 日频尺度（≈250 交易日/年）；月度统计按日频尺度前向填充（推断，须采样核实）。
  - 4941 点组：us_non_farm_payroll_service、us_durables_service，2007-05-31→2026-10-14，255.0 点/年
    → 日频尺度；月度统计前向填充（推断，须采样核实）。末端 2026-10-14 滞后审计日约 6 周。
  - 112 点组：us_gdp_service、us_retail_sales_service，2016-04-30→2025-07-31，12.1 点/年
    → 月频/季频尺度（GDP 季频统计、零售月频统计，12.1 点/年≈月频采样）。停更/滞后 2025-07。
  ClickHouse 映射：legulegu.series，datahub 系列 series_id=chartKey 原值（如 us_gdp_service、job_openings_total_nonfarm），
  与产品页端点族的 <endpoint_slug>:<param>:<field> 约定不同（ch-legulegu-sync 管道建设中，仅引用约定）。
computation: |
  1. 按 ACCESS.md 配方取会话 cookie 与 _csrf（GET /stockdata/a-ttm-lyr 取 meta），token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)；
  2. POST preview，requestedDataKeys 按 ≤20 key/批 分批（本族 22 free key 一批；pending_audit 的 us_unemployment_yoy_service 不请求），限速 ≤1 请求/3 秒；
  3. 解析 xAxis/series，series 与 keys 顺序对齐；restrict=true 表示无权限（本族已审计 free_json）；
  4. 各序列按 chartKey 落库，附窗口起点/末端与频率标签（日频尺度前向填充待核/混合密度/停更）；
  5. 日频尺度点先采样核实是否月度前向填充再用于日度分析；混合密度窗口先采样定频；
  6. 库存销售比、同比序列直接取站点值；水平值（非农/耐用品/GDP/零售）若自算同比须注明窗口与季调口径未声明；
  7. 输出附数据日期与末端滞后/停更说明。
unit: "混合：%（同比/失业率）；比率（库存销售比，无量纲）；千人（us_non_farm_payroll_service）；百万美元（us_durables_service、us_retail_sales_service）；十亿美元（us_gdp_service）"
sources:
  - title: 乐咕乐股网：数据中心 data-hub（美国就业生产零售 22 free key（b2 15 + manufacturers glob 计数核对 1 + b3 pass2 新 6，新 key 窗口未实测）+ us_unemployment_yoy_service pending_audit）
    url: https://www.legulegu.com/stockdata/data-hub
    date: 2026-11-29
  - title: 美国劳工统计局 BLS（非农/失业率/职位空缺 JOLTS/鸡蛋均价原始发布机构；转引，站点未声明转引路径，部分 description 明示取自 FRED）
    url: https://www.bls.gov/
    date: 2026-11-29
  - title: 美国人口普查局 Census（制造商订单/库存、零售原始发布机构；转引，站点未声明转引路径）
    url: https://www.census.gov/
    date: 2026-11-29
  - title: 美国经济分析局 BEA（GDP 原始发布机构；转引，站点未声明转引路径）
    url: https://www.bea.gov/
    date: 2026-11-29
intended_use: 美国就业（非农/失业率/职位空缺）、生产（耐用品/初级金属/电脑电子订单、重卡）与需求（零售/GDP/库存销售比）的周期观察，供库存周期与衰退/复苏判断；鸡蛋价格作为食品通胀微观佐证（与 in-0034 货币金融条件互补）。
limitations: |
  candidate 未验证。preview 窗口非全历史（112/1591/1592/2559/4941/8199/9930 点七组），不是全量数据。
  末端滞后/停更：us_gdp_service/us_retail_sales_service 2025-07-31（停更/滞后 2025-07）；
  职位空缺/油气就业 2025-10-31、库存销售比 2025-10-01（停更/滞后 2025-10）；
  重卡/初级金属 2026-04-24（滞后约 7 个月）；非农/耐用品水平 2026-10-14（滞后约 6 周）。
  日频尺度点是否月度前向填充未采样核实；混合密度窗口频率未定。1952/1959/1972 早期段疑站点回填/占位
  （JOLTS 2000-12 才开始），引用须核实。GDP 为季频统计混在月频尺度窗口；重卡/鸡蛋 name 同比与 description 水平值口径不一致（待核）；
  库存销售比是库存周期指标非需求水平。
  b3 补录（2026-11-29）：6 新 free key 与 manufacturers_new_orders_total_manufacturing_yoy 窗口未实测，停更/滞后以实测为准；
  萨姆法则阈值为通用知识推断（站点未声明）；GDP 同比/人均 GDP 与 us_gdp_service 水平值口径不同须注明。
  **us_unemployment_yoy_service 为 pending_audit**（响应形状不符/未核验），不是 free 也不是 vip 结论，复审前不得引用。
  站点免责声明：数据来自第三方自动采集，不保证准确。
created: 2026-11-29
updated: 2026-11-29
---

# 美国就业、生产与零售系列（datahub 15 key）

## 口径说明

- 覆盖（glob 机械匹配 registry free_json key）：`manufacturers_*`（4 key，b3 新增 manufacturers_new_orders_total_manufacturing_yoy 窗口未实测）+ `us_durables_*`（2 key）+ 显式 10 key（job_openings_total_nonfarm、all_employees_oil_and_gas_extraction、motor_vehicle_retail_sales_heavy_weight_trucks_service、retailers_inventories_to_sales_ratio、total_business_inventories_to_sales_ratio、average_price_eggs_grade_a、us_unemployment_service、us_non_farm_payroll_service、us_gdp_service、us_retail_sales_service）+ b3 补录显式 6 key（`us_non_farm_payroll_yoy_service`、`us_retail_sales_yoy_service`、`us_unemployment_rate_sam_rule`、`us_gdp_yoy_service`、`us_gdp_per_capita_service`、`us_gdp_per_capita_yoy_service`，窗口未实测），共 **22 free key**；另 **us_unemployment_yoy_service 为 pending_audit**（响应形状不符/未核验，不计入 free，复审前不请求）。
- 窗口分组（2026-11-28 preview 审计实测，频率按点数/年推断）：

| 窗口组 | key | points | first→last | 点/年 | 频率推断 |
| --- | --- | --- | --- | --- | --- |
| 1592 点 | job_openings_total_nonfarm、all_employees_oil_and_gas_extraction | 1592 | 1959-01-31→2025-10-31 | 23.9 | 混合/不规则密度，待核；停更/滞后 2025-10；JOLTS 2000-12 才开始，早期段疑回填 |
| 1591 点 | retailers_inventories_to_sales_ratio、total_business_inventories_to_sales_ratio | 1591 | 1959-01-31→2025-10-01 | 23.9 | 混合/不规则密度，待核；停更/滞后 2025-10 |
| 9930 点 | motor_vehicle_retail_sales_heavy_weight_trucks_service、manufacturers_new_orders_primary_metals_aggregation | 9930 | 1952-11-01→2026-04-24 | 135.1 | 混合/不规则密度，待核；起点 1952 疑回填；末端滞后约 7 个月 |
| 8199 点 | manufacturers_new_orders_computers_and_electronic_products_yoy、manufacturers_total_inventories_computers_and_electronic_products_yoy、average_price_eggs_grade_a | 8199 | 1972-03-31→2026-11-27 | 150.0 | 混合/不规则密度，待核；起点 1972 疑回填；末端距审计日 1 天 |
| 2559 点 | us_durables_yoy_service、us_unemployment_service | 2559 | 2017-02-28→2026-11-27 | 262.6 | 日频尺度；月度统计前向填充（推断，须采样核实） |
| 4941 点 | us_non_farm_payroll_service、us_durables_service | 4941 | 2007-05-31→2026-10-14 | 255.0 | 日频尺度；月度统计前向填充（推断）；末端滞后约 6 周 |
| 112 点 | us_gdp_service、us_retail_sales_service | 112 | 2016-04-30→2025-07-31 | 12.1 | 月频/季频尺度（GDP 季频、零售月频）；停更/滞后 2025-07 |

- b3 补录 7 key（6 显式 + manufacturers 新 1）窗口未实测（无 window_facts 记录），不得类比上表七组窗口；萨姆法则（us_unemployment_rate_sam_rule）为衰退阈值指标（通用知识推断 0.5pp），站点未声明计算式与阈值。
- 命名陷阱：us_gdp_service name"美国季度实际gdp(单位:十亿美元)"为季频统计；motor_vehicle name 同比而 description 写百万辆水平值、average_price_eggs name 同比而 description 写价格水平，口径按 name 推断待核；us_non_farm_payroll_service 单位千人、us_durables_service 单位百万美元；key 后缀 _service/aggregation/yoy 为站点命名，语义以 name 为准。部分 description 明示取自 FRED（UDMNO/RSXFSN 等）。
- 异常起点：1952/1959/1972 起点极早，早于相应统计实际存在年代（JOLTS 2000-12 才开始，通用知识，推断），推断站点回填/占位，引用早期段须核实。
- ClickHouse 映射：`legulegu.series`，series_id=chartKey 原值（`us_gdp_service`、`job_openings_total_nonfarm`…；datahub 约定，与产品页 `<endpoint_slug>:<param>:<field>` 不同，管道建设中仅引用约定）。

## 计算步骤

1. 按 ACCESS.md 配方建立会话（浏览器 UA GET 页面取 cookie，GET /stockdata/a-ttm-lyr 取 _csrf meta），token=MD5(当天日期，Asia/Shanghai)。
2. POST `/api/get-aggregation-data/preview`，带 X-CSRF-TOKEN 头，15 key 一批（≤20/批），限速 ≤1 请求/3 秒。
3. 按 keys 顺序对齐 series 与 xAxis；restrict=true 表示无权限（本族已审计 free_json）；检查末端日期（停更/滞后）。
4. 各序列按 chartKey 落库，频率标签随 key 落库；日频尺度点先采样核实是否月度前向填充再用于日度分析；混合密度窗口先采样定频。
5. 库存销售比/同比直接取站点值；水平值自算同比须注明窗口与季调口径未声明；输出附 chartKey、区间与数据日期。

## 解读注意

- 方向性：库存销售比上升=被动补库存/需求走弱、下降=去库存/需求走强（库存周期指标，非需求水平）；非农/失业率滞后周期；职位空缺领先；重卡销量领先（description 明示领先指标）；耐用品/初级金属/电脑电子新订单领先制造业。
- 滞后性：GDP 季频且停更/滞后 2025-07，不得用于最新判断；职位空缺/油气就业/库存销售比停更/滞后 2025-10；重卡/初级金属滞后约 7 个月；非农/耐用品水平滞后约 6 周。
- 口径陷阱：GDP 季频混在月频尺度窗口，跨 key 比较须先对齐粒度；重卡/鸡蛋 name 同比与 description 水平值不一致，引用须核实；1591 与 1592 点组末端差 30 天。
- 误用：日频尺度点若为月度前向填充，日度"变化"多为填充伪影，不得当日度信号；鸡蛋价格单一商品不代表整体通胀；1952/1959/1972 早期回填段不得用于长周期分位；停更段不得外推。
- 本条目 candidate，引用须标注未验证；preview 窗口不是全历史，长周期分位须另取全量数据。
