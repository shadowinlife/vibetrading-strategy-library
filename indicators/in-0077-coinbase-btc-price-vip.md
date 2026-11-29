---
id: in-0077
type: indicator
title: Coinbase比特币价格（datahub coinbasebitcoin 1 key，类别误置，会员权限受限）
status: blocked_by_permission
markets:
- crypto
asset_classes:
- crypto
horizon: 日频推断（registry frequency unknown），BTC 价格交叉验证
formula: |
  coinbasebitcoin=coinbase比特币价格（name 原值）。USD/BTC 计价（推断），Coinbase 交易所现货口径（推断）。
data_source: |
  legulegu data-hub 聚合探针端点 POST /api/get-aggregation-data/preview?token=<MD5(当天 YYYY-MM-DD)>，
  须带 X-CSRF-TOKEN 头（取法见 ACCESS.md），body {"requestedDataKeys":[...]}（每批 ≤20 key）；
  响应 xAxis/series/yAxisNames 与 keys 顺序对齐。本族 chartKey（=series_id 原值）：显式 1 key：`coinbasebitcoin`，vip_blocked
  **权限事实（最终）**：2026-11-29 pass2 逐 key 精审，本族 1 key 均 vip_blocked，
  preview 探针返回 {"restrict":true}，匿名不可取；解锁条件=legulegu 站点会员/登录权限。
  窗口/频率未实测（vip key 无 window_facts 记录），权限开通后逐 key 实测为准，不得断言频率与历史深度。
  ClickHouse 映射：legulegu.series，datahub 系列 series_id=chartKey 原值（如 coinbasebitcoin），
  与产品页端点族的 <endpoint_slug>:<param>:<field> 约定不同；管道就绪，权限开通即可加载。
computation: |
  1. （权限开通后）按 ACCESS.md 配方取会话 cookie 与 _csrf（GET /stockdata/a-ttm-lyr 取 meta），token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)，并具备会员登录态；
  2. POST preview，requestedDataKeys 按 ≤20 key/批 分批（本族 1 key 分 1 批），限速 ≤1 请求/3 秒；
  3. 解析 xAxis/series，series 与 keys 顺序对齐；若仍 restrict=true 表示权限未开通或存在 key 级权限差异，逐 key 记录，不绕权限；
  4. 按 key 落库，附 chartKey、窗口起点/末端与频率标签（开通后逐 key 实测为准）；
  5. 与 VT get_market_data（OKX BTC-USDT，免费）交叉验证 Coinbase 溢价/折价；
  6. 输出附数据日期与交易所口径说明。
unit: USD/BTC（推断）
sources:
- title: 乐咕乐股网：数据中心 data-hub（Coinbase比特币价格，2026-11-29 pass2 逐 key 精审 vip_blocked，preview 返回 restrict:true）
  url: https://www.legulegu.com/stockdata/data-hub
  date: '2026-11-29'
- title: Coinbase（BTC 价格原始交易所，name 明示；转引，站点未声明转引路径）
  url: https://www.coinbase.com/
  date: '2026-11-29'
intended_use: 解锁后观察 Coinbase 口径 BTC 价格，与 OKX/Binance 等免费源交叉验证（Coinbase 溢价常作美国机构需求线索，通用解读）。
limitations: |
  blocked_by_permission：缺的是 legulegu 站点会员/登录权限——2026-11-29 pass2 逐 key 精审，
  preview 探针对本族 1 key 返回 {"restrict":true}，匿名不可取；解锁条件=站点会员权限（开通后逐 key 复测为准）。
  **不得当成否定结论**：指标定义本身有效，只是本环境无数据；权限开通后即可经就绪管道加载，无需重新定义指标。
  窗口/频率/滞后未实测（vip key 无 window_facts 记录），registry frequency 多为 unknown，不得断言频率或历史深度。
  registry 类别为"美国经济数据"但实为加密资产价格（类别误置，key 语义以 name 为准）；markets 取 crypto。
  Coinbase USD 价与 USDT 交易对存在溢价/折价（通用知识推断）；单交易所价格不是全市场指数。
  免费替代充足（VT get_market_data OKX/ccxt），本 key 仅作 Coinbase 口径交叉验证，解锁优先级低。
  站点免责声明：数据来自第三方自动采集，不保证准确。
created: '2026-11-29'
updated: '2026-11-29'
---

# Coinbase比特币价格（datahub coinbasebitcoin 1 key，类别误置，会员权限受限）

## 口径说明

- 覆盖（机械匹配 registry key）：显式 1 key：`coinbasebitcoin`，vip_blocked。全量 key 以 registry.json 为准（pass2 逐 key 精审，access_status 为最终事实）。
- 命名陷阱：类别"美国经济数据"误导，实为 crypto；无其他条目覆盖 BTC 价格本体（in-0054 为商品/汇率），不重复。
- 原始来源：Coinbase 交易所（name 明示，转引）。
- ClickHouse 映射：`legulegu.series`，series_id=chartKey 原值（datahub 约定，与产品页 `<endpoint_slug>:<param>:<field>` 不同）；管道就绪，权限开通即可加载。

## 计算步骤

1. （权限开通后）按 ACCESS.md 配方取会话 cookie 与 _csrf（GET /stockdata/a-ttm-lyr 取 meta），token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)，并具备会员登录态；
2. POST preview，requestedDataKeys 按 ≤20 key/批 分批（本族 1 key 分 1 批），限速 ≤1 请求/3 秒；
3. 解析 xAxis/series，series 与 keys 顺序对齐；若仍 restrict=true 表示权限未开通或存在 key 级权限差异，逐 key 记录，不绕权限；
4. 按 key 落库，附 chartKey、窗口起点/末端与频率标签（开通后逐 key 实测为准）；
5. 与 VT get_market_data（OKX BTC-USDT，免费）交叉验证 Coinbase 溢价/折价；
6. 输出附数据日期与交易所口径说明。

## 解读注意

- Coinbase 溢价走高常对应美国现货买盘增强（通用解读，推断），但受法币出入金渠道影响，不是纯需求信号。
- 本条目 blocked_by_permission：缺的是站点会员权限，不是指标无效；解锁前不得引用任何数值读数，解锁后先逐 key 实测窗口/频率再使用。
- 解锁后历史分位须注明实测窗口；preview 免费窗口（如有）不是全历史，长周期分析须另取全量并核实口径。
