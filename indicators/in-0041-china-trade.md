---
id: in-0041
type: indicator
title: 进出口总值系列（datahub 显式 14 key，当期/累计/同比/累计增长/差额，全族停更 2025-07）
status: candidate
markets: [ashare]
asset_classes: [macro]
horizon: 月频，全族停更/滞后 2025-07，仅供历史比较
related: [in-0039]
formula: |
  当期值(千美元)：import_export_volume 进出口总值 / export_volume 出口总值 / import_volume 进口总值 /
  dif_volume 进出口差额。
  累计值(千美元)：accumulated_impor_export_volume 进出口总值（站点原拼写，照抄）/ accumulated_export_volume 出口总值 /
  accumulated_import_volume 进口总值 / accumulated_dif_volume 进出口差额。
  同比(%)：import_export_volume_yoy / export_volume_yoy / import_volume_yoy（当月与上年同月比，description 原值）。
  累计增长(%)：accumulated_import_export_volume_yoy / accumulated_export_volume_yoy / accumulated_import_volume_yoy。
  差额 = 出口 - 进口，正值为顺差（通用知识标注推断，站点未声明方向）；累计值 = 年初至当月累计（按 name 推断）。
data_source: |
  legulegu data-hub 聚合探针端点 POST /api/get-aggregation-data/preview?token=<MD5(当天 YYYY-MM-DD)>，
  须带 X-CSRF-TOKEN 头（取法见 ACCESS.md），body {"requestedDataKeys":[...]}（每批 ≤20 key）；
  响应 xAxis/series/yAxisNames 与 keys 顺序对齐。本族为显式 key 列表（无 glob），共 14 key：
  accumulated_export_volume_yoy、import_export_volume_yoy、import_volume_yoy、export_volume_yoy、
  accumulated_dif_volume、accumulated_import_export_volume_yoy、import_export_volume、dif_volume、
  accumulated_export_volume、accumulated_impor_export_volume、accumulated_import_volume、
  accumulated_import_volume_yoy、export_volume、import_volume。
  频率与窗口以 2026-11-28 preview 审计实测为准，按 key 分组：
  - 月频 A（10 key）：accumulated_export_volume_yoy、import_export_volume_yoy、import_volume_yoy、
    export_volume_yoy、accumulated_dif_volume、accumulated_import_export_volume_yoy、import_export_volume、
    dif_volume、accumulated_export_volume、accumulated_impor_export_volume
    各 295 点 2001-01-31→2025-07-31（12.0 点/年≈12 月/年 → 月频），停更/滞后 2025-07。
  - 月频 B（4 key）：accumulated_import_volume、accumulated_import_volume_yoy、export_volume、import_volume
    各 199 点 2008-12-31→2025-07-31（12.0 点/年 → 月频），停更/滞后 2025-07。
  **全部 14 key 末端 2025-07-31，全族停更/滞后 2025-07**（落后审计日 2026-11-28 约 16 个月），
  不得作为当前进出口景气依据。金额单位千美元（name 明示）；海关按月发布，初步结果发布后仍可能修订，
  具体以海关最新公布为准（registry description 原值）。
  ClickHouse 映射：legulegu.series，datahub 系列 series_id=chartKey 原值（如 import_export_volume、
  accumulated_impor_export_volume 原拼写照抄），与产品页端点族的 <endpoint_slug>:<param>:<field> 约定不同
  （ch-legulegu-sync 管道建设中，仅引用约定）。
computation: |
  1. 按 ACCESS.md 配方取会话 cookie 与 _csrf（csrf 取 /stockdata/a-ttm-lyr 页 meta），
     token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)；
  2. POST preview，带 X-CSRF-TOKEN 头，requestedDataKeys 按 ≤20 key/批 分批（本族 14 key 单批），限速 ≤1 请求/3 秒；
  3. 解析 xAxis/series，series 与 keys 顺序对齐；restrict=true 表示无权限（本族已审计 free_json）；
  4. 按 key 落库，附 chartKey、窗口起点/末端与月频标签；全部 14 key 标记停更/滞后 2025-07；
  5. 当期值/累计值/同比/累计增长/差额五类口径分开存储；千美元与 % 单位分开，不混算；
  6. 输出附数据日期与停更说明（末端 2025-07-31）；2025-07 之后的进出口观察须另寻数据源。
unit: "千美元（当期值/累计值/差额）；%（同比/累计增长）"
sources:
  - title: 乐咕乐股网：数据中心 data-hub（进出口族 14 key，2026-11-28 逐 key preview 权限审计 free_json）
    url: https://www.legulegu.com/stockdata/data-hub
    date: 2026-11-29
  - title: 海关总署（进出口数据；registry description 明示"数据来源于海关总署"，转引，站点未声明转引路径）
    url: http://www.customs.gov.cn/
    date: 2026-11-29
intended_use: 2001/2008–2025-07 区间的进出口金额、同比/累计增长与顺差历史比较，供外需周期复盘（与 in-0039 货运/运价景气互证）；停更后不作当前景气判断。
limitations: |
  candidate 未验证。**全部 14 key 末端 2025-07-31，全族停更/滞后 2025-07**，落后审计日 2026-11-28 约 16 个月，
  不得作为当前进出口景气依据。preview 窗口因 key 而异（295/199 点两组，2001/2008 起），不是全历史。
  海关初步数据发布后仍可能修订（description 原值），站点快照与海关最新公布可能不一致；
  历史比较需注意价格、基数和统计口径变化（description 原值）。差额方向（出口-进口）为通用知识标注推断，站点未声明；
  key 拼写 accumulated_impor_export_volume 为站点原值（import 缺 t），照抄不得"纠正"，否则取数失败。
  站点免责声明：数据来自第三方自动采集，不保证准确。
created: 2026-11-29
updated: 2026-11-29
---

# 进出口总值系列（datahub 显式 14 key，全族停更 2025-07）

## 口径说明

- 显式 key 列表（无 glob，机械对照 registry free_json），共 **14 key**。
- **停更警示：全部 14 key 末端 2025-07-31，停更/滞后 2025-07**，落后审计日 2026-11-28 约 16 个月；
  本族只能用于历史区间比较，不能回答"当前外需如何"。
- 五类口径对照（registry name 原值）：

| 口径 | key | 名称 |
| --- | --- | --- |
| 当期值 | import_export_volume | 进出口总值当期值(千美元) |
| 当期值 | export_volume | 出口总值当期值(千美元) |
| 当期值 | import_volume | 进口总值当期值(千美元) |
| 当期值 | dif_volume | 进出口差额当期值(千美元) |
| 累计值 | accumulated_impor_export_volume | 进出口总值累计值(千美元) |
| 累计值 | accumulated_export_volume | 出口总值累计值(千美元) |
| 累计值 | accumulated_import_volume | 进口总值累计值(千美元) |
| 累计值 | accumulated_dif_volume | 进出口差额累计值(千美元) |
| 同比 | import_export_volume_yoy | 进出口总值同比增长(%) |
| 同比 | export_volume_yoy | 出口总值同比增长(%) |
| 同比 | import_volume_yoy | 进口总值同比增长(%) |
| 累计增长 | accumulated_import_export_volume_yoy | 进出口总值累计增长(%) |
| 累计增长 | accumulated_export_volume_yoy | 出口总值累计增长(%) |
| 累计增长 | accumulated_import_volume_yoy | 进口总值累计增长(%) |

- 差额（顺差）口径：dif_volume 当期 / accumulated_dif_volume 累计；差额=出口-进口、正值为顺差
  （通用知识标注推断，站点未声明方向）。同比=当月与上年同月比（export_volume_yoy description 原值）；
  累计值/累计增长为年初至当月口径（按 name 推断）。
- 窗口分组（2026-11-28 preview 审计实测，频率按点数/年推断）：

| 窗口组 | key | points | first→last | 频率推断 |
| --- | --- | --- | --- | --- |
| 月频 A（停更） | accumulated_export_volume_yoy、import_export_volume_yoy、import_volume_yoy、export_volume_yoy、accumulated_dif_volume、accumulated_import_export_volume_yoy、import_export_volume、dif_volume、accumulated_export_volume、accumulated_impor_export_volume | 295 | 2001-01-31→2025-07-31 | 12.0 点/年≈12 月/年 → 月频；停更/滞后 2025-07 |
| 月频 B（停更） | accumulated_import_volume、accumulated_import_volume_yoy、export_volume、import_volume | 199 | 2008-12-31→2025-07-31 | 12.0 点/年 → 月频；停更/滞后 2025-07 |

- 命名陷阱：`accumulated_impor_export_volume` 为站点原拼写（import 缺 t），照抄不得"纠正"；
  与之配对的同比 key 却是完整拼写 `accumulated_import_export_volume_yoy`，两者不是同一字符串前缀关系，按显式列表取数。
- 金额单位千美元（name 明示），不是亿美元/人民币；海关按月发布，初步结果发布后仍可能修订，
  具体以海关最新公布为准（registry description 原值）。
- ClickHouse 映射：`legulegu.series`，series_id=chartKey 原值（`import_export_volume`、
  `accumulated_impor_export_volume` 原拼写照抄；datahub 约定，与产品页端点族约定不同，ch-legulegu-sync 管道建设中仅引用约定）。

## 计算步骤

1. 按 ACCESS.md 配方建立会话（浏览器 UA GET 页面取 cookie，csrf 取 /stockdata/a-ttm-lyr 页 `_csrf` meta），token=MD5(当天日期)。
2. POST `/api/get-aggregation-data/preview`，带 X-CSRF-TOKEN 头，14 key 单批（≤20/批），限速 ≤1 请求/3 秒。
3. 按 keys 顺序对齐 series 与 xAxis；restrict=true 表示无权限（本族已审计 free_json）；核对末端日期=2025-07-31（全族停更）。
4. 按 key 存储，月频标签与停更标记随 key 落库；当期值/累计值/同比/累计增长/差额五类口径分开。
5. 千美元金额与 % 增长率分开存储不混算；差额序列单独标注方向推断（出口-进口）。
6. 派生观察（如顺差滚动累计、进出口增速差）自算并注明窗口；输出附 chartKey、区间与停更说明。

## 解读注意

- 全族停更/滞后 2025-07（末端 2025-07-31）：任何"最新外需"结论都不得引用本族；2025-07 之后须另寻数据源并标注口径差异。
- 当期值与累计值、同比与累计增长是四套不同口径：累计增长年初基数小、波动大，同比含春节错位效应（通用知识标注推断），同图混用会制造虚假信号。
- 千美元计价的名义金额含价格与汇率因素，金额增长不等于实物量增长；与 in-0039 货运量（实物量同比）互证时须注明口径差。
- 海关初步数据会修订（description 原值），站点快照可能滞后于修订值；历史比较注意价格、基数和统计口径变化（description 原值）。
- 两组窗口起点不同（2001/2008），进口当期/累计序列 2008-12 起才有，跨序列比较须先对齐区间。
- preview 窗口不是全历史；本条目 candidate，引用须标注未验证。
