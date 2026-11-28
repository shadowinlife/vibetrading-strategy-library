---
id: in-0032
type: indicator
title: 工业企业产成品存货累计增长行业系列（datahub industry_stock 族，41 key，25 key 停更 2025-05）
status: candidate
markets: [ashare]
asset_classes: [macro, industry]
horizon: 月度统计（部分 key 日频尺度前向填充），库存周期观察
related: [in-0026, in-0030]
formula: |
  industry_stock_N = 行业（或门类）N 产成品存货累计同比增长率(%)，编号有缺号（无 1/3/10/23，见口径说明）。
  产成品 = 在一个企业内已完成全部生产过程、按规定标准检验合格、可供销售的产品（registry description 原值）。
  累计同比口径按 name"产成品存货累计增长(%)"推断为同比增长率；具体计算（期末余额对上年同期或累计口径）未随接口声明（推断，待核）。
  存货累计同比是库存周期指标，与利润累计同比（in-0030）组合判断主动/被动补库去库。
data_source: |
  legulegu data-hub 聚合探针端点 POST /api/get-aggregation-data/preview?token=<MD5(当天 YYYY-MM-DD)>，
  须带 X-CSRF-TOKEN 头（取法见 ACCESS.md），body {"requestedDataKeys":[...]}（每批 ≤20 key）；
  响应 xAxis/series/yAxisNames 与 keys 顺序对齐。本族 chartKey（=series_id 原值）：glob industry_stock_*，
  registry 机械匹配 45 key，其中 41 key free_json 为本条目覆盖；industry_stock_1/3/10/23 为 vip_blocked（无权限，不纳入）。
  频率与窗口以 window_facts.json（2026-11-28 preview 审计实测）为准，按 key 分组：
  - 月频（9.9 点/年，点数少于满月份数，早年有缺失，待核）：25 key 各 240 点 2001-02-28→2025-05-31，停更 2025-05
    （industry_stock_2/11/12/13/16/19/20/21/22/24/25/26/27/28/29/30/31/32/33/34/35/36/37/38/39）。
  - 日频尺度（247.0 点/年≈交易日尺度）：16 key 各 2160 点 2018-02-28→2026-11-27
    （industry_stock_4/5/6/7/8/9/14/15/17/18/40/41/42/43/44/45）；月度统计按日频尺度前向填充（推断，须采样核实）。
  原始来源国家统计局工业企业数据（转引，站点未声明转引路径）。
  行业名按 registry name 原值；industry_stock_43 name"电力、热力生产和供应业利产成品存货累计增长(%)"多一"利"字（站点原值，照录）。
  ClickHouse 映射：legulegu.series，datahub 系列 series_id=chartKey 原值（如 industry_stock_11），
  与产品页端点族的 <endpoint_slug>:<param>:<field> 约定不同（ch-legulegu-sync 管道并行建设中，仅引用约定）。
computation: |
  1. 按 ACCESS.md 配方取会话 cookie 与 _csrf（GET /stockdata/a-ttm-lyr 取 meta），token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)；
  2. POST preview，requestedDataKeys 按 ≤20 key/批 分批（本族 41 key 分 3 批），限速 ≤1 请求/3 秒；vip_blocked key（1/3/10/23）不请求、不绕权限；
  3. 解析 xAxis/series，series 与 keys 顺序对齐；restrict=true 表示无权限（本族 41 key 已审计 free_json）；
  4. 按 key 落库，附 chartKey、行业名、窗口起点/末端与频率标签（月频/日频尺度前向填充待核）；停更 key（last=2025-05-31）标注停更，不得外推为最新库存；
  5. 日频尺度 key 先采样核实是否前向填充，再重采样到月频使用；与利润同比（in-0030）组合须对齐同窗口同频率；
  6. 库存周期状态自算（窗口注明），输出附数据日期与末端滞后说明。
unit: "%（累计同比增长率）"
sources:
  - title: 乐咕乐股网：数据中心 data-hub（industry_stock 族 41 key，2026-11-28 逐 key preview 权限审计 free_json）
    url: https://www.legulegu.com/stockdata/data-hub
    date: 2026-11-29
  - title: 国家统计局：工业企业数据（原始来源；转引，站点未声明转引路径）
    url: https://www.stats.gov.cn/
    date: 2026-11-29
intended_use: 工业企业产成品存货分行业累计同比观察，供库存周期位置判断（与 in-0030 利润同比组合看主动/被动补库去库）。
limitations: |
  candidate 未验证。存货累计同比具体口径（期末余额对上年同期或累计）未声明，按 name 推断，待核。
  25 key 停更 2025-05（last=2025-05-31，落后审计日 2026-11-28 约 18 个月），16 key 末端 2026-11-27。
  preview 窗口是审计免费窗口不是全历史（240/2160 点两组）；日频尺度点是否为月度前向填充未采样核实。
  编号有缺号：industry_stock_1（总体）/3（煤炭开采和洗选业）/10（制造业门类）/23（石油、煤炭及其他燃料加工业）为 vip_blocked 不纳入，
  glob 机械匹配 free_json 子集，不假设编号连续；本族无总体与制造业门类 key，总量观察须用 in-0033 product_inventory_yoy。
  行业分类标准未声明，与申万/中信行业不可直接比较；停更 key 与续更 key 不得拼接成同一行业长序列。
  站点免责声明：数据来自第三方自动采集，不保证准确。
created: 2026-11-29
updated: 2026-11-29
---

# 工业企业产成品存货累计增长行业系列（datahub industry_stock 族）

## 口径说明

- 参数化族（glob 机械匹配 registry key）：`industry_stock_*` 在 registry 匹配 45 key，其中 **41 key free_json** 为本条目覆盖；`industry_stock_1`（工业企业产成品存货累计增长(%)）、`industry_stock_3`（煤炭开采和洗选业产成品存货累计增长(%)）、`industry_stock_10`（制造业产成品存货累计增长(%)）、`industry_stock_23`（石油、煤炭及其他燃料加工业产成品存货累计增长(%)）为 vip_blocked，无权限不纳入。缺号是权限缺口不是数据缺口，glob 机械匹配，不假设编号连续。
- 口径：产成品存货累计同比（name 原值"产成品存货累计增长(%)"）；产成品定义见 registry description（已完成全部生产过程、检验合格、可供销售）。具体计算口径未声明（推断，待核）。
- 编号-行业对照（registry name 原值，去掉"产成品存货累计增长(%)"后缀，41 key）：2 采矿业、4 石油和天然气开采业、5 黑色金属矿采选业、6 有色金属矿采选业、7 非金属矿采选业、8 开采专业及辅助性活动、9 其他采矿业、11 农副食品加工业、12 食品制造业、13 酒、饮料和精制茶制造业、14 烟草制品业、15 纺织业、16 纺织服装、服饰业、17 皮革、毛皮、羽毛及其制品和制鞋业、18 木材加工和木、竹、藤、棕、草制品业、19 家具制造业、20 造纸和纸制品业、21 印刷和记录媒介复制业、22 文教、工美、体育和娱乐用品制造业、24 化学原料和化学制品制造业、25 医药制造业、26 化学纤维制造业、27 橡胶和塑料制品业、28 非金属矿物制品业、29 黑色金属冶炼和压延加工业、30 有色金属冶炼和压延加工业、31 金属制品业、32 通用设备制造业、33 专用设备制造业、34 汽车制造业、35 铁路、船舶、航空航天和其他运输设备制造业、36 电气机械和器材制造业、37 计算机、通信和其他电子设备制造业、38 仪器仪表制造业、39 其他制造业、40 废弃资源综合利用业、41 金属制品、机械和设备修理业、42 电力、热力、燃气及水生产和供应业、43 电力、热力生产和供应业、44 燃气生产和供应业、45 水的生产和供应业。
- 命名陷阱：industry_stock_43 name 原值"电力、热力生产和供应业利产成品存货累计增长(%)"多一"利"字（站点原值，照录不改）；2/42 是门类汇总，与细分行业有包含关系。
- 窗口分组（window_facts.json 实测，频率按点数/年推断）：

| 窗口组 | key | points | first→last | 频率推断 |
| --- | --- | --- | --- | --- |
| 月频（停更） | industry_stock_2/11/12/13/16/19/20/21/22/24/25/26/27/28/29/30/31/32/33/34/35/36/37/38/39 | 240 | 2001-02-28→2025-05-31 | 9.9 点/年 → 月频（点数少于满月份数，早年有缺失，待核）；停更 2025-05 |
| 日频尺度 | industry_stock_4/5/6/7/8/9/14/15/17/18/40/41/42/43/44/45 | 2160 | 2018-02-28→2026-11-27 | 247.0 点/年≈交易日尺度；月度统计前向填充（推断，须采样核实） |

- ClickHouse 映射：`legulegu.series`，series_id=chartKey 原值（`industry_stock_11`、`industry_stock_14`…；datahub 约定，管道建设中仅引用约定）。

## 计算步骤

1. 按 ACCESS.md 配方建立会话（浏览器 UA GET 页面取 cookie + _csrf meta），token=MD5(当天日期)。
2. POST `/api/get-aggregation-data/preview`，带 X-CSRF-TOKEN 头，41 key 分 3 批（≤20/批），限速 ≤1 请求/3 秒；vip_blocked key（1/3/10/23）不请求。
3. 按 keys 顺序对齐 series 与 xAxis；restrict=true 表示无权限（本族 41 key 均 free_json）。
4. 按 key 存储，附行业名与频率标签；25 个停更 key（last=2025-05-31）标注停更，16 个日频尺度 key 末端 2026-11-27。
5. 日频尺度 key 先采样核实是否月度前向填充，再重采样到月频；与利润同比（in-0030）组合须对齐同窗口同频率。
6. 库存周期状态自算（窗口注明），输出附 chartKey、区间与数据日期；停更 key 不得外推为最新库存。

## 解读注意

- 存货累计同比是库存周期指标，与利润累计同比（in-0030）组合判断主动/被动补库去库（通用解读框架，非站点声明）：利润升+存货升=主动补库，利润降+存货升=被动补库，利润降+存货降=主动去库，利润升+存货降=被动去库。
- 25 key 停更 2025-05，其存货读数停留在 2025-05，不得当当前库存周期判断；16 个续更 key 为采矿业细分（无煤炭）、烟草/纺织/皮革/木材、废弃资源利用/设备修理、电力热力燃气水门类及细分，行业覆盖不均。
- 日频尺度点若为前向填充，日度"变化"多为填充伪影，须重采样到月频再用；库存与利润组合须同窗口同频率，停更 key 与续更 key 不得拼接。
- 缺号（1/3/10/23 为 vip_blocked）意味着本族缺总体、煤炭、制造业门类、石油煤炭燃料加工四个口径，总量库存观察用 in-0033 product_inventory_yoy。
- 门类汇总（2/42）与细分行业有包含关系，加总须防重复计算；行业口径与申万行业（in-0026）不可直接比较。
- 本条目 candidate，引用须标注未验证；preview 窗口不是全历史，长周期分位须另取全量数据。
