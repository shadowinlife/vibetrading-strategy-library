---
id: in-0070
type: indicator
title: 创新高/新低家数统计60/120日系列（datahub high_low 族 12 key，会员权限受限）
status: blocked_by_permission
markets:
- ashare
asset_classes:
- equity
horizon: 日频推断（registry frequency unknown），中期市场宽度观察
related:
- in-0049
- in-0020
- in-0017
formula: |
  创 60/120 日新高、新低的个股数量（description 原值：统计创20/60/120日新高、创20/60/120日新低的个股的数量，统计时剔除了停牌股；
  本族 key 后缀 60/120，registry 无 20 日版 key，不得虚构）。
  参数维度：股票池（全部a股 all / 中证500 zz500 / 创业板 cyb）× 方向（high 新高 / low 新低）× 窗口（60/120 日）= 12 key。
data_source: |
  legulegu data-hub 聚合探针端点 POST /api/get-aggregation-data/preview?token=<MD5(当天 YYYY-MM-DD)>，
  须带 X-CSRF-TOKEN 头（取法见 ACCESS.md），body {"requestedDataKeys":[...]}（每批 ≤20 key）；
  响应 xAxis/series/yAxisNames 与 keys 顺序对齐。本族 chartKey（=series_id 原值）：glob `high_low_*`，共 **12 key**，均 vip_blocked（all/zz500/cyb × high/low × 60/120）
  **权限事实（最终）**：2026-11-29 pass2 逐 key 精审，本族 12 key 均 vip_blocked，
  preview 探针返回 {"restrict":true}，匿名不可取；解锁条件=legulegu 站点会员/登录权限。
  窗口/频率未实测（vip key 无 window_facts 记录），权限开通后逐 key 实测为准，不得断言频率与历史深度。
  ClickHouse 映射：legulegu.series，datahub 系列 series_id=chartKey 原值（如 high_low_all_high60、high_low_cyb_low120），
  与产品页端点族的 <endpoint_slug>:<param>:<field> 约定不同；管道就绪，权限开通即可加载。
computation: |
  1. （权限开通后）按 ACCESS.md 配方取会话 cookie 与 _csrf（GET /stockdata/a-ttm-lyr 取 meta），token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)，并具备会员登录态；
  2. POST preview，requestedDataKeys 按 ≤20 key/批 分批（本族 12 key 分 1 批），限速 ≤1 请求/3 秒；
  3. 解析 xAxis/series，series 与 keys 顺序对齐；若仍 restrict=true 表示权限未开通或存在 key 级权限差异，逐 key 记录，不绕权限；
  4. 按 key 落库，附 chartKey、窗口起点/末端与频率标签（开通后逐 key 实测为准）；
  5. 按池×方向×窗口落库，附 name 原值；停牌剔除规则按 description 标注；
  6. 新高−新低差值自算（宽度净强度），与 in-0049 above-MA 占比交叉印证；输出附数据日期与池范围说明。
unit: 家数
sources:
- title: 乐咕乐股网：数据中心 data-hub（创新高/新低家数统计60/120日系列，2026-11-29 pass2 逐 key 精审 vip_blocked，preview 返回 restrict:true）
  url: https://www.legulegu.com/stockdata/data-hub
  date: '2026-11-29'
intended_use: 解锁后判断中期市场宽度与新高新低结构（60/120 日窗口），供趋势健康度与底部/顶部结构判断（与 in-0049 20/60 日均线宽度组合）。
limitations: |
  blocked_by_permission：缺的是 legulegu 站点会员/登录权限——2026-11-29 pass2 逐 key 精审，
  preview 探针对本族 12 key 返回 {"restrict":true}，匿名不可取；解锁条件=站点会员权限（开通后逐 key 复测为准）。
  **不得当成否定结论**：指标定义本身有效，只是本环境无数据；权限开通后即可经就绪管道加载，无需重新定义指标。
  窗口/频率/滞后未实测（vip key 无 window_facts 记录），registry frequency 多为 unknown，不得断言频率或历史深度。
  停牌股剔除（description 原值）；上市股票总数扩张使跨年代家数比较失真（推断），宜用占比或差值标准化。
  registry 无 20 日版 key（glob 机械匹配仅 12 key），不得虚构 20 日序列；池范围（含北交所与否）未声明。
  与 in-0049（ma20/ma60 宽度，免费）窗口与口径不同，互补不重复。
  站点免责声明：数据来自第三方自动采集，不保证准确。
created: '2026-11-29'
updated: '2026-11-29'
---

# 创新高/新低家数统计60/120日系列（datahub high_low 族 12 key，会员权限受限）

## 口径说明

- 覆盖（机械匹配 registry key）：glob `high_low_*`，共 **12 key**，均 vip_blocked（all/zz500/cyb × high/low × 60/120）。全量 key 以 registry.json 为准（pass2 逐 key 精审，access_status 为最终事实）。
- 参数表：all（全部a股）/zz500（中证500）/cyb（创业板）× high/low × 60/120，全量以 registry 为准。
- 与现有条目关系：in-0049 覆盖免费宽度/情绪族，in-0020 破净统计（底部结构），related 互链。
- ClickHouse 映射：`legulegu.series`，series_id=chartKey 原值（datahub 约定，与产品页 `<endpoint_slug>:<param>:<field>` 不同）；管道就绪，权限开通即可加载。

## 计算步骤

1. （权限开通后）按 ACCESS.md 配方取会话 cookie 与 _csrf（GET /stockdata/a-ttm-lyr 取 meta），token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)，并具备会员登录态；
2. POST preview，requestedDataKeys 按 ≤20 key/批 分批（本族 12 key 分 1 批），限速 ≤1 请求/3 秒；
3. 解析 xAxis/series，series 与 keys 顺序对齐；若仍 restrict=true 表示权限未开通或存在 key 级权限差异，逐 key 记录，不绕权限；
4. 按 key 落库，附 chartKey、窗口起点/末端与频率标签（开通后逐 key 实测为准）；
5. 按池×方向×窗口落库，附 name 原值；停牌剔除规则按 description 标注；
6. 新高−新低差值自算（宽度净强度），与 in-0049 above-MA 占比交叉印证；输出附数据日期与池范围说明。

## 解读注意

- 指数新高而 120 日新高家数萎缩=宽度背离（抱团/顶部结构线索，与 in-0003 逻辑互补）；新低家数激增=恐慌出清。
- 60/120 日窗口比 20 日更慢但更稳，适合中期趋势健康度而非短线情绪。
- 本条目 blocked_by_permission：缺的是站点会员权限，不是指标无效；解锁前不得引用任何数值读数，解锁后先逐 key 实测窗口/频率再使用。
- 解锁后历史分位须注明实测窗口；preview 免费窗口（如有）不是全历史，长周期分析须另取全量并核实口径。
