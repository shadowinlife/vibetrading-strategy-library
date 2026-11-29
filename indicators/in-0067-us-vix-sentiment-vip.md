---
id: in-0067
type: indicator
title: 美股波动率与情绪系列（datahub VIX/VXN/VXD/CNN恐慌贪心/标普-纳指净值差 5 key，会员权限受限）
status: blocked_by_permission
markets:
- us
asset_classes:
- equity
- index
- volatility
horizon: 日频推断（registry frequency unknown），风险偏好与情绪观察
related:
- in-0021
formula: |
  CBOE 波动率指数（description 原值）：vixusmarketindex=标普500波动率指数 VIX（SPX 近期期权价格隐含的 30 天预期波动率）；
  vxnusmarketindex=纳斯达克100波动率指数 VXN；vxdusmarketindex=道琼斯工业平均指数波动率指数 VXD。
  cnnfearandgreed=CNN 恐慌贪心指标（description：CNN Business 创建，基于七个指标复合：股市波动/市场动量等，0~100 区间为通用知识推断）。
  sp500changeminusnasdaq100=标普500指数净值−纳斯达克100指数净值（name 原值；"净值"口径是否分红再投资未声明）。
data_source: |
  legulegu data-hub 聚合探针端点 POST /api/get-aggregation-data/preview?token=<MD5(当天 YYYY-MM-DD)>，
  须带 X-CSRF-TOKEN 头（取法见 ACCESS.md），body {"requestedDataKeys":[...]}（每批 ≤20 key）；
  响应 xAxis/series/yAxisNames 与 keys 顺序对齐。本族 chartKey（=series_id 原值）：显式 5 key：`vixusmarketindex`、`vxnusmarketindex`、`vxdusmarketindex`、`cnnfearandgreed`、`sp500changeminusnasdaq100`，均 vip_blocked
  **权限事实（最终）**：2026-11-29 pass2 逐 key 精审，本族 5 key 均 vip_blocked，
  preview 探针返回 {"restrict":true}，匿名不可取；解锁条件=legulegu 站点会员/登录权限。
  窗口/频率未实测（vip key 无 window_facts 记录），权限开通后逐 key 实测为准，不得断言频率与历史深度。
  ClickHouse 映射：legulegu.series，datahub 系列 series_id=chartKey 原值（如 vixusmarketindex、cnnfearandgreed），
  与产品页端点族的 <endpoint_slug>:<param>:<field> 约定不同；管道就绪，权限开通即可加载。
computation: |
  1. （权限开通后）按 ACCESS.md 配方取会话 cookie 与 _csrf（GET /stockdata/a-ttm-lyr 取 meta），token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)，并具备会员登录态；
  2. POST preview，requestedDataKeys 按 ≤20 key/批 分批（本族 5 key 分 1 批），限速 ≤1 请求/3 秒；
  3. 解析 xAxis/series，series 与 keys 顺序对齐；若仍 restrict=true 表示权限未开通或存在 key 级权限差异，逐 key 记录，不绕权限；
  4. 按 key 落库，附 chartKey、窗口起点/末端与频率标签（开通后逐 key 实测为准）；
  5. 波动率/情绪/净值差分别落库，附原始来源（CBOE/CNN）标签；
  6. 与 in-0021（CNN 产品页路径）交叉核对口径；输出附数据日期与原始来源说明。
unit: 波动率指数点（年化 % 惯例，推断）；CNN 0~100（推断）；净值差为指数点差（推断）
sources:
- title: 乐咕乐股网：数据中心 data-hub（美股波动率与情绪系列，2026-11-29 pass2 逐 key 精审 vip_blocked，preview 返回 restrict:true）
  url: https://www.legulegu.com/stockdata/data-hub
  date: '2026-11-29'
- title: CBOE（VIX/VXN/VXD 原始编制机构，description 明示；转引，站点未声明转引路径）
  url: https://www.cboe.com/
  date: '2026-11-29'
- title: CNN Business Fear & Greed Index（原始来源，description 明示；转引）
  url: https://edition.cnn.com/markets/fear-and-greed
  date: '2026-11-29'
intended_use: 解锁后判断美股恐慌/贪婪与价值-成长相对强弱（VIX 风险规避、CNN 情绪温度、标普-纳指净值差风格），供跨市场风险偏好判断。
limitations: |
  blocked_by_permission：缺的是 legulegu 站点会员/登录权限——2026-11-29 pass2 逐 key 精审，
  preview 探针对本族 5 key 返回 {"restrict":true}，匿名不可取；解锁条件=站点会员权限（开通后逐 key 复测为准）。
  **不得当成否定结论**：指标定义本身有效，只是本环境无数据；权限开通后即可经就绪管道加载，无需重新定义指标。
  窗口/频率/滞后未实测（vip key 无 window_facts 记录），registry frequency 多为 unknown，不得断言频率或历史深度。
  转引系列，原始来源：CBOE（VIX/VXN/VXD）、CNN Business（Fear & Greed），必须标注。
  与 in-0021（CNN 恐惧贪婪指数，产品页 cnn-fear-and-greed 端点路径）关系：本 key 是 datahub 聚合路径 vip_blocked，
  in-0021 产品页路径权限事实以其条目为准，两条路径不可互相替代，数值须交叉核对。
  sp500changeminusnasdaq100 "净值"口径（分红再投资与否）未声明；VIX 是预期波动率不是方向信号。
  站点免责声明：数据来自第三方自动采集，不保证准确。
created: '2026-11-29'
updated: '2026-11-29'
---

# 美股波动率与情绪系列（datahub VIX/VXN/VXD/CNN恐慌贪心/标普-纳指净值差 5 key，会员权限受限）

## 口径说明

- 覆盖（机械匹配 registry key）：显式 5 key：`vixusmarketindex`、`vxnusmarketindex`、`vxdusmarketindex`、`cnnfearandgreed`、`sp500changeminusnasdaq100`，均 vip_blocked。全量 key 以 registry.json 为准（pass2 逐 key 精审，access_status 为最终事实）。
- 与现有条目关系：in-0021 为 CNN 产品页路径（b1），本族含 datahub cnnfearandgreed key（vip），related 互链不重复定义。
- 命名：key 后缀 usmarketindex 为站点惯例照抄；cnnfearandgreed 全小写无分隔（站点原值）。
- ClickHouse 映射：`legulegu.series`，series_id=chartKey 原值（datahub 约定，与产品页 `<endpoint_slug>:<param>:<field>` 不同）；管道就绪，权限开通即可加载。

## 计算步骤

1. （权限开通后）按 ACCESS.md 配方取会话 cookie 与 _csrf（GET /stockdata/a-ttm-lyr 取 meta），token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)，并具备会员登录态；
2. POST preview，requestedDataKeys 按 ≤20 key/批 分批（本族 5 key 分 1 批），限速 ≤1 请求/3 秒；
3. 解析 xAxis/series，series 与 keys 顺序对齐；若仍 restrict=true 表示权限未开通或存在 key 级权限差异，逐 key 记录，不绕权限；
4. 按 key 落库，附 chartKey、窗口起点/末端与频率标签（开通后逐 key 实测为准）；
5. 波动率/情绪/净值差分别落库，附原始来源（CBOE/CNN）标签；
6. 与 in-0021（CNN 产品页路径）交叉核对口径；输出附数据日期与原始来源说明。

## 解读注意

- VIX 高位=恐慌（常伴随底部区域），低位=自满（顶部辅助证据），均非精确择时（通用解读）；VXN/VXD 与 VIX 分化提示风格间风险定价差异。
- CNN 七指标复合是情绪温度不是估值；与 in-0066 估值合看（情绪极端+估值极端才构成强线索）。
- 本条目 blocked_by_permission：缺的是站点会员权限，不是指标无效；解锁前不得引用任何数值读数，解锁后先逐 key 实测窗口/频率再使用。
- 解锁后历史分位须注明实测窗口；preview 免费窗口（如有）不是全历史，长周期分析须另取全量并核实口径。
