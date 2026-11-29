---
id: in-0056
type: indicator
title: 申万行业指数收盘价系列（datahub sw_close 族 162 key，一级+二级行业，会员权限受限）
status: blocked_by_permission
markets:
- ashare
asset_classes:
- equity
- industry
- index
horizon: 日频推断（registry frequency unknown），行业趋势与轮动观察
related:
- in-0043
- in-0057
- in-0058
- in-0069
formula: |
  申万行业指数收盘价（name 原值"申万行业:XX指数收盘价"），指数点。
  参数维度：申万一级+二级行业代码，共 162 个（一级 31 + 二级 131，二级代码集合以 registry 为准，不假设申万二级全集）。
  指数编制方法（成分/加权）为申万宏源指数口径（推断），站点转引路径未声明；复权方式未声明。
data_source: |
  legulegu data-hub 聚合探针端点 POST /api/get-aggregation-data/preview?token=<MD5(当天 YYYY-MM-DD)>，
  须带 X-CSRF-TOKEN 头（取法见 ACCESS.md），body {"requestedDataKeys":[...]}（每批 ≤20 key）；
  响应 xAxis/series/yAxisNames 与 keys 顺序对齐。本族 chartKey（=series_id 原值）：glob `sw_close_*.si`，共 **162 key**，均 vip_blocked
  **权限事实（最终）**：2026-11-29 pass2 逐 key 精审，本族 162 key 均 vip_blocked，
  preview 探针返回 {"restrict":true}，匿名不可取；解锁条件=legulegu 站点会员/登录权限。
  窗口/频率未实测（vip key 无 window_facts 记录），权限开通后逐 key 实测为准，不得断言频率与历史深度。
  ClickHouse 映射：legulegu.series，datahub 系列 series_id=chartKey 原值（如 sw_close_801010.si、sw_close_801150.si），
  与产品页端点族的 <endpoint_slug>:<param>:<field> 约定不同；管道就绪，权限开通即可加载。
computation: |
  1. （权限开通后）按 ACCESS.md 配方取会话 cookie 与 _csrf（GET /stockdata/a-ttm-lyr 取 meta），token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)，并具备会员登录态；
  2. POST preview，requestedDataKeys 按 ≤20 key/批 分批（本族 162 key 分 9 批），限速 ≤1 请求/3 秒；
  3. 解析 xAxis/series，series 与 keys 顺序对齐；若仍 restrict=true 表示权限未开通或存在 key 级权限差异，逐 key 记录，不绕权限；
  4. 按 key 落库，附 chartKey、窗口起点/末端与频率标签（开通后逐 key 实测为准）；
  5. 按行业代码落库并附行业名与层级标签（一级/二级按代码段区分，须与 registry name 核对）；
  6. 收益率计算前先核实复权方式（价格指数/全收益指数未声明）；输出附数据日期与口径未声明说明。
unit: 指数点
sources:
- title: 乐咕乐股网：数据中心 data-hub（申万行业指数收盘价系列，2026-11-29 pass2 逐 key 精审 vip_blocked，preview 返回 restrict:true）
  url: https://www.legulegu.com/stockdata/data-hub
  date: '2026-11-29'
intended_use: 解锁后观察申万行业指数趋势与相对强弱，供行业轮动、景气价格验证（与 in-0055 估值、in-0058 拥挤度组合）。
limitations: |
  blocked_by_permission：缺的是 legulegu 站点会员/登录权限——2026-11-29 pass2 逐 key 精审，
  preview 探针对本族 162 key 返回 {"restrict":true}，匿名不可取；解锁条件=站点会员权限（开通后逐 key 复测为准）。
  **不得当成否定结论**：指标定义本身有效，只是本环境无数据；权限开通后即可经就绪管道加载，无需重新定义指标。
  窗口/频率/滞后未实测（vip key 无 window_facts 记录），registry frequency 多为 unknown，不得断言频率或历史深度。
  行业指数编制/复权方式未声明，收益率与跨源比较前必须先核实；二级行业仅 131 个（非申万二级全集推断），行业覆盖缺口以 registry 为准。
  与 in-0043（A股宽基指数收盘）、in-0069（中证指数收盘）池不同，不重复编制。
  站点免责声明：数据来自第三方自动采集，不保证准确。
created: '2026-11-29'
updated: '2026-11-29'
---

# 申万行业指数收盘价系列（datahub sw_close 族 162 key，一级+二级行业，会员权限受限）

## 口径说明

- 覆盖（机械匹配 registry key）：glob `sw_close_*.si`，共 **162 key**，均 vip_blocked。全量 key 以 registry.json 为准（pass2 逐 key 精审，access_status 为最终事实）。
- 参数表摘要：一级 31 行业代码表同 in-0055；二级 131 个（如 801011 林业ⅱ、801014 饲料、801081 半导体、801125 白酒ⅱ、801735 光伏设备、801782 国有大型银行ⅱ 等，name 带"ⅱ"后缀为站点原值），全量以 registry 为准。
- 与现有条目关系：in-0043 覆盖 A 股宽基/风格指数收盘（index_* 免费族），本族是申万行业指数，参数维度不同，related 互链。
- ClickHouse 映射：`legulegu.series`，series_id=chartKey 原值（datahub 约定，与产品页 `<endpoint_slug>:<param>:<field>` 不同）；管道就绪，权限开通即可加载。

## 计算步骤

1. （权限开通后）按 ACCESS.md 配方取会话 cookie 与 _csrf（GET /stockdata/a-ttm-lyr 取 meta），token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)，并具备会员登录态；
2. POST preview，requestedDataKeys 按 ≤20 key/批 分批（本族 162 key 分 9 批），限速 ≤1 请求/3 秒；
3. 解析 xAxis/series，series 与 keys 顺序对齐；若仍 restrict=true 表示权限未开通或存在 key 级权限差异，逐 key 记录，不绕权限；
4. 按 key 落库，附 chartKey、窗口起点/末端与频率标签（开通后逐 key 实测为准）；
5. 按行业代码落库并附行业名与层级标签（一级/二级按代码段区分，须与 registry name 核对）；
6. 收益率计算前先核实复权方式（价格指数/全收益指数未声明）；输出附数据日期与口径未声明说明。

## 解读注意

- 行业指数相对强弱是轮动线索，但指数点位受编制方法（权重/成分调整）影响，跨行业比较须注意基期差异（通用解读）。
- 二级行业样本少时指数易受单一个股影响（参照 in-0001 小样本警示）。
- 本条目 blocked_by_permission：缺的是站点会员权限，不是指标无效；解锁前不得引用任何数值读数，解锁后先逐 key 实测窗口/频率再使用。
- 解锁后历史分位须注明实测窗口；preview 免费窗口（如有）不是全历史，长周期分析须另取全量并核实口径。
