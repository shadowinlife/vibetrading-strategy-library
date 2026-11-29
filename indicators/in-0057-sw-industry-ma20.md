---
id: in-0057
type: indicator
title: 申万行业20日均线统计系列（datahub sw_ma20 族 31 key，语义待核，会员权限受限）
status: blocked_by_permission
markets:
- ashare
asset_classes:
- equity
- industry
horizon: 日频推断（registry frequency unknown），行业宽度/趋势观察
related:
- in-0049
- in-0048
formula: |
  申万行业20日均线统计（name 原值"申万行业:XX20日均线统计"），语义站点未声明，两种推断待核：
  (a) 行业成分股中收盘价高于20日均线的股票数量占比（市场宽度，按 datahub ma20_* 族惯例推断，参照 in-0049 ma20_all=全部a股:20日线）；
  (b) 行业指数20日均线值本身。解锁后必须采样核实是占比还是均线值，再决定用法。
  参数维度：申万一级行业代码（31 个，同 in-0055 代码表）。
data_source: |
  legulegu data-hub 聚合探针端点 POST /api/get-aggregation-data/preview?token=<MD5(当天 YYYY-MM-DD)>，
  须带 X-CSRF-TOKEN 头（取法见 ACCESS.md），body {"requestedDataKeys":[...]}（每批 ≤20 key）；
  响应 xAxis/series/yAxisNames 与 keys 顺序对齐。本族 chartKey（=series_id 原值）：glob `sw_ma20_*.si`，共 **31 key**，均 vip_blocked
  **权限事实（最终）**：2026-11-29 pass2 逐 key 精审，本族 31 key 均 vip_blocked，
  preview 探针返回 {"restrict":true}，匿名不可取；解锁条件=legulegu 站点会员/登录权限。
  窗口/频率未实测（vip key 无 window_facts 记录），权限开通后逐 key 实测为准，不得断言频率与历史深度。
  ClickHouse 映射：legulegu.series，datahub 系列 series_id=chartKey 原值（如 sw_ma20_801010.si），
  与产品页端点族的 <endpoint_slug>:<param>:<field> 约定不同；管道就绪，权限开通即可加载。
computation: |
  1. （权限开通后）按 ACCESS.md 配方取会话 cookie 与 _csrf（GET /stockdata/a-ttm-lyr 取 meta），token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)，并具备会员登录态；
  2. POST preview，requestedDataKeys 按 ≤20 key/批 分批（本族 31 key 分 2 批），限速 ≤1 请求/3 秒；
  3. 解析 xAxis/series，series 与 keys 顺序对齐；若仍 restrict=true 表示权限未开通或存在 key 级权限差异，逐 key 记录，不绕权限；
  4. 按 key 落库，附 chartKey、窗口起点/末端与频率标签（开通后逐 key 实测为准）；
  5. 先采样核实语义（占比 0~100% 还是指数点均线值），核实前不得用于任何方向性判断；
  6. 若为占比，核实停牌股剔除规则（参照 in-0049 族 description）；输出附语义核实结果与数据日期。
unit: '%（占比，推断 a）或指数点（均线值，推断 b）——语义待核，未定前不标定量纲'
sources:
- title: 乐咕乐股网：数据中心 data-hub（申万行业20日均线统计系列，2026-11-29 pass2 逐 key 精审 vip_blocked，preview 返回 restrict:true）
  url: https://www.legulegu.com/stockdata/data-hub
  date: '2026-11-29'
intended_use: 解锁后观察行业层面宽度/均线状态，判断行业趋势参与度（与 in-0049 全市场宽度、in-0056 行业价格组合）。
limitations: |
  blocked_by_permission：缺的是 legulegu 站点会员/登录权限——2026-11-29 pass2 逐 key 精审，
  preview 探针对本族 31 key 返回 {"restrict":true}，匿名不可取；解锁条件=站点会员权限（开通后逐 key 复测为准）。
  **不得当成否定结论**：指标定义本身有效，只是本环境无数据；权限开通后即可经就绪管道加载，无需重新定义指标。
  窗口/频率/滞后未实测（vip key 无 window_facts 记录），registry frequency 多为 unknown，不得断言频率或历史深度。
  语义双推断（占比 vs 均线值）是本条目最大不确定性，解锁后采样核实前不得引用读数。
  若为占比，停牌剔除/池范围未声明；与 in-0049 免费 ma20_*（全市场/指数池）池不同，数值不可直接互比。
  站点免责声明：数据来自第三方自动采集，不保证准确。
created: '2026-11-29'
updated: '2026-11-29'
---

# 申万行业20日均线统计系列（datahub sw_ma20 族 31 key，语义待核，会员权限受限）

## 口径说明

- 覆盖（机械匹配 registry key）：glob `sw_ma20_*.si`，共 **31 key**，均 vip_blocked。全量 key 以 registry.json 为准（pass2 逐 key 精审，access_status 为最终事实）。
- 参数表：申万一级 31 行业（代码表同 in-0055），全量以 registry 为准。
- 命名陷阱：key 名 sw_ma20 与 in-0049 的 ma20_*（above-MA 占比）同构但池不同（行业 vs 全市场/指数）；语义以解锁后采样为准，不得按 key 字面直接当均线值。
- ClickHouse 映射：`legulegu.series`，series_id=chartKey 原值（datahub 约定，与产品页 `<endpoint_slug>:<param>:<field>` 不同）；管道就绪，权限开通即可加载。

## 计算步骤

1. （权限开通后）按 ACCESS.md 配方取会话 cookie 与 _csrf（GET /stockdata/a-ttm-lyr 取 meta），token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)，并具备会员登录态；
2. POST preview，requestedDataKeys 按 ≤20 key/批 分批（本族 31 key 分 2 批），限速 ≤1 请求/3 秒；
3. 解析 xAxis/series，series 与 keys 顺序对齐；若仍 restrict=true 表示权限未开通或存在 key 级权限差异，逐 key 记录，不绕权限；
4. 按 key 落库，附 chartKey、窗口起点/末端与频率标签（开通后逐 key 实测为准）；
5. 先采样核实语义（占比 0~100% 还是指数点均线值），核实前不得用于任何方向性判断；
6. 若为占比，核实停牌股剔除规则（参照 in-0049 族 description）；输出附语义核实结果与数据日期。

## 解读注意

- 若核实为宽度占比：行业宽度极高=行业内普涨过热，极低=冰点；与行业指数点位背离是抱团/宽度恶化线索（参照 in-0049 解读）。
- 若核实为均线值：只作趋势参考，均线信号滞后。
- 本条目 blocked_by_permission：缺的是站点会员权限，不是指标无效；解锁前不得引用任何数值读数，解锁后先逐 key 实测窗口/频率再使用。
- 解锁后历史分位须注明实测窗口；preview 免费窗口（如有）不是全历史，长周期分析须另取全量并核实口径。
