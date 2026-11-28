---
id: in-0038
type: indicator
title: 中国中长期贷款与住户存款系列（datahub 企业/住户中长期贷款、企业活期存款、住户存款/沪深300市值比，9 key）
status: candidate
markets: [ashare]
asset_classes: [macro, credit, equity]
horizon: 月频统计，中期信用周期与潜在入市资金观察
related: [in-0024, in-0037]
formula: |
  按 registry name 定义各序列（e_=企（事）业单位、r_=住户，name 对照）：
  mid_long_term_loans_yoy = 中长期贷款同比增长(%)（description 明示按本页余额与上年同月余额计算）；
  e_mid_long_term_loans_yoy = 企（事）业单位中长期贷款同比增长(%)；
  r_mid_long_term_loans_yoy = 住户中长期贷款同比增长(%)；
  mid_long_term_loans = 中长期贷款(亿元)（水平值）；
  r_mid_long_term_loans = 住户中长期贷款(亿元)（水平值）；
  enterprise_mid_long_term_loans = 企（事）业单位中长期贷款(亿元)（水平值）；
  enterprise_demand_deposits = 非金融企业活期存款(亿元)（企业活化资金指标）；
  deposits_households_divide_hs300_mv = 央行统计住户存款/沪深300市值（比率）；
  deposits_households_divide_hs300_circ_mv = 央行统计住户存款/沪深300流通市值（比率）。
  注意：deposits_households_divide_hs300_mv/circ_mv 为存款/市值，与 in-0024 市值存款比（市值/存款）方向相反，不可混用。
data_source: |
  legulegu data-hub 聚合探针端点 POST /api/get-aggregation-data/preview?token=<MD5(当天 YYYY-MM-DD)>，
  须带 X-CSRF-TOKEN 头（取法见 ACCESS.md），body {"requestedDataKeys":[...]}（每批 ≤20 key）；
  响应 xAxis/series/yAxisNames 与 keys 顺序对齐。本族 chartKey（=series_id 原值）共 9 key，
  glob：mid_long_term_loans*（mid_long_term_loans、mid_long_term_loans_yoy）、
  r_mid_long_term_loans*（r_mid_long_term_loans、r_mid_long_term_loans_yoy）、
  deposits_households_divide_hs300_*（mv、circ_mv）；
  显式：e_mid_long_term_loans_yoy、enterprise_demand_deposits、enterprise_mid_long_term_loans
  （enterprise_* 会误匹配 enterprise_cn_treasury_yield_margin*，故企业两 key 用显式）。
  频率与窗口以 2026-11-28 preview 审计实测（window_facts.json，与数据表一致）为准，按 key 分组：
  - 130 点组：mid_long_term_loans_yoy、e_mid_long_term_loans_yoy，2016-01-31→2026-10-31，12.1 点/年 → 月频（≈12 月/年）。
    末端 2026-10-31 滞后审计日约 1 个月。
  - 286 点组：r_mid_long_term_loans_yoy、enterprise_demand_deposits、deposits_households_divide_hs300_mv、
    deposits_households_divide_hs300_circ_mv，2003-01-31→2026-10-31，12.0 点/年 → 月频。末端滞后审计日约 1 个月。
  - 115 点组：mid_long_term_loans、r_mid_long_term_loans、enterprise_mid_long_term_loans，2016-01-31→2025-07-31，
    12.1 点/年 → 月频。停更/滞后 2025-07。
  注意：水平值（亿元）三 key 停更/滞后 2025-07，而同比序列更新到 2026-10，水平与同比窗口不一致，自算同比须注意；
  住户同比 r_mid_long_term_loans_yoy 窗口（2003 起）长于企业同比 e_mid_long_term_loans_yoy（2016 起）。
  央行更新节奏（description 明示）：每月初发布信贷初步数据，到月底或公布细分项确定数据。
  ClickHouse 映射：legulegu.series，datahub 系列 series_id=chartKey 原值（如 mid_long_term_loans_yoy、enterprise_demand_deposits），
  与产品页端点族的 <endpoint_slug>:<param>:<field> 约定不同（ch-legulegu-sync 管道建设中，仅引用约定）。
computation: |
  1. 按 ACCESS.md 配方取会话 cookie 与 _csrf（GET /stockdata/a-ttm-lyr 取 meta），token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)；
  2. POST preview，requestedDataKeys 按 ≤20 key/批 分批（本族 9 key 一批），限速 ≤1 请求/3 秒；
  3. 解析 xAxis/series，series 与 keys 顺序对齐；restrict=true 表示无权限（本族已审计 free_json）；
  4. 各序列按 chartKey 落库，附窗口起点/末端与频率标签（月频/停更）；
  5. 水平值（亿元）三 key 停更/滞后 2025-07，不得外推；自算同比须用站点同比序列核对，注意水平与同比窗口不一致；
  6. 住户存款/沪深300市值比与 in-0024 市值存款比方向相反，分别落库、分别标注，不得混用；
  7. 输出附数据日期与末端滞后/停更说明，注明月初初步/月底确定数据修订节奏。
unit: "混合：%（同比增速）；亿元（中长期贷款水平、企业活期存款）；比率（住户存款/沪深300市值，无量纲）"
sources:
  - title: 乐咕乐股网：数据中心 data-hub（中国信贷存款 9 key，2026-11-28 逐 key preview 权限审计 free_json）
    url: https://www.legulegu.com/stockdata/data-hub
    date: 2026-11-29
  - title: 中国人民银行（信贷/存款原始发布机构；转引，站点未声明转引路径）
    url: http://www.pbc.gov.cn/
    date: 2026-11-29
intended_use: 中国信用周期核心观察：企业/住户中长期贷款同比判断实体融资需求，企业活期存款判断资金活化，住户存款/沪深300市值比观察潜在入市资金（与 in-0024 市值存款比方向相反，配合 in-0037 货币社融）。
limitations: |
  candidate 未验证。preview 窗口非全历史（130/286/115 点三组），不是全量数据。
  末端滞后/停更：中长期贷款水平值三 key（mid_long_term_loans、r_mid_long_term_loans、enterprise_mid_long_term_loans）
  2025-07-31（停更/滞后 2025-07）；同比/存款/市值比 2026-10-31（滞后约 1 个月）。水平与同比窗口不一致，自算同比须注意。
  住户存款/沪深300市值比（存款/市值）与 in-0024 市值存款比（市值/存款）方向相反，不可混用。
  央行月初初步数据、月底或公布细分项确定数据（description 明示），存在修订。
  站点免责声明：数据来自第三方自动采集，不保证准确。
created: 2026-11-29
updated: 2026-11-29
---

# 中国中长期贷款与住户存款系列（datahub 9 key）

## 口径说明

- 覆盖（glob 机械匹配 registry free_json key）：`mid_long_term_loans*`（2 key）+ `r_mid_long_term_loans*`（2 key）+ `deposits_households_divide_hs300_*`（2 key）+ 显式 3 key（e_mid_long_term_loans_yoy、enterprise_demand_deposits、enterprise_mid_long_term_loans；enterprise_* 会误匹配 enterprise_cn_treasury_yield_margin*，故用显式），共 **9 key**。
- e_/r_ 与 name 对照：e_=企（事）业单位、r_=住户；enterprise_demand_deposits=非金融企业活期存款(亿元)（企业活化资金指标）；deposits_households_divide_hs300_mv/circ_mv=住户存款/沪深300市值（流通市值）。
- 窗口分组（2026-11-28 preview 审计实测，频率按点数/年推断）：

| 窗口组 | key | points | first→last | 点/年 | 频率推断 |
| --- | --- | --- | --- | --- | --- |
| 130 点 | mid_long_term_loans_yoy、e_mid_long_term_loans_yoy | 130 | 2016-01-31→2026-10-31 | 12.1 | 月频（≈12 月/年）；末端滞后审计日约 1 个月 |
| 286 点 | r_mid_long_term_loans_yoy、enterprise_demand_deposits、deposits_households_divide_hs300_mv、deposits_households_divide_hs300_circ_mv | 286 | 2003-01-31→2026-10-31 | 12.0 | 月频；末端滞后审计日约 1 个月 |
| 115 点 | mid_long_term_loans、r_mid_long_term_loans、enterprise_mid_long_term_loans | 115 | 2016-01-31→2025-07-31 | 12.1 | 月频；停更/滞后 2025-07 |

- 方向陷阱：deposits_households_divide_hs300_mv/circ_mv 为**存款/市值**，与 in-0024 市值存款比（**市值/存款**）方向相反，related 引用并写明不可混用。
- 窗口陷阱：水平值（亿元）三 key 停更/滞后 2025-07，而同比序列更新到 2026-10，水平与同比窗口不一致；住户同比（2003 起）窗口长于企业同比（2016 起）。央行月初初步数据、月底或公布细分项确定数据（description 明示）。
- ClickHouse 映射：`legulegu.series`，series_id=chartKey 原值（`mid_long_term_loans_yoy`、`enterprise_demand_deposits`…；datahub 约定，与产品页 `<endpoint_slug>:<param>:<field>` 不同，管道建设中仅引用约定）。

## 计算步骤

1. 按 ACCESS.md 配方建立会话（浏览器 UA GET 页面取 cookie，GET /stockdata/a-ttm-lyr 取 _csrf meta），token=MD5(当天日期，Asia/Shanghai)。
2. POST `/api/get-aggregation-data/preview`，带 X-CSRF-TOKEN 头，9 key 一批（≤20/批），限速 ≤1 请求/3 秒。
3. 按 keys 顺序对齐 series 与 xAxis；restrict=true 表示无权限（本族已审计 free_json）；检查末端日期（停更/滞后）。
4. 各序列按 chartKey 落库，频率标签随 key 落库；水平值三 key 停更/滞后 2025-07，不得外推。
5. 自算同比须用站点同比序列核对（水平与同比窗口不一致）；住户存款/市值比与 in-0024 市值存款比分别落库、分别标注，不得混用；输出附 chartKey、区间与数据日期，注明月初初步/月底确定修订节奏。

## 解读注意

- 方向性：**中长期贷款同比是信用周期核心**——企业中长期贷款主要用于投资、含金量较高（description 明示），住户中长期贷款对应房贷/地产链；企业活期存款上升=活化资金；住户存款/沪深300市值比高=潜在入市资金大（description 明示）。
- 滞后性：水平值三 key 停更/滞后 2025-07，不得外推最新信贷；同比/存款/市值比滞后约 1 个月；央行月初初步数据月底修订，读数存在修正。
- 口径陷阱：住户存款/市值比与 in-0024 市值存款比方向相反，不可混用或互为倒数简单换算（分母总市值 vs 流通市值不同）；水平与同比窗口不一致；住户/企业同比窗口起点不同（2003/2016），跨比较须先对齐区间。
- 误用：中长期贷款同比不是每次都成立的同步指标，不能单独决定市场中期趋势（description 明示）；停更段不得外推；企业活期存款单月波动须结合趋势看。
- 本条目 candidate，引用须标注未验证；preview 窗口不是全历史，长周期分位须另取全量数据。
