---
id: in-0066
type: indicator
title: 美股估值与股债吸引力系列（datahub PE/席勒PE/股息率-美债利差/10y倒数 10 key，会员权限受限）
status: blocked_by_permission
markets:
- us
asset_classes:
- equity
- index
- bond
horizon: 月频（nasdaq100pe/djipe/rutpe description 明示 PE-TTM 月度），长期估值锚观察
related:
- in-0046
- in-0009
- in-0067
formula: |
  美股指数 PE：sp500pe=标普500市盈率；nasdaq100pe=纳斯达克100市盈率（description：PE-TTM 月度，市值加权）；
  djipe=道琼斯市盈率（description：PE-TTM 月度，价格加权，总市值/总盈利经 DIA ETF 映射聚合）；rutpe=罗素2000市盈率（description：PE-TTM 月度，市值加权）。
  sp500shillerpe=标普500席勒市盈率（CAPE，通胀调整后 10 年平均盈利口径，description 明示 Robert Shiller；原始来源：Robert Shiller/耶鲁大学）。
  sp500dividendyield=标普500股息率。
  股债吸引力差值（description 原值：用标普500股息率−美债收益率代表股票相对债券的吸引力）：
  sp500dvminusus10y=股息率−美债10年期收益率；sp500dvminusus2y=股息率−美债2年期；sp500dvminusus3m=股息率−美债3月期。
  1divideus10y=1/美国10年期国债收益率（倒数锚，与 in-0011 中国版同逻辑）。
data_source: |
  legulegu data-hub 聚合探针端点 POST /api/get-aggregation-data/preview?token=<MD5(当天 YYYY-MM-DD)>，
  须带 X-CSRF-TOKEN 头（取法见 ACCESS.md），body {"requestedDataKeys":[...]}（每批 ≤20 key）；
  响应 xAxis/series/yAxisNames 与 keys 顺序对齐。本族 chartKey（=series_id 原值）：显式 10 key：`sp500pe`、`nasdaq100pe`、`djipe`、`rutpe`、`sp500shillerpe`、`sp500dividendyield`、`sp500dvminusus10y`、`sp500dvminusus2y`、`sp500dvminusus3m`、`1divideus10y`，均 vip_blocked
  **权限事实（最终）**：2026-11-29 pass2 逐 key 精审，本族 10 key 均 vip_blocked，
  preview 探针返回 {"restrict":true}，匿名不可取；解锁条件=legulegu 站点会员/登录权限。
  窗口/频率未实测（vip key 无 window_facts 记录），权限开通后逐 key 实测为准，不得断言频率与历史深度。
  ClickHouse 映射：legulegu.series，datahub 系列 series_id=chartKey 原值（如 sp500shillerpe、sp500dvminusus10y），
  与产品页端点族的 <endpoint_slug>:<param>:<field> 约定不同；管道就绪，权限开通即可加载。
computation: |
  1. （权限开通后）按 ACCESS.md 配方取会话 cookie 与 _csrf（GET /stockdata/a-ttm-lyr 取 meta），token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)，并具备会员登录态；
  2. POST preview，requestedDataKeys 按 ≤20 key/批 分批（本族 10 key 分 1 批），限速 ≤1 请求/3 秒；
  3. 解析 xAxis/series，series 与 keys 顺序对齐；若仍 restrict=true 表示权限未开通或存在 key 级权限差异，逐 key 记录，不绕权限；
  4. 按 key 落库，附 chartKey、窗口起点/末端与频率标签（开通后逐 key 实测为准）；
  5. PE/席勒PE/股息率/利差/倒数分别落库，附口径标签（PE-TTM 月度、DIA 映射、CAPE）；
  6. 1divideus10y 与 in-0046 us_10y_treasury_yield 自算倒数核对窗口/口径；输出附数据日期与原始来源说明。
unit: PE/席勒PE 为倍；股息率为 %；股息率−美债利差为百分点（推断）；1divideus10y 为倒数（1/%，量纲推断，返回形式待核）
sources:
- title: 乐咕乐股网：数据中心 data-hub（美股估值与股债吸引力系列，2026-11-29 pass2 逐 key 精审 vip_blocked，preview 返回 restrict:true）
  url: https://www.legulegu.com/stockdata/data-hub
  date: '2026-11-29'
- title: Robert Shiller / Yale University（席勒PE CAPE 原始来源，description 明示；转引，站点未声明转引路径）
  url: http://www.econ.yale.edu/~shiller/data.htm
  date: '2026-11-29'
intended_use: 解锁后判断美股估值水平（PE/席勒PE 长期锚）与股债相对吸引力（股息率−美债利差、10y 倒数），供长期回报预期与跨市场股债轮动判断。
limitations: |
  blocked_by_permission：缺的是 legulegu 站点会员/登录权限——2026-11-29 pass2 逐 key 精审，
  preview 探针对本族 10 key 返回 {"restrict":true}，匿名不可取；解锁条件=站点会员权限（开通后逐 key 复测为准）。
  **不得当成否定结论**：指标定义本身有效，只是本环境无数据；权限开通后即可经就绪管道加载，无需重新定义指标。
  窗口/频率/滞后未实测（vip key 无 window_facts 记录），registry frequency 多为 unknown，不得断言频率或历史深度。
  席勒PE 原始来源 Robert Shiller（耶鲁大学），转引必须标注；CAPE 用 10 年通胀调整盈利，与 TTM PE 不可互换。
  PE-TTM 月度（description 原值）频率滞后；djipe 经 DIA ETF 映射聚合（description 原值），与直接成分股聚合口径有差异。
  1divideus10y 与 in-0046 免费 us_10y_treasury_yield 的自算倒数窗口/口径可能不同，须核对；股息率口径（TTM/静态）未声明。
  免费替代：席勒PE 可从 Shiller 公开数据、美债收益率从 in-0046 免费族取得，本族仅作 legulegu 口径交叉验证。
  站点免责声明：数据来自第三方自动采集，不保证准确。
created: '2026-11-29'
updated: '2026-11-29'
---

# 美股估值与股债吸引力系列（datahub PE/席勒PE/股息率-美债利差/10y倒数 10 key，会员权限受限）

## 口径说明

- 覆盖（机械匹配 registry key）：显式 10 key：`sp500pe`、`nasdaq100pe`、`djipe`、`rutpe`、`sp500shillerpe`、`sp500dividendyield`、`sp500dvminusus10y`、`sp500dvminusus2y`、`sp500dvminusus3m`、`1divideus10y`，均 vip_blocked。全量 key 以 registry.json 为准（pass2 逐 key 精审，access_status 为最终事实）。
- 与现有条目关系：in-0046（美债收益率曲线，免费 12 key）提供利差分母本体；in-0009（A股股债利差）为中国版同逻辑；related 互链不重复定义。
- 命名：1divideus10y 以数字开头（站点原值照抄）；sp500dvminusus10y/2y/3m 的 dv=dividend yield（股息率），与 zz_dv_*（实为 PB）陷阱不同，以各自 name 为准。
- ClickHouse 映射：`legulegu.series`，series_id=chartKey 原值（datahub 约定，与产品页 `<endpoint_slug>:<param>:<field>` 不同）；管道就绪，权限开通即可加载。

## 计算步骤

1. （权限开通后）按 ACCESS.md 配方取会话 cookie 与 _csrf（GET /stockdata/a-ttm-lyr 取 meta），token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)，并具备会员登录态；
2. POST preview，requestedDataKeys 按 ≤20 key/批 分批（本族 10 key 分 1 批），限速 ≤1 请求/3 秒；
3. 解析 xAxis/series，series 与 keys 顺序对齐；若仍 restrict=true 表示权限未开通或存在 key 级权限差异，逐 key 记录，不绕权限；
4. 按 key 落库，附 chartKey、窗口起点/末端与频率标签（开通后逐 key 实测为准）；
5. PE/席勒PE/股息率/利差/倒数分别落库，附口径标签（PE-TTM 月度、DIA 映射、CAPE）；
6. 1divideus10y 与 in-0046 us_10y_treasury_yield 自算倒数核对窗口/口径；输出附数据日期与原始来源说明。

## 解读注意

- 席勒PE 高分位提示长期回报承压（通用解读），不等于短期择时信号；低利率体制下中枢抬升须重新校准。
- 股息率−美债利差为负不必然股票贵（成长性与风险溢价被抹掉，参照 in-0011 利率倒数批判）；三个期限（10y/2y/3m）利差并列观察曲线形态影响。
- 本条目 blocked_by_permission：缺的是站点会员权限，不是指标无效；解锁前不得引用任何数值读数，解锁后先逐 key 实测窗口/频率再使用。
- 解锁后历史分位须注明实测窗口；preview 免费窗口（如有）不是全历史，长周期分析须另取全量并核实口径。
