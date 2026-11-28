---
id: in-0039
type: indicator
title: 发电量与货运量景气系列（datahub 显式 10 key，同比/累计增长 + CCFI 运价指数）
status: candidate
markets: [ashare]
asset_classes: [macro]
horizon: 月度统计（返回日频尺度点），宏观景气中期观察
related: [in-0026]
formula: |
  发电量：electric_energy_yoy = 发电量同比增长(%)；accumulated_electric_energy_yoy = 发电量累计增长(%)
  （key 带 yoy 后缀但 name 为累计增长，以 name 为准）。
  货运量：good_transported_of_all_yoy 总量 / good_transported_of_train_yoy 铁路 / good_transported_of_aviation_yoy 民航 /
  good_transported_of_high_way_yoy 公路 / good_transported_of_water_yoy 水运，均为同比增长(%)；
  good_transported_of_train_lj_yoy 铁路累计增长(%) / good_transported_of_high_lj_yoy 公路累计增长(%)（lj=累计，按 name 标注）。
  china_containerized_freight_index = 中国出口集装箱运价综合指数 CCFI（指数点，运价指数不是货运量）。
  同比 = 当月与上年同月比；累计增长 = 年初至当月累计与上年同期累计比（通用知识标注推断，站点未声明计算公式）。
data_source: |
  legulegu data-hub 聚合探针端点 POST /api/get-aggregation-data/preview?token=<MD5(当天 YYYY-MM-DD)>，
  须带 X-CSRF-TOKEN 头（取法见 ACCESS.md），body {"requestedDataKeys":[...]}（每批 ≤20 key）；
  响应 xAxis/series/yAxisNames 与 keys 顺序对齐。本族为显式 key 列表（无 glob），共 10 key：
  accumulated_electric_energy_yoy、electric_energy_yoy、china_containerized_freight_index、
  good_transported_of_all_yoy、good_transported_of_train_yoy、good_transported_of_train_lj_yoy、
  good_transported_of_aviation_yoy、good_transported_of_high_lj_yoy、good_transported_of_high_way_yoy、
  good_transported_of_water_yoy。
  频率与窗口以 2026-11-28 preview 审计实测为准，按 key 分组：
  - 日频尺度 A（9 key）：accumulated_electric_energy_yoy、electric_energy_yoy、china_containerized_freight_index、
    good_transported_of_all_yoy、good_transported_of_train_yoy、good_transported_of_train_lj_yoy、
    good_transported_of_aviation_yoy、good_transported_of_high_lj_yoy、good_transported_of_high_way_yoy
    各 6200 点 2001-02-28→2026-10-16（241.9 点/年≈交易日尺度）。发电量/货运量为月度发布统计，
    日频尺度点推断为月度统计按日频尺度前向填充（推断，须采样核实）；CCFI 发布频率站点未声明，填充方式同样待核。
  - 日频尺度 B（停更，1 key）：good_transported_of_water_yoy 1841 点 2018-08-31→2025-09-12
    （261.7 点/年，日频尺度），停更/滞后 2025-09。
  同比与累计增长口径区分以 registry name 为准（lj=累计）；CCFI 是运价指数（出口景气代理）不是货运量。
  ClickHouse 映射：legulegu.series，datahub 系列 series_id=chartKey 原值（如 electric_energy_yoy、
  good_transported_of_train_lj_yoy），与产品页端点族的 <endpoint_slug>:<param>:<field> 约定不同
  （ch-legulegu-sync 管道建设中，仅引用约定）。
computation: |
  1. 按 ACCESS.md 配方取会话 cookie 与 _csrf（csrf 取 /stockdata/a-ttm-lyr 页 meta），
     token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)；
  2. POST preview，带 X-CSRF-TOKEN 头，requestedDataKeys 按 ≤20 key/批 分批（本族 10 key 单批），限速 ≤1 请求/3 秒；
  3. 解析 xAxis/series，series 与 keys 顺序对齐；restrict=true 表示无权限（本族已审计 free_json）；
  4. 按 key 落库，附 chartKey、窗口起点/末端与频率标签（日频尺度前向填充待核）；
     good_transported_of_water_yoy 标记停更/滞后 2025-09；
  5. 同比与累计增长序列分开存储不混用；日频尺度点用于日度分析前先采样核实是否月度前向填充；
  6. 输出附数据日期与末端滞后说明（9 key 末端 2026-10-16，落后审计日 2026-11-28）。
unit: "%（发电量/货运量同比与累计增长）；指数点（CCFI 运价指数）"
sources:
  - title: 乐咕乐股网：数据中心 data-hub（发电量/货运量族 10 key，2026-11-28 逐 key preview 权限审计 free_json）
    url: https://www.legulegu.com/stockdata/data-hub
    date: 2026-11-29
  - title: 国家统计局（发电量/货运量；货运量 key name 带"-国家统计局"标注，发电量归属为通用知识标注推断；转引，站点未声明转引路径）
    url: https://www.stats.gov.cn/
    date: 2026-11-29
  - title: 上海航运交易所（中国出口集装箱运价综合指数 CCFI；转引，站点未声明转引路径，发布机构归属为通用知识标注推断）
    url: https://www.sse.net.cn/
    date: 2026-11-29
intended_use: 发电量与货运量同比/累计增长及出口集装箱运价（CCFI）的生产侧宏观景气观察，供经济周期位置判断（与 in-0026 中观景气互补）。
limitations: |
  candidate 未验证。发电量/货运量为月度发布统计，日频尺度点推断为前向填充，未采样核实；
  CCFI 发布频率与计算方法站点未声明。preview 窗口因 key 而异（6200/1841 点两组），不是全历史；
  9 key 末端 2026-10-16（落后审计日 2026-11-28），good_transported_of_water_yoy 停更/滞后 2025-09
  （last 2025-09-12），此后水运口径缺失。同比/累计增长口径区分依赖 name 标注，站点未声明计算公式；
  货运量统计口径修订站点未声明，长序列拼接需谨慎。
  站点免责声明：数据来自第三方自动采集，不保证准确。
created: 2026-11-29
updated: 2026-11-29
---

# 发电量与货运量景气系列（datahub 显式 10 key）

## 口径说明

- 显式 key 列表（无 glob，机械对照 registry free_json），共 **10 key**。
- key-name 对照（registry name 原值）：

| key | 名称 |
| --- | --- |
| accumulated_electric_energy_yoy | 发电量累计增长(%) |
| electric_energy_yoy | 发电量同比增长(%) |
| china_containerized_freight_index | 中国出口集装箱运价综合指数 |
| good_transported_of_all_yoy | 货运量同比增长(%)-国家统计局 |
| good_transported_of_train_yoy | 铁路货运量同比增长(%)-国家统计局 |
| good_transported_of_train_lj_yoy | 铁路货运量累计增长(%)-国家统计局 |
| good_transported_of_aviation_yoy | 民航货运量同比增长(%)-国家统计局 |
| good_transported_of_high_lj_yoy | 公路货运量累计增长(%)-国家统计局 |
| good_transported_of_high_way_yoy | 公路货运量同比增长(%)-国家统计局 |
| good_transported_of_water_yoy | 水运货运量同比增长(%)-国家统计局 |

- 窗口分组（2026-11-28 preview 审计实测，频率按点数/年推断）：

| 窗口组 | key | points | first→last | 频率推断 |
| --- | --- | --- | --- | --- |
| 日频尺度 A | accumulated_electric_energy_yoy、electric_energy_yoy、china_containerized_freight_index、good_transported_of_all_yoy、good_transported_of_train_yoy、good_transported_of_train_lj_yoy、good_transported_of_aviation_yoy、good_transported_of_high_lj_yoy、good_transported_of_high_way_yoy | 6200 | 2001-02-28→2026-10-16 | 241.9 点/年≈交易日尺度；发电量/货运量月度发布，推断前向填充，待核 |
| 日频尺度 B（停更） | good_transported_of_water_yoy | 1841 | 2018-08-31→2025-09-12 | 261.7 点/年，日频尺度；停更/滞后 2025-09 |

- 命名陷阱：yoy 后缀不等于全部同比——accumulated_electric_energy_yoy 的 name 是"发电量累计增长(%)"；
  lj=累计（train_lj 铁路累计、high_lj 公路累计），high_lj 与 high_way 同为公路，前者累计后者同比。一律以 name 为准。
- 同比 vs 累计增长：同比为当月与上年同月比，累计增长为年初至当月累计与上年同期累计比（通用知识标注推断，站点未声明计算公式）；
  累计增长年初基数小、波动大，两者不可混用。
- CCFI 是运价指数（出口景气代理）不是货运量：registry description 原值述其由上海航运交易所发布，
  综合中国到日本、欧洲、美西、美东、韩国、东南亚、地中海、澳新、南非、南美、东西非、波红等航线运价；
  发布频率与计算方法站点未声明。
- ClickHouse 映射：`legulegu.series`，series_id=chartKey 原值（`electric_energy_yoy`、`china_containerized_freight_index`…；
  datahub 约定，与产品页端点族约定不同，ch-legulegu-sync 管道建设中仅引用约定）。

## 计算步骤

1. 按 ACCESS.md 配方建立会话（浏览器 UA GET 页面取 cookie，csrf 取 /stockdata/a-ttm-lyr 页 `_csrf` meta），token=MD5(当天日期)。
2. POST `/api/get-aggregation-data/preview`，带 X-CSRF-TOKEN 头，10 key 单批（≤20/批），限速 ≤1 请求/3 秒。
3. 按 keys 顺序对齐 series 与 xAxis；restrict=true 表示无权限（本族已审计 free_json）；检查末端日期（9 key 末端 2026-10-16）。
4. 按 key 存储，频率标签随 key 落库；good_transported_of_water_yoy 标记停更/滞后 2025-09，不参与 2025-09 之后的比较。
5. 日频尺度点先采样核实是否月度统计前向填充，再用于日度分析；同比/累计增长分开存储。
6. 派生观察（如滚动分位、运输方式结构对比）自算并注明窗口；输出附 chartKey、区间与数据日期。

## 解读注意

- 发电量/货运量是生产侧景气代理，与 in-0026 中观盈利景气互补；单指标读数不构成买卖依据。
- CCFI 是运价不是运量：运价上行可能来自供给侧（运力、停航、绕航）因素，不能直接等同出口货量增长（通用知识标注推断）。
- 同比与累计增长口径不同，同图混用会制造虚假背离；累计增长在年初的跳变多为基数效应。
- 日频尺度点若为月度前向填充，日度"变化"多为填充伪影，不得当日度信号。
- good_transported_of_water_yoy 停更/滞后 2025-09（last 2025-09-12），此后水运口径缺失，分运输方式对比须注明缺口，不得静默填充。
- 9 key 末端 2026-10-16，落后审计日 2026-11-28；preview 窗口（2001/2018 起）不是全历史，长周期分位须另取全量数据。
- 本条目 candidate，引用须标注未验证。
