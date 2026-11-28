---
id: in-0042
type: indicator
title: 官方 PMI 系列（datahub pmi_* 族，制造业 + 综合产出 + 11 分项，共 13 key）
status: candidate
markets: [ashare]
asset_classes: [macro]
horizon: 月度发布（返回日频尺度点），宏观景气领先观察
related: [in-0039, in-0041]
formula: |
  pmi_zzy = 制造业采购经理指数(%)；pmi_zhpmi = 综合 PMI 产出指数(%)。
  11 分项：pmi_xdd 新订单 / pmi_xckdd 新出口订单 / pmi_zsdd 在手订单 / pmi_cgl 采购量 / pmi_jk 进口 /
  pmi_kc 产成品库存 / pmi_ckkc 原材料库存 / pmi_zyycl 主要原材料购进价格 / pmi_cyry 从业人员 /
  pmi_scjyyq 生产经营活动预期 / pmi_gyspss 供应商配送时间。
  PMI 为扩散指数，50 为荣枯线（通用解读标注）；分项权重与计算方法站点未声明。
  供应商配送时间指数含义逆向：配送慢=需求旺（通用知识标注推断）。
data_source: |
  legulegu data-hub 聚合探针端点 POST /api/get-aggregation-data/preview?token=<MD5(当天 YYYY-MM-DD)>，
  须带 X-CSRF-TOKEN 头（取法见 ACCESS.md），body {"requestedDataKeys":[...]}（每批 ≤20 key）；
  响应 xAxis/series/yAxisNames 与 keys 顺序对齐。本族 chartKey（=series_id 原值）glob：pmi_*，
  共 13 key（fnmatch 机械匹配 registry free_json）：pmi_cgl、pmi_ckkc、pmi_cyry、pmi_gyspss、pmi_jk、
  pmi_kc、pmi_scjyyq、pmi_xckdd、pmi_xdd、pmi_zhpmi、pmi_zsdd、pmi_zyycl、pmi_zzy。
  频率与窗口以 2026-11-28 preview 审计实测为准：全部 13 key 同组，各 2559 点 2017-02-28→2026-11-27
  （262.6 点/年≈交易日尺度 → 日频尺度）。PMI 为月度发布统计，日频尺度点推断为月度统计按日频尺度
  前向填充（推断，须采样核实）。末端 2026-11-27（审计日 2026-11-28 前 1 天），无停更；
  最新统计月覆盖到哪个月须采样核实。
  官方 PMI 与财新 PMI 样本不同（站点未声明样本细节，勿混）；pmi_zyycl 的 name 无 (%) 后缀，单位按同族推断。
  ClickHouse 映射：legulegu.series，datahub 系列 series_id=chartKey 原值（如 pmi_zzy），
  与产品页端点族的 <endpoint_slug>:<param>:<field> 约定不同（ch-legulegu-sync 管道建设中，仅引用约定）。
computation: |
  1. 按 ACCESS.md 配方取会话 cookie 与 _csrf（csrf 取 /stockdata/a-ttm-lyr 页 meta），
     token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)；
  2. POST preview，带 X-CSRF-TOKEN 头，requestedDataKeys 按 ≤20 key/批 分批（本族 13 key 单批），限速 ≤1 请求/3 秒；
  3. 解析 xAxis/series，series 与 keys 顺序对齐；restrict=true 表示无权限（本族已审计 free_json）；
  4. 按 key 落库，附 chartKey、窗口起点/末端与频率标签（日频尺度前向填充待核）；
  5. 日频尺度点用于日度分析前先采样核实是否月度前向填充，并确认最新统计月覆盖；
  6. 制造业 PMI 与综合产出、11 分项分开存储；输出附数据日期与末端说明（2026-11-27）。
unit: "%（扩散指数，registry name 标注；pmi_zyycl name 无 (%) 后缀，按同族推断）"
sources:
  - title: 乐咕乐股网：数据中心 data-hub（pmi 族 13 key，2026-11-28 逐 key preview 权限审计 free_json）
    url: https://www.legulegu.com/stockdata/data-hub
    date: 2026-11-29
  - title: 国家统计局（官方 PMI；转引，站点未声明转引路径，发布机构归属为通用知识标注推断）
    url: https://www.stats.gov.cn/
    date: 2026-11-29
intended_use: 官方制造业 PMI 与分项的景气领先观察（新订单/新出口订单看需求、库存看周期位置、购进价格看成本），与 in-0039 生产侧、in-0041 外需历史互证。
limitations: |
  candidate 未验证。PMI 为月度发布统计，日频尺度点（262.6 点/年）推断为前向填充，未采样核实；
  最新统计月覆盖须核实。preview 窗口 2017-02-28 起（2559 点），不是全历史；末端 2026-11-27，无停更。
  分项权重与计算方法站点未声明；官方 PMI 与财新 PMI 样本不同（站点未声明，勿混）。
  供应商配送时间指数逆向含义为通用知识标注推断；50 荣枯线为通用解读标注。
  站点免责声明：数据来自第三方自动采集，不保证准确。
created: 2026-11-29
updated: 2026-11-29
---

# 官方 PMI 系列（datahub pmi_* 族）

## 口径说明

- 参数化族（glob 机械匹配 registry free_json key）：`pmi_*`，共 **13 key**。
- key-name 对照（registry name 原值，全列）：

| key | 名称 |
| --- | --- |
| pmi_zzy | 中国官方pmi-制造业采购经理指数(%) |
| pmi_zhpmi | 中国官方pmi-综合pmi产出指数(%) |
| pmi_xdd | 中国官方pmi-新订单指数(%) |
| pmi_xckdd | 中国官方pmi-新出口订单指数(%) |
| pmi_zsdd | 中国官方pmi-在手订单指数(%) |
| pmi_cgl | 中国官方pmi-采购量指数(%) |
| pmi_jk | 中国官方pmi-进口指数(%) |
| pmi_kc | 中国官方pmi-产成品库存指数(%) |
| pmi_ckkc | 中国官方pmi-原材料库存指数(%) |
| pmi_zyycl | 中国官方pmi细项: 主要原材料购进价格指数 |
| pmi_cyry | 中国官方pmi-从业人员指数(%) |
| pmi_scjyyq | 中国官方pmi-生产经营活动预期指数(%) |
| pmi_gyspss | 中国官方pmi-供应商配送时间指数(%) |

- 窗口分组（2026-11-28 preview 审计实测，频率按点数/年推断）：

| 窗口组 | key | points | first→last | 频率推断 |
| --- | --- | --- | --- | --- |
| 日频尺度（全族同组） | pmi_cgl、pmi_ckkc、pmi_cyry、pmi_gyspss、pmi_jk、pmi_kc、pmi_scjyyq、pmi_xckdd、pmi_xdd、pmi_zhpmi、pmi_zsdd、pmi_zyycl、pmi_zzy | 2559 | 2017-02-28→2026-11-27 | 262.6 点/年≈交易日尺度；PMI 月度发布，推断前向填充，待核 |

- 结构：制造业 PMI（pmi_zzy）+ 综合 PMI 产出（pmi_zhpmi）+ 11 分项；综合产出覆盖制造业与非制造业（通用知识标注推断，站点未声明构成）。
- 命名陷阱：`pmi_zyycl` 的 name 无 (%) 后缀（"中国官方pmi细项: 主要原材料购进价格指数"），单位按同族扩散指数推断；
  其余 key 的 name 均带 (%)。pmi_zzy 的 description 原值为"制造业pmi(%)"。
- 50 为荣枯线（通用解读标注）：高于 50 扩张、低于 50 收缩；分项权重与计算方法站点未声明。
- 供应商配送时间指数（pmi_gyspss）含义逆向：配送慢=需求旺（通用知识标注推断），读数方向与其他分项相反，勿按同一方向解读。
- 官方 PMI 与财新 PMI 样本不同（站点未声明样本细节，勿混）；本族 name 明示"中国官方pmi"。
- ClickHouse 映射：`legulegu.series`，series_id=chartKey 原值（`pmi_zzy`、`pmi_xdd`…；
  datahub 约定，与产品页端点族约定不同，ch-legulegu-sync 管道建设中仅引用约定）。

## 计算步骤

1. 按 ACCESS.md 配方建立会话（浏览器 UA GET 页面取 cookie，csrf 取 /stockdata/a-ttm-lyr 页 `_csrf` meta），token=MD5(当天日期)。
2. POST `/api/get-aggregation-data/preview`，带 X-CSRF-TOKEN 头，13 key 单批（≤20/批），限速 ≤1 请求/3 秒。
3. 按 keys 顺序对齐 series 与 xAxis；restrict=true 表示无权限（本族已审计 free_json）；检查末端日期（2026-11-27）。
4. 按 key 存储，频率标签随 key 落库；制造业 PMI、综合产出与 11 分项分开。
5. 日频尺度点先采样核实是否月度前向填充、最新统计月覆盖到哪个月，再用于日度分析。
6. 派生观察（如新订单-产成品库存差、滚动分位）自算并注明窗口；输出附 chartKey、区间与数据日期。

## 解读注意

- PMI 是环比口径的扩散指数（通用知识标注推断），衡量"比上月好/差"的广度，不是同比增速；与 in-0039 同比口径、in-0041 进出口同比互证时须注明口径差。
- 50 荣枯线为通用解读标注：读数在 50 附近的微小波动不构成方向信号；看连续趋势优于单月读数（通用知识标注推断）。
- 新订单（pmi_xdd）可作需求领先指标、产成品库存（pmi_kc）可作供给领先指标（registry description 原值）；新出口订单（pmi_xckdd）与 in-0041 出口历史序列互证时注意后者停更 2025-07。
- 供应商配送时间指数逆向：配送变慢（指数下行）通常对应需求旺盛（通用知识标注推断），按其他分项的同向逻辑解读会得出相反结论。
- 主要原材料购进价格（pmi_zyycl）是环比扩散指数，不是价格同比；与 PPI 类同比指标不可直接比较（通用知识标注推断）。
- 日频尺度点若为月度前向填充，日度"变化"多为填充伪影，不得当日度信号；官方 PMI 与财新 PMI 勿混。
- preview 窗口 2017-02-28 起不是全历史，长周期分位须另取全量数据；本条目 candidate，引用须标注未验证。
