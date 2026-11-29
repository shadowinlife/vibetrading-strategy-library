---
id: in-0060
type: indicator
title: 公募基金分类型重仓股仓位系列（datahub fund_sw top10 仓位 4 key，会员权限受限）
status: blocked_by_permission
markets:
- ashare
asset_classes:
- equity
- fund
horizon: 季频推断（基金季报披露，通用知识推断），机构风险偏好观察
related:
- in-0027
- in-0028
- in-0029
formula: |
  name 原值定义（四类基金同构）：
  主动型基金仓位(重仓股)(%) = 主动型基金重仓股总市值 / 主动型基金总资产；
  混合型基金仓位(重仓股)(%) = 混合型基金重仓股总市值 / 混合型基金总资产；
  灵活型基金仓位(重仓股)(%) = 灵活型基金重仓股总市值 / 灵活型基金总资产；
  股票型基金仓位(重仓股)(%) = 股票型基金重仓股总市值 / 股票型基金总资产。
  重仓股 = top10 重仓股（key 后缀 (top10) 明示），非全持仓。
data_source: |
  legulegu data-hub 聚合探针端点 POST /api/get-aggregation-data/preview?token=<MD5(当天 YYYY-MM-DD)>，
  须带 X-CSRF-TOKEN 头（取法见 ACCESS.md），body {"requestedDataKeys":[...]}（每批 ≤20 key）；
  响应 xAxis/series/yAxisNames 与 keys 顺序对齐。本族 chartKey（=series_id 原值）：显式 4 key（key 含中文与括号，照抄原值）：`fund_sw_主动型基金仓位(top10)`、`fund_sw_混合型仓位(top10)`、`fund_sw_灵活型仓位(top10)`、`fund_sw_股票型仓位(top10)`，均 vip_blocked
  **权限事实（最终）**：2026-11-29 pass2 逐 key 精审，本族 4 key 均 vip_blocked，
  preview 探针返回 {"restrict":true}，匿名不可取；解锁条件=legulegu 站点会员/登录权限。
  窗口/频率未实测（vip key 无 window_facts 记录），权限开通后逐 key 实测为准，不得断言频率与历史深度。
  ClickHouse 映射：legulegu.series，datahub 系列 series_id=chartKey 原值（如 fund_sw_股票型仓位(top10)），
  与产品页端点族的 <endpoint_slug>:<param>:<field> 约定不同；管道就绪，权限开通即可加载。
computation: |
  1. （权限开通后）按 ACCESS.md 配方取会话 cookie 与 _csrf（GET /stockdata/a-ttm-lyr 取 meta），token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)，并具备会员登录态；
  2. POST preview，requestedDataKeys 按 ≤20 key/批 分批（本族 4 key 分 1 批），限速 ≤1 请求/3 秒；
  3. 解析 xAxis/series，series 与 keys 顺序对齐；若仍 restrict=true 表示权限未开通或存在 key 级权限差异，逐 key 记录，不绕权限；
  4. 按 key 落库，附 chartKey、窗口起点/末端与频率标签（开通后逐 key 实测为准）；
  5. 四类基金分别落库，key 中文/括号原样保留（不改拼写，防断 series_id 映射）；
  6. 与 in-0027/0028/0029 周频仓位估计并列呈现（口径不同不合并）；输出附数据日期与 top10 口径说明。
unit: '%（重仓股市值/基金总资产）'
sources:
- title: 乐咕乐股网：数据中心 data-hub（公募基金分类型重仓股仓位系列，2026-11-29 pass2 逐 key 精审 vip_blocked，preview 返回 restrict:true）
  url: https://www.legulegu.com/stockdata/data-hub
  date: '2026-11-29'
intended_use: 解锁后观察分类型公募基金股票仓位水平（top10 重仓口径），判断机构风险偏好与仓位极端值。
limitations: |
  blocked_by_permission：缺的是 legulegu 站点会员/登录权限——2026-11-29 pass2 逐 key 精审，
  preview 探针对本族 4 key 返回 {"restrict":true}，匿名不可取；解锁条件=站点会员权限（开通后逐 key 复测为准）。
  **不得当成否定结论**：指标定义本身有效，只是本环境无数据；权限开通后即可经就绪管道加载，无需重新定义指标。
  窗口/频率/滞后未实测（vip key 无 window_facts 记录），registry frequency 多为 unknown，不得断言频率或历史深度。
  top10 重仓口径系统性低于全持仓仓位（推断），不得与全持仓口径直接比较；
  与 in-0027/0028/0029（fund_stock_*/fund_ping_heng_*/fund_ling_huo_* 周频仓位估计，免费）来源与口径不同，不可互换或拼接。
  季频推断（季报披露）；基金类型划分（主动/混合/灵活/股票）边界站点未声明。
  站点免责声明：数据来自第三方自动采集，不保证准确。
created: '2026-11-29'
updated: '2026-11-29'
---

# 公募基金分类型重仓股仓位系列（datahub fund_sw top10 仓位 4 key，会员权限受限）

## 口径说明

- 覆盖（机械匹配 registry key）：显式 4 key（key 含中文与括号，照抄原值）：`fund_sw_主动型基金仓位(top10)`、`fund_sw_混合型仓位(top10)`、`fund_sw_灵活型仓位(top10)`、`fund_sw_股票型仓位(top10)`，均 vip_blocked。全量 key 以 registry.json 为准（pass2 逐 key 精审，access_status 为最终事实）。
- 命名陷阱：key 含中文与括号（站点原值），落库/引用照抄；glob `fund_sw_*` 会同时命中本族 4 key 与 in-0059 行业族 165 key，两族分开编制。
- 与现有条目关系：in-0027/0028/0029 为周频仓位估计（免费，窗口实测），本族为季报 top10 重仓仓位（会员受限），related 互链不重复定义。
- ClickHouse 映射：`legulegu.series`，series_id=chartKey 原值（datahub 约定，与产品页 `<endpoint_slug>:<param>:<field>` 不同）；管道就绪，权限开通即可加载。

## 计算步骤

1. （权限开通后）按 ACCESS.md 配方取会话 cookie 与 _csrf（GET /stockdata/a-ttm-lyr 取 meta），token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)，并具备会员登录态；
2. POST preview，requestedDataKeys 按 ≤20 key/批 分批（本族 4 key 分 1 批），限速 ≤1 请求/3 秒；
3. 解析 xAxis/series，series 与 keys 顺序对齐；若仍 restrict=true 表示权限未开通或存在 key 级权限差异，逐 key 记录，不绕权限；
4. 按 key 落库，附 chartKey、窗口起点/末端与频率标签（开通后逐 key 实测为准）；
5. 四类基金分别落库，key 中文/括号原样保留（不改拼写，防断 series_id 映射）；
6. 与 in-0027/0028/0029 周频仓位估计并列呈现（口径不同不合并）；输出附数据日期与 top10 口径说明。

## 解读注意

- 仓位极端高位=机构风险偏好过热（反向线索），极端低位=悲观出清（底部区域特征），均非精确择时信号（通用解读）。
- top10 口径的仓位变化可能只是重仓股调整而非整体加减仓，须结合 in-0059 行业分布合看。
- 本条目 blocked_by_permission：缺的是站点会员权限，不是指标无效；解锁前不得引用任何数值读数，解锁后先逐 key 实测窗口/频率再使用。
- 解锁后历史分位须注明实测窗口；preview 免费窗口（如有）不是全历史，长周期分析须另取全量并核实口径。
