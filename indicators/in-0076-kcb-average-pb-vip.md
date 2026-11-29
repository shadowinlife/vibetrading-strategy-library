---
id: in-0076
type: indicator
title: 科创板平均市净率（datahub kcb_pb 1 key，会员权限受限）
status: blocked_by_permission
markets:
- ashare
asset_classes:
- equity
horizon: 日频推断（registry frequency unknown），科创板估值观察
related:
- in-0050
- in-0008
formula: |
  kcb_pb=科创板平均市净率（name 原值）。平均口径（整体法/算术平均/亏损剔除）站点未声明（推断为板块平均值，参照 in-0050 交易所平均估值族）。
data_source: |
  legulegu data-hub 聚合探针端点 POST /api/get-aggregation-data/preview?token=<MD5(当天 YYYY-MM-DD)>，
  须带 X-CSRF-TOKEN 头（取法见 ACCESS.md），body {"requestedDataKeys":[...]}（每批 ≤20 key）；
  响应 xAxis/series/yAxisNames 与 keys 顺序对齐。本族 chartKey（=series_id 原值）：显式 1 key：`kcb_pb`，vip_blocked
  **权限事实（最终）**：2026-11-29 pass2 逐 key 精审，本族 1 key 均 vip_blocked，
  preview 探针返回 {"restrict":true}，匿名不可取；解锁条件=legulegu 站点会员/登录权限。
  窗口/频率未实测（vip key 无 window_facts 记录），权限开通后逐 key 实测为准，不得断言频率与历史深度。
  ClickHouse 映射：legulegu.series，datahub 系列 series_id=chartKey 原值（如 kcb_pb），
  与产品页端点族的 <endpoint_slug>:<param>:<field> 约定不同；管道就绪，权限开通即可加载。
computation: |
  1. （权限开通后）按 ACCESS.md 配方取会话 cookie 与 _csrf（GET /stockdata/a-ttm-lyr 取 meta），token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)，并具备会员登录态；
  2. POST preview，requestedDataKeys 按 ≤20 key/批 分批（本族 1 key 分 1 批），限速 ≤1 请求/3 秒；
  3. 解析 xAxis/series，series 与 keys 顺序对齐；若仍 restrict=true 表示权限未开通或存在 key 级权限差异，逐 key 记录，不绕权限；
  4. 按 key 落库，附 chartKey、窗口起点/末端与频率标签（开通后逐 key 实测为准）；
  5. 与 in-0050 kcb_pe（免费）组合成科创板 PE/PB 对；先采样核实平均口径与池范围；
  6. 输出附数据日期与口径未声明说明。
unit: 倍（PB，无量纲）
sources:
- title: 乐咕乐股网：数据中心 data-hub（科创板平均市净率，2026-11-29 pass2 逐 key 精审 vip_blocked，preview 返回 restrict:true）
  url: https://www.legulegu.com/stockdata/data-hub
  date: '2026-11-29'
intended_use: 解锁后观察科创板整体 PB 估值，与 in-0050 免费 kcb_pe 组合判断科创板估值水平（PE/PB 对）。
limitations: |
  blocked_by_permission：缺的是 legulegu 站点会员/登录权限——2026-11-29 pass2 逐 key 精审，
  preview 探针对本族 1 key 返回 {"restrict":true}，匿名不可取；解锁条件=站点会员权限（开通后逐 key 复测为准）。
  **不得当成否定结论**：指标定义本身有效，只是本环境无数据；权限开通后即可经就绪管道加载，无需重新定义指标。
  窗口/频率/滞后未实测（vip key 无 window_facts 记录），registry frequency 多为 unknown，不得断言频率或历史深度。
  in-0050 已覆盖 kcb_pe（free_json）与交易所平均估值族，本 key 是其 PB 缺口补充，related 互链不重复定义。
  平均口径与池范围（含停牌/新股与否）未声明；科创板亏损股占比高，PE 失真时 PB 更稳（通用解读），但负净资产处理未声明。
  站点免责声明：数据来自第三方自动采集，不保证准确。
created: '2026-11-29'
updated: '2026-11-29'
---

# 科创板平均市净率（datahub kcb_pb 1 key，会员权限受限）

## 口径说明

- 覆盖（机械匹配 registry key）：显式 1 key：`kcb_pb`，vip_blocked。全量 key 以 registry.json 为准（pass2 逐 key 精审，access_status 为最终事实）。
- 与现有条目关系：in-0050（交易所/市场板块平均估值，免费 17 key 含 kcb_pe）；本 key 为科创板 PB 会员受限补集。
- 命名：kcb_pb 与 in-0050 kcb_pe 同族命名（kcb=科创板）。
- ClickHouse 映射：`legulegu.series`，series_id=chartKey 原值（datahub 约定，与产品页 `<endpoint_slug>:<param>:<field>` 不同）；管道就绪，权限开通即可加载。

## 计算步骤

1. （权限开通后）按 ACCESS.md 配方取会话 cookie 与 _csrf（GET /stockdata/a-ttm-lyr 取 meta），token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)，并具备会员登录态；
2. POST preview，requestedDataKeys 按 ≤20 key/批 分批（本族 1 key 分 1 批），限速 ≤1 请求/3 秒；
3. 解析 xAxis/series，series 与 keys 顺序对齐；若仍 restrict=true 表示权限未开通或存在 key 级权限差异，逐 key 记录，不绕权限；
4. 按 key 落库，附 chartKey、窗口起点/末端与频率标签（开通后逐 key 实测为准）；
5. 与 in-0050 kcb_pe（免费）组合成科创板 PE/PB 对；先采样核实平均口径与池范围；
6. 输出附数据日期与口径未声明说明。

## 解读注意

- 科创板 PB 高企须结合研发资本化与盈利周期解读（通用解读）；与主板 PB（in-0008/in-0050）比较须注意板块结构差异。
- 本条目 blocked_by_permission：缺的是站点会员权限，不是指标无效；解锁前不得引用任何数值读数，解锁后先逐 key 实测窗口/频率再使用。
- 解锁后历史分位须注明实测窗口；preview 免费窗口（如有）不是全历史，长周期分析须另取全量并核实口径。
