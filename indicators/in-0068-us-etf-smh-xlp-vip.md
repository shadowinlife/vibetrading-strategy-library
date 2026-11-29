---
id: in-0068
type: indicator
title: 美股半导体/必需消费ETF系列（datahub SMH/XLP/SMH÷XLP同比 3 key，会员权限受限）
status: blocked_by_permission
markets:
- us
asset_classes:
- equity
- etf
- semiconductor
horizon: 日频推断（registry frequency unknown），科技/防御风格轮动观察
related:
- in-0023
formula: |
  smhusmarketindex=VanEck 半导体 ETF SMH 价格（USD，description：追踪 MVIS 美国上市半导体 25 指数，涵盖半导体产业链头部企业）；
  xlpusmarketindex=Consumer Staples Select Sector SPDR Fund XLP 价格（USD，description：必需消费品防御板块，食品饮料/家居日用品/烟草等）；
  smhdividexlp=SMH/XLP 比值的年度同比变化率(%)（description 原值：正值半导体跑赢消费品，负值跑输，科技相对防御强弱轮动核心指标）。
data_source: |
  legulegu data-hub 聚合探针端点 POST /api/get-aggregation-data/preview?token=<MD5(当天 YYYY-MM-DD)>，
  须带 X-CSRF-TOKEN 头（取法见 ACCESS.md），body {"requestedDataKeys":[...]}（每批 ≤20 key）；
  响应 xAxis/series/yAxisNames 与 keys 顺序对齐。本族 chartKey（=series_id 原值）：显式 3 key：`smhusmarketindex`、`xlpusmarketindex`、`smhdividexlp`，均 vip_blocked
  **权限事实（最终）**：2026-11-29 pass2 逐 key 精审，本族 3 key 均 vip_blocked，
  preview 探针返回 {"restrict":true}，匿名不可取；解锁条件=legulegu 站点会员/登录权限。
  窗口/频率未实测（vip key 无 window_facts 记录），权限开通后逐 key 实测为准，不得断言频率与历史深度。
  ClickHouse 映射：legulegu.series，datahub 系列 series_id=chartKey 原值（如 smhusmarketindex、smhdividexlp），
  与产品页端点族的 <endpoint_slug>:<param>:<field> 约定不同；管道就绪，权限开通即可加载。
computation: |
  1. （权限开通后）按 ACCESS.md 配方取会话 cookie 与 _csrf（GET /stockdata/a-ttm-lyr 取 meta），token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)，并具备会员登录态；
  2. POST preview，requestedDataKeys 按 ≤20 key/批 分批（本族 3 key 分 1 批），限速 ≤1 请求/3 秒；
  3. 解析 xAxis/series，series 与 keys 顺序对齐；若仍 restrict=true 表示权限未开通或存在 key 级权限差异，逐 key 记录，不绕权限；
  4. 按 key 落库，附 chartKey、窗口起点/末端与频率标签（开通后逐 key 实测为准）；
  5. ETF 价格与比值同比分别落库；smhdividexlp 是比值的同比不是比值本身，不得混用；
  6. 与 in-0023 半导体周期（SIA 出货额）交叉印证景气；输出附数据日期与原始来源说明。
unit: ETF 价格为 USD（推断）；smhdividexlp 为 %（比值同比）
sources:
- title: 乐咕乐股网：数据中心 data-hub（美股半导体/必需消费ETF系列，2026-11-29 pass2 逐 key 精审 vip_blocked，preview 返回 restrict:true）
  url: https://www.legulegu.com/stockdata/data-hub
  date: '2026-11-29'
- title: VanEck（SMH 半导体 ETF 发行方，description 明示；转引，站点未声明转引路径）
  url: https://www.vaneck.com/
  date: '2026-11-29'
- title: State Street Global Advisors SPDR（XLP 必需消费 ETF 发行方，description 明示基金名；转引）
  url: https://www.ssga.com/
  date: '2026-11-29'
intended_use: 解锁后观察全球半导体景气与科技/防御风格轮动（SMH 价格、SMH÷XLP 同比），与 in-0023 半导体周期组合。
limitations: |
  blocked_by_permission：缺的是 legulegu 站点会员/登录权限——2026-11-29 pass2 逐 key 精审，
  preview 探针对本族 3 key 返回 {"restrict":true}，匿名不可取；解锁条件=站点会员权限（开通后逐 key 复测为准）。
  **不得当成否定结论**：指标定义本身有效，只是本环境无数据；权限开通后即可经就绪管道加载，无需重新定义指标。
  窗口/频率/滞后未实测（vip key 无 window_facts 记录），registry frequency 多为 unknown，不得断言频率或历史深度。
  ETF 价格不是指数（含费用率/跟踪误差/折溢价，推断）；转引原始来源 VanEck（SMH）/State Street SPDR（XLP），description 明示基金名。
  smhdividexlp 是比值同比（%）不是比值水平，方向解读以 description 为准。
  免费替代：VT get_market_data（yfinance）可取 SMH/XLP 行情，本族仅作 legulegu 口径交叉验证，解锁优先级低。
  站点免责声明：数据来自第三方自动采集，不保证准确。
created: '2026-11-29'
updated: '2026-11-29'
---

# 美股半导体/必需消费ETF系列（datahub SMH/XLP/SMH÷XLP同比 3 key，会员权限受限）

## 口径说明

- 覆盖（机械匹配 registry key）：显式 3 key：`smhusmarketindex`、`xlpusmarketindex`、`smhdividexlp`，均 vip_blocked。全量 key 以 registry.json 为准（pass2 逐 key 精审，access_status 为最终事实）。
- 与现有条目关系：in-0023（半导体周期，SIA 出货额免费族）为基本面景气，本族为市场价格/风格维度，related 互链。
- 命名：smhdividexlp 的 divide=比值（站点惯例），同比口径以 description 为准。
- ClickHouse 映射：`legulegu.series`，series_id=chartKey 原值（datahub 约定，与产品页 `<endpoint_slug>:<param>:<field>` 不同）；管道就绪，权限开通即可加载。

## 计算步骤

1. （权限开通后）按 ACCESS.md 配方取会话 cookie 与 _csrf（GET /stockdata/a-ttm-lyr 取 meta），token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)，并具备会员登录态；
2. POST preview，requestedDataKeys 按 ≤20 key/批 分批（本族 3 key 分 1 批），限速 ≤1 请求/3 秒；
3. 解析 xAxis/series，series 与 keys 顺序对齐；若仍 restrict=true 表示权限未开通或存在 key 级权限差异，逐 key 记录，不绕权限；
4. 按 key 落库，附 chartKey、窗口起点/末端与频率标签（开通后逐 key 实测为准）；
5. ETF 价格与比值同比分别落库；smhdividexlp 是比值的同比不是比值本身，不得混用；
6. 与 in-0023 半导体周期（SIA 出货额）交叉印证景气；输出附数据日期与原始来源说明。

## 解读注意

- SMH÷XLP 同比上行=科技跑赢防御（风险偏好扩张），下行=防御占优（风险规避）；与 in-0067 VIX 合看情绪-风格一致性。
- ETF 价格受分红/拆股影响，跨源比较须核实复权。
- 本条目 blocked_by_permission：缺的是站点会员权限，不是指标无效；解锁前不得引用任何数值读数，解锁后先逐 key 实测窗口/频率再使用。
- 解锁后历史分位须注明实测窗口；preview 免费窗口（如有）不是全历史，长周期分析须另取全量并核实口径。
