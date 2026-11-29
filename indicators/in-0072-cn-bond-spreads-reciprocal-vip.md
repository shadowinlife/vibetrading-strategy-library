---
id: in-0072
type: indicator
title: 中国国债期限利差与利率倒数系列会员受限子集（datahub 6 key）
status: blocked_by_permission
markets:
- ashare
asset_classes:
- bond
- macro
horizon: 日频推断（registry frequency unknown），曲线形态与股债锚观察
related:
- in-0011
- in-0046
- in-0009
formula: |
  中债国债到期收益率期限利差（name 原值）：cn10y1ydif=10年−1年；cn10y2ydif=10年−2年；cn10y3ydif=10年−3年；cn10y5ydif=10年−5年。
  利率倒数：1dividecn10y=1/中国10年期国债利率；1dividecn1y=1/中国1年期国债利率（与 in-0011 reciprocalRate=100/debtInterestRate 同逻辑，返回形式待核）。
  description 原值：我国市场相对较为看重的是10年期与1年期国债利差；长端10年期收益率通常反映市场对未来经济增长前景和通胀的预期，受经济基本面影响较大。
data_source: |
  legulegu data-hub 聚合探针端点 POST /api/get-aggregation-data/preview?token=<MD5(当天 YYYY-MM-DD)>，
  须带 X-CSRF-TOKEN 头（取法见 ACCESS.md），body {"requestedDataKeys":[...]}（每批 ≤20 key）；
  响应 xAxis/series/yAxisNames 与 keys 顺序对齐。本族 chartKey（=series_id 原值）：显式 6 key：`cn10y1ydif`、`cn10y2ydif`、`cn10y3ydif`、`cn10y5ydif`、`1dividecn10y`、`1dividecn1y`，均 vip_blocked
  **权限事实（最终）**：2026-11-29 pass2 逐 key 精审，本族 6 key 均 vip_blocked，
  preview 探针返回 {"restrict":true}，匿名不可取；解锁条件=legulegu 站点会员/登录权限。
  窗口/频率未实测（vip key 无 window_facts 记录），权限开通后逐 key 实测为准，不得断言频率与历史深度。
  ClickHouse 映射：legulegu.series，datahub 系列 series_id=chartKey 原值（如 cn10y1ydif、1dividecn10y），
  与产品页端点族的 <endpoint_slug>:<param>:<field> 约定不同；管道就绪，权限开通即可加载。
computation: |
  1. （权限开通后）按 ACCESS.md 配方取会话 cookie 与 _csrf（GET /stockdata/a-ttm-lyr 取 meta），token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)，并具备会员登录态；
  2. POST preview，requestedDataKeys 按 ≤20 key/批 分批（本族 6 key 分 1 批），限速 ≤1 请求/3 秒；
  3. 解析 xAxis/series，series 与 keys 顺序对齐；若仍 restrict=true 表示权限未开通或存在 key 级权限差异，逐 key 记录，不绕权限；
  4. 按 key 落库，附 chartKey、窗口起点/末端与频率标签（开通后逐 key 实测为准）；
  5. 利差与倒数分别落库；1dividecn10y 与 in-0011 产品页 reciprocalRate（免费月频）交叉核对口径/窗口；
  6. 与 in-0011 免费曲线族（cn_treasury_yield_*）自算利差核对；输出附数据日期与口径核对结果。
unit: 利差为百分点（推断）；倒数为倍（1/%，量纲推断；in-0011 产品页为 100/r 百分比口径，本 key 返回形式待核）
sources:
- title: 乐咕乐股网：数据中心 data-hub（中国国债期限利差与利率倒数系列会员受限子集，2026-11-29 pass2 逐 key 精审 vip_blocked，preview 返回 restrict:true）
  url: https://www.legulegu.com/stockdata/data-hub
  date: '2026-11-29'
- title: 中国债券信息网（中债国债到期收益率原始发布方，推断，站点未声明转引路径；转引）
  url: https://www.chinabond.com.cn/
  date: '2026-11-29'
intended_use: 解锁后观察中国国债曲线形态（10y−1y 最受关注，description 原值）与利率倒数锚，供股债性价比与货币政策预期判断。
limitations: |
  blocked_by_permission：缺的是 legulegu 站点会员/登录权限——2026-11-29 pass2 逐 key 精审，
  preview 探针对本族 6 key 返回 {"restrict":true}，匿名不可取；解锁条件=站点会员权限（开通后逐 key 复测为准）。
  **不得当成否定结论**：指标定义本身有效，只是本环境无数据；权限开通后即可经就绪管道加载，无需重新定义指标。
  窗口/频率/滞后未实测（vip key 无 window_facts 记录），registry frequency 多为 unknown，不得断言频率或历史深度。
  1dividecn10y/1dividecn1y 与 in-0011 产品页 debtInterestRate/reciprocalRate（免费月频）路径不同，权限事实不同，数值须交叉核对。
  中债收益率转引路径未声明（中国债券信息网推断）；利差方向以 name 为准（10y−短端）。
  免费替代：in-0011 已补录 cn_treasury_yield_* 免费曲线族（11 key），自算利差可替代本族部分用途，本族仅作站点口径交叉验证。
  站点免责声明：数据来自第三方自动采集，不保证准确。
created: '2026-11-29'
updated: '2026-11-29'
---

# 中国国债期限利差与利率倒数系列会员受限子集（datahub 6 key）

## 口径说明

- 覆盖（机械匹配 registry key）：显式 6 key：`cn10y1ydif`、`cn10y2ydif`、`cn10y3ydif`、`cn10y5ydif`、`1dividecn10y`、`1dividecn1y`，均 vip_blocked。全量 key 以 registry.json 为准（pass2 逐 key 精审，access_status 为最终事实）。
- 与现有条目关系：in-0011（中国国债/LPR/信用利差族，免费 22 key）提供曲线本体与产品页倒数；本族是利差/倒数 vip 补集，related 互链不重复定义。
- 命名：1dividecn10y/1dividecn1y 以数字开头（站点原值照抄）；cn10y1ydif 等无下划线（站点惯例）。
- ClickHouse 映射：`legulegu.series`，series_id=chartKey 原值（datahub 约定，与产品页 `<endpoint_slug>:<param>:<field>` 不同）；管道就绪，权限开通即可加载。

## 计算步骤

1. （权限开通后）按 ACCESS.md 配方取会话 cookie 与 _csrf（GET /stockdata/a-ttm-lyr 取 meta），token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)，并具备会员登录态；
2. POST preview，requestedDataKeys 按 ≤20 key/批 分批（本族 6 key 分 1 批），限速 ≤1 请求/3 秒；
3. 解析 xAxis/series，series 与 keys 顺序对齐；若仍 restrict=true 表示权限未开通或存在 key 级权限差异，逐 key 记录，不绕权限；
4. 按 key 落库，附 chartKey、窗口起点/末端与频率标签（开通后逐 key 实测为准）；
5. 利差与倒数分别落库；1dividecn10y 与 in-0011 产品页 reciprocalRate（免费月频）交叉核对口径/窗口；
6. 与 in-0011 免费曲线族（cn_treasury_yield_*）自算利差核对；输出附数据日期与口径核对结果。

## 解读注意

- 10y−1y 利差收窄/倒挂常对应宽松预期或衰退担忧（通用解读，description 亦持长端反映增长预期说）；中国曲线倒挂罕见，信号含义与美国不同。
- 利率倒数锚的批判同 in-0011：忽略股权风险溢价，低利率下参考线被动抬升。
- 本条目 blocked_by_permission：缺的是站点会员权限，不是指标无效；解锁前不得引用任何数值读数，解锁后先逐 key 实测窗口/频率再使用。
- 解锁后历史分位须注明实测窗口；preview 免费窗口（如有）不是全历史，长周期分析须另取全量并核实口径。
