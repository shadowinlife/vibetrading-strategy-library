---
id: in-0040
type: indicator
title: 城镇调查失业率与工作时间系列（datahub urban_unemployment_* 族，7 key）
status: candidate
markets: [ashare]
asset_classes: [macro]
horizon: 月度统计（返回日频尺度点），就业侧宏观景气中期观察
related: [in-0039]
formula: |
  urban_unemployment_* = 城镇调查失业率系列(%)：all_city 全国 / main_city 31个大城市 /
  local 本地户籍 / not_local 外来户籍 / 16_24 16-24岁 / 25_59 25-59岁。
  调查失业率 = 失业人口 / (就业人口 + 失业人口) × 100%（registry description 原值，all_city 条；
  抽样入户调查，全国每月调查约12万户，样本每月按一定比例轮换）。
  urban_unemployment_avg_work_time_yoy = 企业就业人员周平均工作时间(小时)，不是失业率
  （key 前缀误导，以 name 为准）。key 统一带 _yoy 后缀但 name 均为水平值而非增长率，以 name 为准。
data_source: |
  legulegu data-hub 聚合探针端点 POST /api/get-aggregation-data/preview?token=<MD5(当天 YYYY-MM-DD)>，
  须带 X-CSRF-TOKEN 头（取法见 ACCESS.md），body {"requestedDataKeys":[...]}（每批 ≤20 key）；
  响应 xAxis/series/yAxisNames 与 keys 顺序对齐。本族 chartKey（=series_id 原值）glob：urban_unemployment_*，
  共 7 key（fnmatch 机械匹配 registry free_json）：urban_unemployment_16_24_yoy、urban_unemployment_25_59_yoy、
  urban_unemployment_all_city_yoy、urban_unemployment_avg_work_time_yoy、urban_unemployment_local_yoy、
  urban_unemployment_main_city_yoy、urban_unemployment_not_local_yoy。
  频率与窗口以 2026-11-28 preview 审计实测为准，按 key 分组：
  - 日频尺度 A（6 key）：urban_unemployment_all_city_yoy、urban_unemployment_main_city_yoy、
    urban_unemployment_avg_work_time_yoy、urban_unemployment_not_local_yoy、urban_unemployment_local_yoy、
    urban_unemployment_16_24_yoy 各 6200 点 2001-02-28→2026-10-16（241.9 点/年≈交易日尺度）。
    失业率/工作时间为月度发布统计，日频尺度点推断为月度统计按日频尺度前向填充（推断，须采样核实）。
  - 日频尺度 B（停更，1 key）：urban_unemployment_25_59_yoy 1841 点 2018-08-31→2025-09-12
    （261.7 点/年，日频尺度），停更/滞后 2025-09。
  调查失业率与登记失业率不同口径（通用知识标注），本族为调查口径；avg_work_time 单位为小时不是 %。
  ClickHouse 映射：legulegu.series，datahub 系列 series_id=chartKey 原值（如 urban_unemployment_all_city_yoy），
  与产品页端点族的 <endpoint_slug>:<param>:<field> 约定不同（ch-legulegu-sync 管道建设中，仅引用约定）。
computation: |
  1. 按 ACCESS.md 配方取会话 cookie 与 _csrf（csrf 取 /stockdata/a-ttm-lyr 页 meta），
     token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)；
  2. POST preview，带 X-CSRF-TOKEN 头，requestedDataKeys 按 ≤20 key/批 分批（本族 7 key 单批），限速 ≤1 请求/3 秒；
  3. 解析 xAxis/series，series 与 keys 顺序对齐；restrict=true 表示无权限（本族已审计 free_json）；
  4. 按 key 落库，附 chartKey、窗口起点/末端与频率标签（日频尺度前向填充待核）；
     urban_unemployment_25_59_yoy 标记停更/滞后 2025-09；
  5. avg_work_time 按小时单位单独存储，不与失业率序列混算；日频尺度点用于日度分析前先采样核实是否月度前向填充；
  6. 输出附数据日期与末端滞后说明（6 key 末端 2026-10-16，落后审计日 2026-11-28）。
unit: "%（城镇调查失业率系列）；小时（企业就业人员周平均工作时间）"
sources:
  - title: 乐咕乐股网：数据中心 data-hub（urban_unemployment 族 7 key，2026-11-28 逐 key preview 权限审计 free_json）
    url: https://www.legulegu.com/stockdata/data-hub
    date: 2026-11-29
  - title: 国家统计局（城镇调查失业率/周平均工作时间；registry description 明示"数据来自国家统计局"，转引路径未声明）
    url: https://www.stats.gov.cn/
    date: 2026-11-29
intended_use: 就业侧宏观景气观察（总体/大城市/户籍/年龄段失业率与周平均工作时间），与 in-0039 生产侧景气互补，供经济周期与政策预期判断。
limitations: |
  candidate 未验证。失业率/工作时间为月度发布统计，日频尺度点推断为前向填充，未采样核实。
  preview 窗口因 key 而异（6200/1841 点两组），不是全历史；6 key 末端 2026-10-16（落后审计日 2026-11-28），
  urban_unemployment_25_59_yoy 停更/滞后 2025-09（last 2025-09-12），此后 25-59 岁口径缺失。
  key 统一带 _yoy 后缀但 name 为水平值，avg_work_time 是工作时间不是失业率，误读 key 会算错口径；
  年龄段序列口径是否修订站点未声明，长序列拼接需谨慎（通用知识标注推断）。
  站点免责声明：数据来自第三方自动采集，不保证准确。
created: 2026-11-29
updated: 2026-11-29
---

# 城镇调查失业率与工作时间系列（datahub urban_unemployment_* 族）

## 口径说明

- 参数化族（glob 机械匹配 registry free_json key）：`urban_unemployment_*`，共 **7 key**。
- key-name 对照（registry name 原值）：

| key | 名称 |
| --- | --- |
| urban_unemployment_all_city_yoy | 全国城镇调查失业率(%) |
| urban_unemployment_main_city_yoy | 31个大城市城镇调查失业率(%) |
| urban_unemployment_avg_work_time_yoy | 企业就业人员周平均工作时间(小时) |
| urban_unemployment_not_local_yoy | 全国外来户籍人口城镇调查失业率(%) |
| urban_unemployment_local_yoy | 全国本地户籍人口城镇调查失业率(%) |
| urban_unemployment_16_24_yoy | 全国16-24岁人口城镇调查失业率(%) |
| urban_unemployment_25_59_yoy | 全国25-59岁人口城镇调查失业率(%) |

- 窗口分组（2026-11-28 preview 审计实测，频率按点数/年推断）：

| 窗口组 | key | points | first→last | 频率推断 |
| --- | --- | --- | --- | --- |
| 日频尺度 A | urban_unemployment_all_city_yoy、urban_unemployment_main_city_yoy、urban_unemployment_avg_work_time_yoy、urban_unemployment_not_local_yoy、urban_unemployment_local_yoy、urban_unemployment_16_24_yoy | 6200 | 2001-02-28→2026-10-16 | 241.9 点/年≈交易日尺度；月度发布统计，推断前向填充，待核 |
| 日频尺度 B（停更） | urban_unemployment_25_59_yoy | 1841 | 2018-08-31→2025-09-12 | 261.7 点/年，日频尺度；停更/滞后 2025-09 |

- 命名陷阱一：key 统一带 `_yoy` 后缀，但 name 全部是水平值（失业率 % / 工作时间小时），不是同比增长率，以 name 为准。
- 命名陷阱二：`urban_unemployment_avg_work_time_yoy` 是企业就业人员周平均工作时间（小时），不是失业率；
  key 前缀 urban_unemployment_ 误导，单位与解读均按 name。
- 调查失业率口径（registry description 原值，all_city 条）：抽样入户调查，城镇常住人口，全国每月调查约12万户，
  样本每月按一定比例轮换；调查失业率=失业人口/(就业人口+失业人口)。调查失业率与登记失业率不同口径（通用知识标注），勿混。
- 年龄段序列（16-24/25-59）口径是否修订站点未声明，长序列拼接需谨慎（通用知识标注推断）。
- ClickHouse 映射：`legulegu.series`，series_id=chartKey 原值（`urban_unemployment_all_city_yoy`…；
  datahub 约定，与产品页端点族约定不同，ch-legulegu-sync 管道建设中仅引用约定）。

## 计算步骤

1. 按 ACCESS.md 配方建立会话（浏览器 UA GET 页面取 cookie，csrf 取 /stockdata/a-ttm-lyr 页 `_csrf` meta），token=MD5(当天日期)。
2. POST `/api/get-aggregation-data/preview`，带 X-CSRF-TOKEN 头，7 key 单批（≤20/批），限速 ≤1 请求/3 秒。
3. 按 keys 顺序对齐 series 与 xAxis；restrict=true 表示无权限（本族已审计 free_json）；检查末端日期（6 key 末端 2026-10-16）。
4. 按 key 存储，频率标签随 key 落库；urban_unemployment_25_59_yoy 标记停更/滞后 2025-09，不参与 2025-09 之后的比较。
5. avg_work_time 按小时单位单独存储；日频尺度点先采样核实是否月度前向填充，再用于日度分析。
6. 派生观察（如户籍/年龄段差值、滚动分位）自算并注明窗口；输出附 chartKey、区间与数据日期。

## 解读注意

- 失业率是滞后/同步的就业侧指标，与 in-0039 生产侧景气互补；单月读数受季节性与样本轮换影响，看趋势优于看单点（通用知识标注推断）。
- 周平均工作时间与失业率方向含义不同：工时上升可能伴随失业率上升（企业以加班替代扩员），两者须并列解读不得互替（通用知识标注推断）。
- 16-24 岁失业率波动与绝对水平显著高于总体，跨年龄段比较须注明口径；25-59 岁序列停更/滞后 2025-09（last 2025-09-12），此后该口径缺失，不得静默填充。
- 日频尺度点若为月度前向填充，日度"变化"多为填充伪影，不得当日度信号。
- 6 key 末端 2026-10-16，落后审计日 2026-11-28；preview 窗口（2001/2018 起）不是全历史，长周期分位须另取全量数据。
- 本条目 candidate，引用须标注未验证。
