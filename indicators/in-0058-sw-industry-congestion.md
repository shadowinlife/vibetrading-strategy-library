---
id: in-0058
type: indicator
title: 申万行业拥挤度系列（datahub 成交金额占比/等权换手率分位数 62 key，会员权限受限）
status: blocked_by_permission
markets:
- ashare
asset_classes:
- equity
- industry
horizon: 日频推断（registry frequency unknown），行业抱团/拥挤观察
related:
- in-0048
- in-0018
- in-0019
- in-0059
formula: |
  申万行业成交金额占比分位数（sw_amount_*.si，31 key）：description 原值"申万XX拥挤度，成交金额占比分位数"，
  即行业成交金额占全市场成交金额比例的历史分位（占比定义参照 in-0048 指数成交额占比，推断）。
  申万行业等权换手率分位数（sw_turnover_*.si，31 key）：description 原值"申万XX拥挤度，等权换手率分位数"，
  即行业成分股等权平均换手率的历史分位。分位滚动窗口站点未声明。
  参数维度：申万一级行业代码（31 个，同 in-0055 代码表）。
data_source: |
  legulegu data-hub 聚合探针端点 POST /api/get-aggregation-data/preview?token=<MD5(当天 YYYY-MM-DD)>，
  须带 X-CSRF-TOKEN 头（取法见 ACCESS.md），body {"requestedDataKeys":[...]}（每批 ≤20 key）；
  响应 xAxis/series/yAxisNames 与 keys 顺序对齐。本族 chartKey（=series_id 原值）：glob `sw_amount_*.si`（31）+ `sw_turnover_*.si`（31），共 **62 key**，均 vip_blocked
  **权限事实（最终）**：2026-11-29 pass2 逐 key 精审，本族 62 key 均 vip_blocked，
  preview 探针返回 {"restrict":true}，匿名不可取；解锁条件=legulegu 站点会员/登录权限。
  窗口/频率未实测（vip key 无 window_facts 记录），权限开通后逐 key 实测为准，不得断言频率与历史深度。
  ClickHouse 映射：legulegu.series，datahub 系列 series_id=chartKey 原值（如 sw_amount_801010.si、sw_turnover_801150.si），
  与产品页端点族的 <endpoint_slug>:<param>:<field> 约定不同；管道就绪，权限开通即可加载。
computation: |
  1. （权限开通后）按 ACCESS.md 配方取会话 cookie 与 _csrf（GET /stockdata/a-ttm-lyr 取 meta），token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)，并具备会员登录态；
  2. POST preview，requestedDataKeys 按 ≤20 key/批 分批（本族 62 key 分 4 批），限速 ≤1 请求/3 秒；
  3. 解析 xAxis/series，series 与 keys 顺序对齐；若仍 restrict=true 表示权限未开通或存在 key 级权限差异，逐 key 记录，不绕权限；
  4. 按 key 落库，附 chartKey、窗口起点/末端与频率标签（开通后逐 key 实测为准）；
  5. 分位数序列先采样核实返回形式（0~1 或 0~100%）与滚动窗口（如可推断），再换算使用；
  6. 与 in-0048 指数成交额占比拥挤度交叉印证行业抱团；输出附数据日期与窗口未声明说明。
unit: 分位数（0~100% 或 0~1，返回形式未声明，推断）
sources:
- title: 乐咕乐股网：数据中心 data-hub（申万行业拥挤度系列，2026-11-29 pass2 逐 key 精审 vip_blocked，preview 返回 restrict:true）
  url: https://www.legulegu.com/stockdata/data-hub
  date: '2026-11-29'
intended_use: 解锁后判断行业资金抱团/拥挤程度，供行业轮动风险与抱团瓦解预警（与 in-0048 指数成交占比拥挤度、in-0055 估值组合）。
limitations: |
  blocked_by_permission：缺的是 legulegu 站点会员/登录权限——2026-11-29 pass2 逐 key 精审，
  preview 探针对本族 62 key 返回 {"restrict":true}，匿名不可取；解锁条件=站点会员权限（开通后逐 key 复测为准）。
  **不得当成否定结论**：指标定义本身有效，只是本环境无数据；权限开通后即可经就绪管道加载，无需重新定义指标。
  窗口/频率/滞后未实测（vip key 无 window_facts 记录），registry frequency 多为 unknown，不得断言频率或历史深度。
  分位滚动窗口未声明，读数对窗口敏感，跨行业/跨期比较须先核实窗口；等权换手率口径（流通/总股本）未声明。
  与 in-0048（指数成交额占比，免费）池与口径不同：本族是申万行业分位数，不重复编制。
  站点免责声明：数据来自第三方自动采集，不保证准确。
created: '2026-11-29'
updated: '2026-11-29'
---

# 申万行业拥挤度系列（datahub 成交金额占比/等权换手率分位数 62 key，会员权限受限）

## 口径说明

- 覆盖（机械匹配 registry key）：glob `sw_amount_*.si`（31）+ `sw_turnover_*.si`（31），共 **62 key**，均 vip_blocked。全量 key 以 registry.json 为准（pass2 逐 key 精审，access_status 为最终事实）。
- 参数表：申万一级 31 行业（代码表同 in-0055），全量以 registry 为准。
- 与现有条目关系：in-0048 为指数层面成交额占比拥挤度（免费），本族为申万行业层面分位数拥挤度（会员受限），related 互链。
- ClickHouse 映射：`legulegu.series`，series_id=chartKey 原值（datahub 约定，与产品页 `<endpoint_slug>:<param>:<field>` 不同）；管道就绪，权限开通即可加载。

## 计算步骤

1. （权限开通后）按 ACCESS.md 配方取会话 cookie 与 _csrf（GET /stockdata/a-ttm-lyr 取 meta），token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)，并具备会员登录态；
2. POST preview，requestedDataKeys 按 ≤20 key/批 分批（本族 62 key 分 4 批），限速 ≤1 请求/3 秒；
3. 解析 xAxis/series，series 与 keys 顺序对齐；若仍 restrict=true 表示权限未开通或存在 key 级权限差异，逐 key 记录，不绕权限；
4. 按 key 落库，附 chartKey、窗口起点/末端与频率标签（开通后逐 key 实测为准）；
5. 分位数序列先采样核实返回形式（0~1 或 0~100%）与滚动窗口（如可推断），再换算使用；
6. 与 in-0048 指数成交额占比拥挤度交叉印证行业抱团；输出附数据日期与窗口未声明说明。

## 解读注意

- 成交占比分位与换手率分位同高=行业交易过热（资金+换手双拥挤），瓦解风险叠加（解读，推断）；单指标高可能是结构变化。
- 分位数是相对自身历史的读数，不是绝对占比；窗口未声明前不得跨行业直接比较分位高低。
- 本条目 blocked_by_permission：缺的是站点会员权限，不是指标无效；解锁前不得引用任何数值读数，解锁后先逐 key 实测窗口/频率再使用。
- 解锁后历史分位须注明实测窗口；preview 免费窗口（如有）不是全历史，长周期分析须另取全量并核实口径。
