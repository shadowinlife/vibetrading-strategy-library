---
id: in-0074
type: indicator
title: 全部A股连涨比例系列（datahub 贪心指标 rise2/3/4/5daysrate 4 key，会员权限受限）
status: blocked_by_permission
markets:
- ashare
asset_classes:
- equity
horizon: 日频推断（registry frequency unknown），短线情绪/贪心观察
related:
- in-0049
- in-0017
formula: |
  全部a股 N 日连涨比例（name 原值）：rise2daysrate=2日连涨比例；rise3daysrate=3日连涨比例；rise4daysrate=4日连涨比例；rise5daysrate=5日连涨比例。
  连涨定义（收盘价逐日上涨与否、平盘处理）与分母池（含北交所/停牌与否）站点未声明。
data_source: |
  legulegu data-hub 聚合探针端点 POST /api/get-aggregation-data/preview?token=<MD5(当天 YYYY-MM-DD)>，
  须带 X-CSRF-TOKEN 头（取法见 ACCESS.md），body {"requestedDataKeys":[...]}（每批 ≤20 key）；
  响应 xAxis/series/yAxisNames 与 keys 顺序对齐。本族 chartKey（=series_id 原值）：显式 4 key：`rise2daysrate`、`rise3daysrate`、`rise4daysrate`、`rise5daysrate`，均 vip_blocked
  **权限事实（最终）**：2026-11-29 pass2 逐 key 精审，本族 4 key 均 vip_blocked，
  preview 探针返回 {"restrict":true}，匿名不可取；解锁条件=legulegu 站点会员/登录权限。
  窗口/频率未实测（vip key 无 window_facts 记录），权限开通后逐 key 实测为准，不得断言频率与历史深度。
  ClickHouse 映射：legulegu.series，datahub 系列 series_id=chartKey 原值（如 rise3daysrate），
  与产品页端点族的 <endpoint_slug>:<param>:<field> 约定不同；管道就绪，权限开通即可加载。
computation: |
  1. （权限开通后）按 ACCESS.md 配方取会话 cookie 与 _csrf（GET /stockdata/a-ttm-lyr 取 meta），token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)，并具备会员登录态；
  2. POST preview，requestedDataKeys 按 ≤20 key/批 分批（本族 4 key 分 1 批），限速 ≤1 请求/3 秒；
  3. 解析 xAxis/series，series 与 keys 顺序对齐；若仍 restrict=true 表示权限未开通或存在 key 级权限差异，逐 key 记录，不绕权限；
  4. 按 key 落库，附 chartKey、窗口起点/末端与频率标签（开通后逐 key 实测为准）；
  5. 按连涨天数落库；先采样核实返回形式（%/小数）与连涨定义；
  6. 与 in-0049 涨停家数/连板家数交叉印证短线情绪；输出附数据日期与定义核实结果。
unit: '%（比例，返回形式 %/小数未声明，推断）'
sources:
- title: 乐咕乐股网：数据中心 data-hub（全部A股连涨比例系列，2026-11-29 pass2 逐 key 精审 vip_blocked，preview 返回 restrict:true）
  url: https://www.legulegu.com/stockdata/data-hub
  date: '2026-11-29'
intended_use: 解锁后判断短线贪心/一致性强度（连涨比例高=短线情绪过热），与 in-0049 涨跌停情绪、in-0017 赚钱效应组合。
limitations: |
  blocked_by_permission：缺的是 legulegu 站点会员/登录权限——2026-11-29 pass2 逐 key 精审，
  preview 探针对本族 4 key 返回 {"restrict":true}，匿名不可取；解锁条件=站点会员权限（开通后逐 key 复测为准）。
  **不得当成否定结论**：指标定义本身有效，只是本环境无数据；权限开通后即可经就绪管道加载，无需重新定义指标。
  窗口/频率/滞后未实测（vip key 无 window_facts 记录），registry frequency 多为 unknown，不得断言频率或历史深度。
  连涨定义与分母池未声明，核实前不得跨源比较；类别名"贪心指标"为站点命名（非标准术语）。
  连涨比例是情绪温度不是方向信号；高连涨比例后的均值回归是统计倾向不是必然（通用解读）。
  站点免责声明：数据来自第三方自动采集，不保证准确。
created: '2026-11-29'
updated: '2026-11-29'
---

# 全部A股连涨比例系列（datahub 贪心指标 rise2/3/4/5daysrate 4 key，会员权限受限）

## 口径说明

- 覆盖（机械匹配 registry key）：显式 4 key：`rise2daysrate`、`rise3daysrate`、`rise4daysrate`、`rise5daysrate`，均 vip_blocked。全量 key 以 registry.json 为准（pass2 逐 key 精审，access_status 为最终事实）。
- 与现有条目关系：in-0049（涨跌停/宽度，免费）与 in-0017（赚钱效应）为情绪互补维度，related 互链。
- 命名：riseNdaysrate 的 N=连涨天数（2/3/4/5），站点原值照抄。
- ClickHouse 映射：`legulegu.series`，series_id=chartKey 原值（datahub 约定，与产品页 `<endpoint_slug>:<param>:<field>` 不同）；管道就绪，权限开通即可加载。

## 计算步骤

1. （权限开通后）按 ACCESS.md 配方取会话 cookie 与 _csrf（GET /stockdata/a-ttm-lyr 取 meta），token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)，并具备会员登录态；
2. POST preview，requestedDataKeys 按 ≤20 key/批 分批（本族 4 key 分 1 批），限速 ≤1 请求/3 秒；
3. 解析 xAxis/series，series 与 keys 顺序对齐；若仍 restrict=true 表示权限未开通或存在 key 级权限差异，逐 key 记录，不绕权限；
4. 按 key 落库，附 chartKey、窗口起点/末端与频率标签（开通后逐 key 实测为准）；
5. 按连涨天数落库；先采样核实返回形式（%/小数）与连涨定义；
6. 与 in-0049 涨停家数/连板家数交叉印证短线情绪；输出附数据日期与定义核实结果。

## 解读注意

- 5 日连涨比例极端高=一致性过热（回调风险线索），极端低=连续杀跌后的出清（反弹线索），均须与宽度/估值合看。
- 连涨比例受涨跌停制度影响（涨停无法继续上涨会中断连涨计数，推断），跨制度期比较须注意。
- 本条目 blocked_by_permission：缺的是站点会员权限，不是指标无效；解锁前不得引用任何数值读数，解锁后先逐 key 实测窗口/频率再使用。
- 解锁后历史分位须注明实测窗口；preview 免费窗口（如有）不是全历史，长周期分析须另取全量并核实口径。
