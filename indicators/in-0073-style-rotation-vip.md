---
id: in-0073
type: indicator
title: 风格轮动因子系列会员受限子集（datahub 上证50均线差/红利低波比值/纳指罗素比值 6 key）
status: blocked_by_permission
markets:
- ashare
- us
asset_classes:
- equity
- index
horizon: 日频推断（registry frequency unknown），大小盘/红利成长风格观察
related:
- in-0048
- in-0065
formula: |
  上证50 20日均线统计差值（name 原值）：ma20dayssz50minusma20dayszz1000=上证50−中证1000；
  ma20dayssz50minusma20daysgz2000=上证50−国证2000；ma20dayssz50minusma20dayszz500=上证50−中证500。
  "20日均线统计"语义未声明（参照 in-0057/in-0049 推断为 above-MA 占比差，亦可能为均线值差，待核）。
  红利低波相对强弱（description 原值：红利低波收盘价/对应指数收盘价）：hldbdividehs300close=红利低波/沪深300；hldbdividezx500close=红利低波/中证500。
  nasdaq100dividerut2000=纳斯达克100/罗素2000（美股大小盘相对强弱）。
data_source: |
  legulegu data-hub 聚合探针端点 POST /api/get-aggregation-data/preview?token=<MD5(当天 YYYY-MM-DD)>，
  须带 X-CSRF-TOKEN 头（取法见 ACCESS.md），body {"requestedDataKeys":[...]}（每批 ≤20 key）；
  响应 xAxis/series/yAxisNames 与 keys 顺序对齐。本族 chartKey（=series_id 原值）：显式 6 key：`ma20dayssz50minusma20dayszz1000`、`ma20dayssz50minusma20daysgz2000`、`ma20dayssz50minusma20dayszz500`、`hldbdividehs300close`、`hldbdividezx500close`、`nasdaq100dividerut2000`，均 vip_blocked
  **权限事实（最终）**：2026-11-29 pass2 逐 key 精审，本族 6 key 均 vip_blocked，
  preview 探针返回 {"restrict":true}，匿名不可取；解锁条件=legulegu 站点会员/登录权限。
  窗口/频率未实测（vip key 无 window_facts 记录），权限开通后逐 key 实测为准，不得断言频率与历史深度。
  ClickHouse 映射：legulegu.series，datahub 系列 series_id=chartKey 原值（如 hldbdividehs300close、nasdaq100dividerut2000），
  与产品页端点族的 <endpoint_slug>:<param>:<field> 约定不同；管道就绪，权限开通即可加载。
computation: |
  1. （权限开通后）按 ACCESS.md 配方取会话 cookie 与 _csrf（GET /stockdata/a-ttm-lyr 取 meta），token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)，并具备会员登录态；
  2. POST preview，requestedDataKeys 按 ≤20 key/批 分批（本族 6 key 分 1 批），限速 ≤1 请求/3 秒；
  3. 解析 xAxis/series，series 与 keys 顺序对齐；若仍 restrict=true 表示权限未开通或存在 key 级权限差异，逐 key 记录，不绕权限；
  4. 按 key 落库，附 chartKey、窗口起点/末端与频率标签（开通后逐 key 实测为准）；
  5. 均线差/比值分别落库；均线差语义先采样核实（占比差 vs 均线值差）；
  6. 红利低波比值分子与 in-0069 zz_index_h30269.csi 收盘价同源核对；输出附数据日期与语义核实结果。
unit: 比值为无量纲；均线统计差为百分点（推断 a：占比差）或指数点差（推断 b：均线值差）——语义待核
sources:
- title: 乐咕乐股网：数据中心 data-hub（风格轮动因子系列会员受限子集，2026-11-29 pass2 逐 key 精审 vip_blocked，preview 返回 restrict:true）
  url: https://www.legulegu.com/stockdata/data-hub
  date: '2026-11-29'
intended_use: 解锁后判断大小盘与红利/成长风格轮动（A股上证50 vs 中小盘、红利低波相对强弱、美股纳指 vs 罗素），与 in-0048 免费风格族组合。
limitations: |
  blocked_by_permission：缺的是 legulegu 站点会员/登录权限——2026-11-29 pass2 逐 key 精审，
  preview 探针对本族 6 key 返回 {"restrict":true}，匿名不可取；解锁条件=站点会员权限（开通后逐 key 复测为准）。
  **不得当成否定结论**：指标定义本身有效，只是本环境无数据；权限开通后即可经就绪管道加载，无需重新定义指标。
  窗口/频率/滞后未实测（vip key 无 window_facts 记录），registry frequency 多为 unknown，不得断言频率或历史深度。
  "20日均线统计"语义双推断待核（同 in-0057）；红利低波指数收盘价与 in-0069（vip）同源待核。
  nasdaq100dividerut2000 为美股风格（markets 含 us）；免费替代：in-0048 已补录 6 个免费风格轮动 key（gz2000_divide_hs300 等），本族仅作补集。
  key 全小写无分隔（站点原值照抄）；比值复权方式未声明。
  站点免责声明：数据来自第三方自动采集，不保证准确。
created: '2026-11-29'
updated: '2026-11-29'
---

# 风格轮动因子系列会员受限子集（datahub 上证50均线差/红利低波比值/纳指罗素比值 6 key）

## 口径说明

- 覆盖（机械匹配 registry key）：显式 6 key：`ma20dayssz50minusma20dayszz1000`、`ma20dayssz50minusma20daysgz2000`、`ma20dayssz50minusma20dayszz500`、`hldbdividehs300close`、`hldbdividezx500close`、`nasdaq100dividerut2000`，均 vip_blocked。全量 key 以 registry.json 为准（pass2 逐 key 精审，access_status 为最终事实）。
- 与现有条目关系：in-0048（拥挤度/大小盘风格，免费 20 key）覆盖沪深300−中证2000 风格族与新增免费轮动 key；本族是上证50/红利低波/美股维度 vip 补集，related 互链。
- 命名：hldb=红利低波（拼音首字母，推断）；zx500=中证500（站点拼写，与 zz500 并存，照抄）。
- ClickHouse 映射：`legulegu.series`，series_id=chartKey 原值（datahub 约定，与产品页 `<endpoint_slug>:<param>:<field>` 不同）；管道就绪，权限开通即可加载。

## 计算步骤

1. （权限开通后）按 ACCESS.md 配方取会话 cookie 与 _csrf（GET /stockdata/a-ttm-lyr 取 meta），token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)，并具备会员登录态；
2. POST preview，requestedDataKeys 按 ≤20 key/批 分批（本族 6 key 分 1 批），限速 ≤1 请求/3 秒；
3. 解析 xAxis/series，series 与 keys 顺序对齐；若仍 restrict=true 表示权限未开通或存在 key 级权限差异，逐 key 记录，不绕权限；
4. 按 key 落库，附 chartKey、窗口起点/末端与频率标签（开通后逐 key 实测为准）；
5. 均线差/比值分别落库；均线差语义先采样核实（占比差 vs 均线值差）；
6. 红利低波比值分子与 in-0069 zz_index_h30269.csi 收盘价同源核对；输出附数据日期与语义核实结果。

## 解读注意

- 红利低波/宽基比值上行=防御风格占优（通用解读）；上证50−中小盘均线差走阔=大盘风格强化。
- 美股纳指/罗素比值与 A 股风格因子跨市场共振可作全球风险偏好线索（解读，推断）。
- 本条目 blocked_by_permission：缺的是站点会员权限，不是指标无效；解锁前不得引用任何数值读数，解锁后先逐 key 实测窗口/频率再使用。
- 解锁后历史分位须注明实测窗口；preview 免费窗口（如有）不是全历史，长周期分析须另取全量并核实口径。
