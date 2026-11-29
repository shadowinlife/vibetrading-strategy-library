---
id: in-0075
type: indicator
title: 港股收盘价/PE/PB系列（datahub hk_daily 族 3 key，池口径未声明，会员权限受限）
status: blocked_by_permission
markets:
- hk
asset_classes:
- equity
horizon: 日频推断（registry frequency unknown），港股估值观察
related:
- in-0012
- in-0013
- in-0004
formula: |
  hk_daily_close=港股收盘价；hk_daily_pe=港股pe；hk_daily_pb=港股pb（name 原值，description 仅"港股"）。
  池口径未声明（全市场/恒指/恒指成分推断），解锁后必须采样核实；PE/PB 口径（整体法/中位数、亏损处理）未声明。
data_source: |
  legulegu data-hub 聚合探针端点 POST /api/get-aggregation-data/preview?token=<MD5(当天 YYYY-MM-DD)>，
  须带 X-CSRF-TOKEN 头（取法见 ACCESS.md），body {"requestedDataKeys":[...]}（每批 ≤20 key）；
  响应 xAxis/series/yAxisNames 与 keys 顺序对齐。本族 chartKey（=series_id 原值）：显式 3 key：`hk_daily_close`、`hk_daily_pe`、`hk_daily_pb`，均 vip_blocked
  **权限事实（最终）**：2026-11-29 pass2 逐 key 精审，本族 3 key 均 vip_blocked，
  preview 探针返回 {"restrict":true}，匿名不可取；解锁条件=legulegu 站点会员/登录权限。
  窗口/频率未实测（vip key 无 window_facts 记录），权限开通后逐 key 实测为准，不得断言频率与历史深度。
  ClickHouse 映射：legulegu.series，datahub 系列 series_id=chartKey 原值（如 hk_daily_pe），
  与产品页端点族的 <endpoint_slug>:<param>:<field> 约定不同；管道就绪，权限开通即可加载。
computation: |
  1. （权限开通后）按 ACCESS.md 配方取会话 cookie 与 _csrf（GET /stockdata/a-ttm-lyr 取 meta），token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)，并具备会员登录态；
  2. POST preview，requestedDataKeys 按 ≤20 key/批 分批（本族 3 key 分 1 批），限速 ≤1 请求/3 秒；
  3. 解析 xAxis/series，series 与 keys 顺序对齐；若仍 restrict=true 表示权限未开通或存在 key 级权限差异，逐 key 记录，不绕权限；
  4. 按 key 落库，附 chartKey、窗口起点/末端与频率标签（开通后逐 key 实测为准）；
  5. 先采样核实池口径（与 in-0012 恒指 PE/股息率、in-0013 恒指概览交叉核对）；
  6. 核实前不得当作恒指或全市场读数引用；输出附数据日期与池核实结果。
unit: 收盘价为指数点或港元（未声明，待核）；PE/PB 为倍
sources:
- title: 乐咕乐股网：数据中心 data-hub（港股收盘价/PE/PB系列，2026-11-29 pass2 逐 key 精审 vip_blocked，preview 返回 restrict:true）
  url: https://www.legulegu.com/stockdata/data-hub
  date: '2026-11-29'
intended_use: 解锁后观察港股整体估值与价格水平，与 in-0012（恒指估值月频）、in-0013（恒指概览）组合判断港股配置价值。
limitations: |
  blocked_by_permission：缺的是 legulegu 站点会员/登录权限——2026-11-29 pass2 逐 key 精审，
  preview 探针对本族 3 key 返回 {"restrict":true}，匿名不可取；解锁条件=站点会员权限（开通后逐 key 复测为准）。
  **不得当成否定结论**：指标定义本身有效，只是本环境无数据；权限开通后即可经就绪管道加载，无需重新定义指标。
  窗口/频率/滞后未实测（vip key 无 window_facts 记录），registry frequency 多为 unknown，不得断言频率或历史深度。
  池口径未声明是本条目最大不确定性；与 in-0012（hs 页恒指 PE/股息率，月频免费）、in-0013（恒指概览）路径不同，数值须交叉核对。
  港股 PE 口径（整体法/中位数、亏损股处理）未声明；免费替代：in-0012/in-0013 产品页路径与 yfinance 恒指数据。
  站点免责声明：数据来自第三方自动采集，不保证准确。
created: '2026-11-29'
updated: '2026-11-29'
---

# 港股收盘价/PE/PB系列（datahub hk_daily 族 3 key，池口径未声明，会员权限受限）

## 口径说明

- 覆盖（机械匹配 registry key）：显式 3 key：`hk_daily_close`、`hk_daily_pe`、`hk_daily_pb`，均 vip_blocked。全量 key 以 registry.json 为准（pass2 逐 key 精审，access_status 为最终事实）。
- 与现有条目关系：in-0012/in-0013 为恒指产品页路径（b1），本族是 datahub hk_daily 聚合路径（vip），related 互链不重复定义。
- 命名：hk_daily_* 的 daily 暗示日频（推断），registry frequency unknown，须实测。
- ClickHouse 映射：`legulegu.series`，series_id=chartKey 原值（datahub 约定，与产品页 `<endpoint_slug>:<param>:<field>` 不同）；管道就绪，权限开通即可加载。

## 计算步骤

1. （权限开通后）按 ACCESS.md 配方取会话 cookie 与 _csrf（GET /stockdata/a-ttm-lyr 取 meta），token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)，并具备会员登录态；
2. POST preview，requestedDataKeys 按 ≤20 key/批 分批（本族 3 key 分 1 批），限速 ≤1 请求/3 秒；
3. 解析 xAxis/series，series 与 keys 顺序对齐；若仍 restrict=true 表示权限未开通或存在 key 级权限差异，逐 key 记录，不绕权限；
4. 按 key 落库，附 chartKey、窗口起点/末端与频率标签（开通后逐 key 实测为准）；
5. 先采样核实池口径（与 in-0012 恒指 PE/股息率、in-0013 恒指概览交叉核对）；
6. 核实前不得当作恒指或全市场读数引用；输出附数据日期与池核实结果。

## 解读注意

- 港股估值受流动性与离岸定价影响，低估值不必然回归（通用解读）；与 A 股估值（in-0005/in-0008）比较须注意 AH 结构差异。
- 池口径核实前任何"港股整体 PE"引用都是误用。
- 本条目 blocked_by_permission：缺的是站点会员权限，不是指标无效；解锁前不得引用任何数值读数，解锁后先逐 key 实测窗口/频率再使用。
- 解锁后历史分位须注明实测窗口；preview 免费窗口（如有）不是全历史，长周期分析须另取全量并核实口径。
