---
id: in-0065
type: indicator
title: 美股主要指数收盘系列（datahub 标普/纳指/道指/罗素 7 key，转引，会员权限受限）
status: blocked_by_permission
markets:
- us
asset_classes:
- equity
- index
horizon: 日频推断（registry frequency unknown），美股趋势观察
related:
- in-0004
- in-0066
- in-0067
- in-0068
formula: |
  美股指数收盘价（指数点，name/description 原值）：
  sp500usmarketindex=标普500指数（S&P Dow Jones Indices 编制）；nasdaq100usmarketindex=纳斯达克100指数（纳斯达克交易所，市值最大100家非金融公司）；
  nasdaqcompusmarketindex=纳斯达克综指（纳斯达克全部上市股票）；djiusmarketindex=道琼斯指数（Dow Jones，价格加权）；
  rut2000usmarketindex=罗素2000指数（Russell Investments，美国小盘股）；
  djsoepusmarketindex=道琼斯美国精选石油勘探与生产者指数（DJICS 子行业指数）；
  nasdaq100techusmarketindex=纳斯达克100科技指数（NDXT）。
data_source: |
  legulegu data-hub 聚合探针端点 POST /api/get-aggregation-data/preview?token=<MD5(当天 YYYY-MM-DD)>，
  须带 X-CSRF-TOKEN 头（取法见 ACCESS.md），body {"requestedDataKeys":[...]}（每批 ≤20 key）；
  响应 xAxis/series/yAxisNames 与 keys 顺序对齐。本族 chartKey（=series_id 原值）：显式 7 key：`sp500usmarketindex`、`nasdaq100usmarketindex`、`nasdaqcompusmarketindex`、`djiusmarketindex`、`rut2000usmarketindex`、`djsoepusmarketindex`、`nasdaq100techusmarketindex`，均 vip_blocked
  **权限事实（最终）**：2026-11-29 pass2 逐 key 精审，本族 7 key 均 vip_blocked，
  preview 探针返回 {"restrict":true}，匿名不可取；解锁条件=legulegu 站点会员/登录权限。
  窗口/频率未实测（vip key 无 window_facts 记录），权限开通后逐 key 实测为准，不得断言频率与历史深度。
  ClickHouse 映射：legulegu.series，datahub 系列 series_id=chartKey 原值（如 sp500usmarketindex），
  与产品页端点族的 <endpoint_slug>:<param>:<field> 约定不同；管道就绪，权限开通即可加载。
computation: |
  1. （权限开通后）按 ACCESS.md 配方取会话 cookie 与 _csrf（GET /stockdata/a-ttm-lyr 取 meta），token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)，并具备会员登录态；
  2. POST preview，requestedDataKeys 按 ≤20 key/批 分批（本族 7 key 分 1 批），限速 ≤1 请求/3 秒；
  3. 解析 xAxis/series，series 与 keys 顺序对齐；若仍 restrict=true 表示权限未开通或存在 key 级权限差异，逐 key 记录，不绕权限；
  4. 按 key 落库，附 chartKey、窗口起点/末端与频率标签（开通后逐 key 实测为准）；
  5. 按指数落库并附原始编制机构（转引标注）；宽基与行业指数（djsoep 油气勘探）分开标签；
  6. 与 in-0066 估值、in-0067 波动率组合；输出附数据日期与原始来源说明。
unit: 指数点
sources:
- title: 乐咕乐股网：数据中心 data-hub（美股主要指数收盘系列，2026-11-29 pass2 逐 key 精审 vip_blocked，preview 返回 restrict:true）
  url: https://www.legulegu.com/stockdata/data-hub
  date: '2026-11-29'
- title: S&P Dow Jones Indices（标普500/道琼斯指数原始编制机构，description 明示；转引，站点未声明转引路径）
  url: https://www.spglobal.com/spdji/
  date: '2026-11-29'
- title: Nasdaq（纳斯达克100/综指原始编制机构，description 明示；转引）
  url: https://www.nasdaq.com/
  date: '2026-11-29'
- title: FTSE Russell（罗素2000原始编制机构，description 明示 Russell Investments；转引）
  url: https://www.lseg.com/en/ftse-russell
  date: '2026-11-29'
intended_use: 解锁后观察美股宽基/行业指数趋势与跨市场风险偏好（与 in-0066 估值、in-0067 波动率、in-0004 港美股活跃度组合）。
limitations: |
  blocked_by_permission：缺的是 legulegu 站点会员/登录权限——2026-11-29 pass2 逐 key 精审，
  preview 探针对本族 7 key 返回 {"restrict":true}，匿名不可取；解锁条件=站点会员权限（开通后逐 key 复测为准）。
  **不得当成否定结论**：指标定义本身有效，只是本环境无数据；权限开通后即可经就绪管道加载，无需重新定义指标。
  窗口/频率/滞后未实测（vip key 无 window_facts 记录），registry frequency 多为 unknown，不得断言频率或历史深度。
  转引系列，原始编制机构：S&P Dow Jones Indices / Nasdaq / Russell Investments / Dow Jones（description 明示，必须标注）。
  指数复权/分红处理未声明；道指价格加权与标普市值加权不可直接互比；djsoep 为行业指数非宽基。
  免费替代：VT get_market_data（yfinance）可取美股指数/ETF 行情，本族仅作 legulegu 口径交叉验证，解锁优先级低。
  站点免责声明：数据来自第三方自动采集，不保证准确。
created: '2026-11-29'
updated: '2026-11-29'
---

# 美股主要指数收盘系列（datahub 标普/纳指/道指/罗素 7 key，转引，会员权限受限）

## 口径说明

- 覆盖（机械匹配 registry key）：显式 7 key：`sp500usmarketindex`、`nasdaq100usmarketindex`、`nasdaqcompusmarketindex`、`djiusmarketindex`、`rut2000usmarketindex`、`djsoepusmarketindex`、`nasdaq100techusmarketindex`，均 vip_blocked。全量 key 以 registry.json 为准（pass2 逐 key 精审，access_status 为最终事实）。
- 与现有条目关系：in-0004（港美股活跃度/集中度）不含指数收盘本体；本族为美股指数收盘 vip 系列，related 互链。
- 命名：key 后缀 usmarketindex 为站点命名惯例，照抄；nasdaq100techusmarketindex 的 NDXT 为 description 原值。
- ClickHouse 映射：`legulegu.series`，series_id=chartKey 原值（datahub 约定，与产品页 `<endpoint_slug>:<param>:<field>` 不同）；管道就绪，权限开通即可加载。

## 计算步骤

1. （权限开通后）按 ACCESS.md 配方取会话 cookie 与 _csrf（GET /stockdata/a-ttm-lyr 取 meta），token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)，并具备会员登录态；
2. POST preview，requestedDataKeys 按 ≤20 key/批 分批（本族 7 key 分 1 批），限速 ≤1 请求/3 秒；
3. 解析 xAxis/series，series 与 keys 顺序对齐；若仍 restrict=true 表示权限未开通或存在 key 级权限差异，逐 key 记录，不绕权限；
4. 按 key 落库，附 chartKey、窗口起点/末端与频率标签（开通后逐 key 实测为准）；
5. 按指数落库并附原始编制机构（转引标注）；宽基与行业指数（djsoep 油气勘探）分开标签；
6. 与 in-0066 估值、in-0067 波动率组合；输出附数据日期与原始来源说明。

## 解读注意

- 罗素2000/纳指100 相对强弱是大小盘/成长价值风格线索（与 in-0073 nasdaq100dividerut2000 比值互补）。
- 指数点位跨源比较须先核实复权与币种（USD）。
- 本条目 blocked_by_permission：缺的是站点会员权限，不是指标无效；解锁前不得引用任何数值读数，解锁后先逐 key 实测窗口/频率再使用。
- 解锁后历史分位须注明实测窗口；preview 免费窗口（如有）不是全历史，长周期分析须另取全量并核实口径。
