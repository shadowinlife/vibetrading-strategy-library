---
id: in-0031
type: indicator
title: 工业企业亏损总额累计增长行业系列（datahub industry_loss 族，42 key，30 key 停更 2025-05）
status: candidate
markets: [ashare]
asset_classes: [macro, industry]
horizon: 月度统计（部分 key 日频尺度前向填充），中期行业亏损面观察
related: [in-0026, in-0030]
formula: |
  industry_loss_N = 行业（或门类）N 亏损总额累计同比增长率(%)，编号有缺号（无 1/3/34，见口径说明）。
  累计同比口径 = 本年累计亏损总额相对上年同期累计的增长率（不是当月同比）；具体计算式未随接口声明，按 name"累计增长"推断。
  亏损总额统计范围（是否亏损企业亏损额）未随接口声明，按 name 推断为亏损企业亏损金额（推断，待核）；
  同族总量 key industrial_enterprise_loss_yoy（in-0033）name 写"工业亏损企业亏损总额累计增长(%)"，可参照。
data_source: |
  legulegu data-hub 聚合探针端点 POST /api/get-aggregation-data/preview?token=<MD5(当天 YYYY-MM-DD)>，
  须带 X-CSRF-TOKEN 头（取法见 ACCESS.md），body {"requestedDataKeys":[...]}（每批 ≤20 key）；
  响应 xAxis/series/yAxisNames 与 keys 顺序对齐。本族 chartKey（=series_id 原值）：glob industry_loss_*，
  registry 机械匹配 45 key，其中 42 key free_json 为本条目覆盖；industry_loss_1/3/34 为 vip_blocked（无权限，不纳入）。
  频率与窗口以 window_facts.json（2026-11-28 preview 审计实测）为准，按 key 分组：
  - 月频（9.9 点/年，点数少于满月份数，早年有缺失，待核）：10 key 各 240 点 2001-02-28→2025-05-31，停更 2025-05
    （industry_loss_10/11/13/15/19/25/29/32/33/37）。
  - 月频（11.1 点/年，同上待核）：20 key 各 147 点 2012-02-29→2025-05-31，停更 2025-05
    （industry_loss_2/4/5/6/7/8/9/24/26/27/28/30/31/35/36/38/39/40/41/42）。
  - 日频尺度（245.7 点/年≈交易日尺度）：12 key 各 2120 点 2018-02-28→2026-10-16
    （industry_loss_12/14/16/17/18/20/21/22/23/43/44/45）；月度统计按日频尺度前向填充（推断，须采样核实）。
  原始来源国家统计局工业企业数据（转引，站点未声明转引路径）。
  行业名按 registry name 原值；industry_loss_43 name"电力、热力生产和供应业利亏损总额累计增长(%)"多一"利"字（站点原值，照录）。
  ClickHouse 映射：legulegu.series，datahub 系列 series_id=chartKey 原值（如 industry_loss_10），
  与产品页端点族的 <endpoint_slug>:<param>:<field> 约定不同（ch-legulegu-sync 管道并行建设中，仅引用约定）。
computation: |
  1. 按 ACCESS.md 配方取会话 cookie 与 _csrf（GET /stockdata/a-ttm-lyr 取 meta），token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)；
  2. POST preview，requestedDataKeys 按 ≤20 key/批 分批（本族 42 key 分 3 批），限速 ≤1 请求/3 秒；vip_blocked key（1/3/34）不请求、不绕权限；
  3. 解析 xAxis/series，series 与 keys 顺序对齐；restrict=true 表示无权限（本族 42 key 已审计 free_json）；
  4. 按 key 落库，附 chartKey、行业名、窗口起点/末端与频率标签（月频/日频尺度前向填充待核）；停更 key（last=2025-05-31）标注停更，不得外推为最新亏损面；
  5. 日频尺度 key 先采样核实是否前向填充，再重采样到月频使用；跨行业比较先对齐区间（起点 2001/2012/2018 各异）；
  6. 行业亏损面排序/变化自算（窗口注明），输出附数据日期与末端滞后说明。
unit: "%（累计同比增长率）"
sources:
  - title: 乐咕乐股网：数据中心 data-hub（industry_loss 族 42 key，2026-11-28 逐 key preview 权限审计 free_json）
    url: https://www.legulegu.com/stockdata/data-hub
    date: 2026-11-29
  - title: 国家统计局：工业企业数据（原始来源；转引，站点未声明转引路径）
    url: https://www.stats.gov.cn/
    date: 2026-11-29
intended_use: 工业企业亏损总额分行业累计同比观察，供行业亏损面扩张/收缩与盈利恶化预警（与 in-0030 利润同比方向对照）。
limitations: |
  candidate 未验证。累计同比口径（不是当月同比）；亏损总额统计范围未声明（推断为亏损企业亏损额，待核）。
  30 key 停更 2025-05（last=2025-05-31，落后审计日 2026-11-28 约 18 个月），12 key 末端 2026-10-16（落后约 1.5 个月）。
  preview 窗口是审计免费窗口不是全历史（240/147/2120 点三组）；日频尺度点是否为月度前向填充未采样核实。
  编号有缺号：industry_loss_1（总体）/3（煤炭开采和洗选业）/34（汽车制造业）为 vip_blocked 不纳入，glob 机械匹配 free_json 子集，不假设编号连续；
  本族无总体 key，总量观察须用 in-0033 industrial_enterprise_loss_yoy。
  亏损总额与利润总额（in-0030）是不同口径，不得互相轧差推断净利润；行业分类标准未声明，与申万/中信行业不可直接比较。
  站点免责声明：数据来自第三方自动采集，不保证准确。
created: 2026-11-29
updated: 2026-11-29
---

# 工业企业亏损总额累计增长行业系列（datahub industry_loss 族）

## 口径说明

- 参数化族（glob 机械匹配 registry key）：`industry_loss_*` 在 registry 匹配 45 key，其中 **42 key free_json** 为本条目覆盖；`industry_loss_1`（工业企业亏损总额累计增长(%)）、`industry_loss_3`（煤炭开采和洗选业亏损总额累计增长(%)）、`industry_loss_34`（汽车制造业亏损总额累计增长(%)）为 vip_blocked，无权限不纳入。缺号是权限缺口不是数据缺口，glob 机械匹配，不假设编号连续。
- 口径：累计同比（本年累计对上年同期累计），不是当月同比；亏损总额统计范围未声明（推断为亏损企业亏损额，待核）。
- 编号-行业对照（registry name 原值，去掉"亏损总额累计增长(%)"后缀，42 key）：2 采矿业、4 石油和天然气开采业、5 黑色金属矿采选业、6 有色金属矿采选业、7 非金属矿采选业、8 开采专业及辅助性活动、9 其他采矿业、10 制造业、11 农副食品加工业、12 食品制造业、13 酒、饮料和精制茶制造业、14 烟草制品业、15 纺织业、16 纺织服装、服饰业、17 皮革、毛皮、羽毛及其制品和制鞋业、18 木材加工和木、竹、藤、棕、草制品业、19 家具制造业、20 造纸和纸制品业、21 印刷和记录媒介复制业、22 文教、工美、体育和娱乐用品制造业、23 石油、煤炭及其他燃料加工业、24 化学原料和化学制品制造业、25 医药制造业、26 化学纤维制造业、27 橡胶和塑料制品业、28 非金属矿物制品业、29 黑色金属冶炼和压延加工业、30 有色金属冶炼和压延加工业、31 金属制品业、32 通用设备制造业、33 专用设备制造业、35 铁路、船舶、航空航天和其他运输设备制造业、36 电气机械和器材制造业、37 计算机、通信和其他电子设备制造业、38 仪器仪表制造业、39 其他制造业、40 废弃资源综合利用业、41 金属制品、机械和设备修理业、42 电力、热力、燃气及水生产和供应业、43 电力、热力生产和供应业、44 燃气生产和供应业、45 水的生产和供应业。
- 命名陷阱：industry_loss_43 name 原值"电力、热力生产和供应业利亏损总额累计增长(%)"多一"利"字（站点原值，照录不改）；2/10/42 是门类汇总，与细分行业有包含关系。
- 窗口分组（window_facts.json 实测，频率按点数/年推断）：

| 窗口组 | key | points | first→last | 频率推断 |
| --- | --- | --- | --- | --- |
| 月频 A（停更） | industry_loss_10/11/13/15/19/25/29/32/33/37 | 240 | 2001-02-28→2025-05-31 | 9.9 点/年 → 月频（点数少于满月份数，早年有缺失，待核）；停更 2025-05 |
| 月频 B（停更） | industry_loss_2/4/5/6/7/8/9/24/26/27/28/30/31/35/36/38/39/40/41/42 | 147 | 2012-02-29→2025-05-31 | 11.1 点/年 → 月频，同上待核；停更 2025-05 |
| 日频尺度 | industry_loss_12/14/16/17/18/20/21/22/23/43/44/45 | 2120 | 2018-02-28→2026-10-16 | 245.7 点/年≈交易日尺度；月度统计前向填充（推断，须采样核实） |

- ClickHouse 映射：`legulegu.series`，series_id=chartKey 原值（`industry_loss_10`、`industry_loss_12`…；datahub 约定，管道建设中仅引用约定）。

## 计算步骤

1. 按 ACCESS.md 配方建立会话（浏览器 UA GET 页面取 cookie + _csrf meta），token=MD5(当天日期)。
2. POST `/api/get-aggregation-data/preview`，带 X-CSRF-TOKEN 头，42 key 分 3 批（≤20/批），限速 ≤1 请求/3 秒；vip_blocked key（1/3/34）不请求。
3. 按 keys 顺序对齐 series 与 xAxis；restrict=true 表示无权限（本族 42 key 均 free_json）。
4. 按 key 存储，附行业名与频率标签；30 个停更 key（last=2025-05-31）标注停更，12 个日频尺度 key 末端 2026-10-16。
5. 日频尺度 key 先采样核实是否月度前向填充，再重采样到月频；跨行业比较先对齐区间（起点 2001/2012/2018 各异）。
6. 行业亏损面排序/分位自算（窗口注明），输出附 chartKey、区间与数据日期；停更 key 不得外推为最新亏损面。

## 解读注意

- 亏损总额累计增长上升 = 亏损金额扩大（盈利恶化信号），方向与利润总额增长（in-0030）相反；两者是不同口径（亏损额 vs 盈利额），不得轧差推断净利润。
- 30 key 停更 2025-05，仅 12 key 更新至 2026-10-16；停更 key 的"最新"读数实为 2025-05，不得当当前亏损面。
- 日频尺度点若为前向填充，日度"变化"多为填充伪影，须重采样到月频再用。
- 窗口起点不同（2001/2012/2018），跨行业比较先对齐区间；缺号（1/3/34 为 vip_blocked）意味着本族缺总体、煤炭、汽车三个口径，总量观察用 in-0033 industrial_enterprise_loss_yoy，煤炭/汽车亏损须另寻数据。
- 门类汇总（2/10/42）与细分行业有包含关系，加总须防重复计算；行业口径与申万行业（in-0026）不可直接比较。
- 本条目 candidate，引用须标注未验证；preview 窗口不是全历史，长周期分位须另取全量数据。
