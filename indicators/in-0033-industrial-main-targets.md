---
id: in-0033
type: indicator
title: 工业企业主要经济指标与总量同比（datahub gyqy_main_target 族 11 key+总量 3 key+工业增加值 2 key，部分停更 2023-05）
status: candidate
markets: [ashare]
asset_classes: [macro, industry]
horizon: 月度统计（部分 key 日频尺度前向填充），中期宏观工业景气观察
related: [in-0030, in-0031, in-0032]
formula: |
  gyqy_main_target_N = 工业企业主要经济指标 N(%)，N 按 registry 编号（本条目覆盖 11 个 free_json key）：
  1 亏损企业增减、3 应收账款增减（b3 pass2 释放，窗口未实测）、4 存货增减、6 负债合计增减、7 所有者权益合计增减、
  8 营业收入累计增长、10 营业成本累计增长、13 销售费用累计增长、14 管理费用累计增长、15 财务费用累计增长、23 平均用工人数累计增长。
  "累计增长"按 name 推断为累计同比口径；"增减"具体口径（同比/环比、金额/数量）未随接口声明（推断，待核）。
  industrial_enterprise_profit_yoy = 工业企业利润总额累计增长(%)；industrial_enterprise_loss_yoy = 工业亏损企业亏损总额累计增长(%)；
  product_inventory_yoy = 工业企业产成品存货累计增长(%)。三总量 key 与 in-0030/0031/0032 行业族是总量-行业关系。
  工业增加值（b3 补录 2 key）：gyzjz_1 = 工业增加值同比增长(%)（国家统计局，name 明示）；gyzjz_2 = 工业增加值累计增长(%)。窗口未实测。
data_source: |
  legulegu data-hub 聚合探针端点 POST /api/get-aggregation-data/preview?token=<MD5(当天 YYYY-MM-DD)>，
  须带 X-CSRF-TOKEN 头（取法见 ACCESS.md），body {"requestedDataKeys":[...]}（每批 ≤20 key）；
  响应 xAxis/series/yAxisNames 与 keys 顺序对齐。本条目 chartKey（=series_id 原值）共 16 key：
  glob gyqy_main_target_*（registry 机械匹配 11 key，均 free_json；b3 pass2 精审释放 gyqy_main_target_3 应收账款增减，窗口未实测）
  + 显式列表 industrial_enterprise_profit_yoy、industrial_enterprise_loss_yoy、product_inventory_yoy
  + b3 补录 gyzjz_1、gyzjz_2（工业增加值同比/累计增长，pass2 精审 free_json，窗口未实测，无 window_facts 记录）。
  频率与窗口以 window_facts.json（2026-11-28 preview 审计实测）为准，按 key 分组：
  - 月频（11.4 点/年，点数少于满月份数，早年有缺失，待核）：gyqy_main_target_1/4/6/7/8 各 37 点 2020-02-29→2023-05-31，
    停更 2023-05（ACCESS.md：工业企业主要经济指标部分截至 2023-05，停更/滞后）。
  - 日频尺度（251.0 点/年≈交易日尺度）：gyqy_main_target_10/13/14/15/23 各 1600 点 2020-04-30→2026-09-14；
    月度统计按日频尺度前向填充（推断，须采样核实）。
  - 日频尺度（245.7 点/年≈交易日尺度）：industrial_enterprise_profit_yoy/industrial_enterprise_loss_yoy/product_inventory_yoy
    各 2120 点 2018-02-28→2026-10-16；月度统计按日频尺度前向填充（推断，须采样核实）。
  registry description 声明"数据来自国家统计局"（原始来源国家统计局；转引，站点未声明转引路径）。
  ClickHouse 映射：legulegu.series，datahub 系列 series_id=chartKey 原值（如 gyqy_main_target_1、industrial_enterprise_profit_yoy），
  与产品页端点族的 <endpoint_slug>:<param>:<field> 约定不同（ch-legulegu-sync 管道并行建设中，仅引用约定）。
computation: |
  1. 按 ACCESS.md 配方取会话 cookie 与 _csrf（GET /stockdata/a-ttm-lyr 取 meta），token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)；
  2. POST preview，requestedDataKeys 16 key 一批（≤20 key/批），限速 ≤1 请求/3 秒；
  3. 解析 xAxis/series，series 与 keys 顺序对齐；restrict=true 表示无权限（本条目 16 key 已审计 free_json）；
  4. 按 key 落库，附 chartKey、指标名、窗口起点/末端与频率标签；gyqy_main_target_1/4/6/7/8 标注停更 2023-05，不得外推为最新读数；
  5. 日频尺度 key 先采样核实是否前向填充，再重采样到月频使用；总量三 key 与 in-0030/0031/0032 行业族组合须对齐区间；
  6. 输出附数据日期与末端滞后说明（gyqy 续更 key 末端 2026-09-14、总量三 key 末端 2026-10-16）。
unit: "%（累计增长/增减，百分比）"
sources:
  - title: 乐咕乐股网：数据中心 data-hub（gyqy_main_target 与总量同比/工业增加值族 16 key（b2 13 key 实测窗口 + b3 pass2 释放 gyqy_main_target_3 与新增 gyzjz_1/gyzjz_2 窗口未实测））
    url: https://www.legulegu.com/stockdata/data-hub
    date: 2026-11-29
  - title: 国家统计局：工业企业数据（原始来源；转引，站点未声明转引路径；registry description 声明"数据来自国家统计局"）
    url: https://www.stats.gov.cn/
    date: 2026-11-29
intended_use: 工业企业总量盈利/亏损/存货与主要经济指标（营收/成本/费用/用工/负债/权益）观察，供宏观工业景气与库存周期总量判断（与 in-0030/0031/0032 总量-行业组合）。
limitations: |
  candidate 未验证。gyqy_main_target_1/4/6/7/8 停更 2023-05（last=2023-05-31，落后审计日 2026-11-28 逾 3 年；
  ACCESS.md 记工业企业主要经济指标部分截至 2023-05，停更/滞后），营业收入累计增长亦停更，营收-成本/费用剪刀差无法跨全窗口计算。
  gyqy 续更 key 末端 2026-09-14、总量三 key 末端 2026-10-16，均滞后审计日。
  preview 窗口是审计免费窗口不是全历史（37/1600/2120 点三组）；日频尺度点是否为月度前向填充未采样核实。
  "增减"类 key 口径（同比/环比、金额/数量）未声明，推断待核；b3 更新：gyqy_main_target_3（应收账款增减）pass2 精审释放为 free_json，窗口未实测；gyzjz_1/gyzjz_2（工业增加值同比/累计增长）b3 新增，窗口未实测，停更/续更以实测为准。
  总量利润 key industrial_enterprise_profit_yoy 与 in-0030 industry_profit_1 同名不同窗口（2120 点续更 vs 240 点停更 2025-05），不得混用。
  站点免责声明：数据来自第三方自动采集，不保证准确。
created: 2026-11-29
updated: 2026-11-29
---

# 工业企业主要经济指标与总量同比（datahub gyqy_main_target 族+总量 3 key）

## 口径说明

- 覆盖 **16 key**：glob `gyqy_main_target_*` 机械匹配 registry 11 key，均 free_json（b3 pass2 精审释放 `gyqy_main_target_3` 应收账款增减，窗口未实测）；加显式列表 3 个总量 key + b3 补录 `gyzjz_1`、`gyzjz_2`（工业增加值同比/累计增长，窗口未实测）。gyqy 编号 1/3/4/6/7/8/10/13/14/15/23（仍有缺号，glob 机械匹配，不假设连续）。
- 指标对照（registry name 原值）：gyqy_main_target_1 亏损企业增减、3 应收账款增减（b3 释放）、4 存货增减、6 负债合计增减、7 所有者权益合计增减、8 营业收入累计增长、10 营业成本累计增长、13 销售费用累计增长、14 管理费用累计增长、15 财务费用累计增长、23 平均用工人数累计增长（以上均带"(%)工业企业主要经济指标"后缀）；industrial_enterprise_profit_yoy 工业企业利润总额累计增长(%)、industrial_enterprise_loss_yoy 工业亏损企业亏损总额累计增长(%)、product_inventory_yoy 工业企业产成品存货累计增长(%)。
- 口径："累计增长"推断为累计同比；"增减"具体口径（同比/环比、金额/数量）未声明（推断，待核），亏损企业增减是数量还是金额未声明。
- 窗口分组（window_facts.json 实测，频率按点数/年推断）：

| 窗口组 | key | points | first→last | 频率推断 |
| --- | --- | --- | --- | --- |
| 月频（停更） | gyqy_main_target_1/4/6/7/8 | 37 | 2020-02-29→2023-05-31 | 11.4 点/年 → 月频（点数少于满月份数，早年有缺失，待核）；停更 2023-05 |
| 日频尺度 A | gyqy_main_target_10/13/14/15/23 | 1600 | 2020-04-30→2026-09-14 | 251.0 点/年≈交易日尺度；月度统计前向填充（推断，须采样核实） |
| 日频尺度 B | industrial_enterprise_profit_yoy、industrial_enterprise_loss_yoy、product_inventory_yoy | 2120 | 2018-02-28→2026-10-16 | 245.7 点/年≈交易日尺度；月度统计前向填充（推断，须采样核实） |

- 总量-行业关系：industrial_enterprise_profit_yoy ↔ in-0030（industry_profit_1 同名总体但窗口 240 点停更 2025-05，本 key 2120 点至 2026-10-16，两 key 不得混用）；industrial_enterprise_loss_yoy ↔ in-0031（行业族总体 key industry_loss_1 b3 已释放，窗口未实测，同名不同窗口不得混用）；product_inventory_yoy ↔ in-0032（行业族总体 key industry_stock_1 b3 已释放，窗口未实测，同名不同窗口不得混用）。
- ClickHouse 映射：`legulegu.series`，series_id=chartKey 原值（`gyqy_main_target_1`、`industrial_enterprise_profit_yoy`…；datahub 约定，管道建设中仅引用约定）。

## 计算步骤

1. 按 ACCESS.md 配方建立会话（浏览器 UA GET 页面取 cookie + _csrf meta），token=MD5(当天日期)。
2. POST `/api/get-aggregation-data/preview`，带 X-CSRF-TOKEN 头，16 key 一批（≤20/批），限速 ≤1 请求/3 秒。
3. 按 keys 顺序对齐 series 与 xAxis；restrict=true 表示无权限（本条目 16 key 均 free_json）。
4. 按 key 存储，附指标名与频率标签；gyqy_main_target_1/4/6/7/8 标注停更 2023-05，gyqy 续更 key 末端 2026-09-14，总量三 key 末端 2026-10-16。
5. 日频尺度 key 先采样核实是否月度前向填充，再重采样到月频；总量三 key 与 in-0030/0031/0032 行业族组合须对齐区间。
6. 输出附 chartKey、区间与数据日期；停更 key 不得外推为最新读数。

## 解读注意

- 总量三 key 是工业企业总体口径，与 in-0030/0031/0032 行业族做总量-行业分解；注意总量利润 key 与行业族总体 key（industry_profit_1）窗口不同，不得拼接。
- gyqy 5 key 停更 2023-05（亏损企业增减/存货增减/负债合计增减/所有者权益合计增减/营业收入累计增长），读数停留在 2023-05，不得当当前判断；营业成本/销售费用/管理费用/财务费用/平均用工人数 5 key 续更至 2026-09-14。营收端停更意味着营收-成本剪刀差等组合只能在 2020-04→2023-05 公共区间计算。
- gyqy_main_target_4 存货增减与 product_inventory_yoy 产成品存货累计增长是不同口径（存货 vs 产成品存货、增减 vs 累计增长），不得混用。
- 日频尺度点若为前向填充，日度"变化"多为填充伪影，须重采样到月频再用。
- "增减"类 key 方向性：正值=增加、负值=减少（按 name 推断）；亏损企业增减为正=亏损面扩大（推断，口径待核）。
- 本条目 candidate，引用须标注未验证；preview 窗口不是全历史，长周期分位须另取全量数据。
