---
id: in-0059
type: indicator
title: 公募基金申万行业持有比例系列（datahub fund_sw 行业族 165 key，会员权限受限）
status: blocked_by_permission
markets:
- ashare
asset_classes:
- equity
- fund
- industry
horizon: 季频推断（基金持仓季报披露，通用知识推断），机构配置结构观察
related:
- in-0027
- in-0028
- in-0029
- in-0060
formula: |
  【行业】公募基金持有比例(%)（name 原值），口径站点未声明，推断为公募基金持仓的行业分布
  （行业持仓市值 / 基金总持仓市值），亦可能为相对行业自由流通市值的配置比例（超配/低配），解锁后须采样核实。
  参数维度：申万一级+二级行业代码，共 165 个（一级 31 + 二级 134，含 801991 航空机场、801992 航运港口、801993 旅游及景区、801994 教育、801995 电视广播ⅱ 等，全量以 registry 为准）。
data_source: |
  legulegu data-hub 聚合探针端点 POST /api/get-aggregation-data/preview?token=<MD5(当天 YYYY-MM-DD)>，
  须带 X-CSRF-TOKEN 头（取法见 ACCESS.md），body {"requestedDataKeys":[...]}（每批 ≤20 key）；
  响应 xAxis/series/yAxisNames 与 keys 顺序对齐。本族 chartKey（=series_id 原值）：glob `fund_sw_*.si`，共 **165 key**，均 vip_blocked（另有 4 个非 .si 的 top10 仓位 key 归 in-0060）
  **权限事实（最终）**：2026-11-29 pass2 逐 key 精审，本族 165 key 均 vip_blocked，
  preview 探针返回 {"restrict":true}，匿名不可取；解锁条件=legulegu 站点会员/登录权限。
  窗口/频率未实测（vip key 无 window_facts 记录），权限开通后逐 key 实测为准，不得断言频率与历史深度。
  ClickHouse 映射：legulegu.series，datahub 系列 series_id=chartKey 原值（如 fund_sw_801150.si、fund_sw_801081.si），
  与产品页端点族的 <endpoint_slug>:<param>:<field> 约定不同；管道就绪，权限开通即可加载。
computation: |
  1. （权限开通后）按 ACCESS.md 配方取会话 cookie 与 _csrf（GET /stockdata/a-ttm-lyr 取 meta），token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)，并具备会员登录态；
  2. POST preview，requestedDataKeys 按 ≤20 key/批 分批（本族 165 key 分 9 批），限速 ≤1 请求/3 秒；
  3. 解析 xAxis/series，series 与 keys 顺序对齐；若仍 restrict=true 表示权限未开通或存在 key 级权限差异，逐 key 记录，不绕权限；
  4. 按 key 落库，附 chartKey、窗口起点/末端与频率标签（开通后逐 key 实测为准）；
  5. 先采样核实口径（持仓分布 vs 超配比例）与披露期（季报推断），再用于配置结构分析；
  6. 与 in-0058 行业拥挤度、in-0055 行业估值组合判断基金抱团；输出附数据日期与口径核实结果。
unit: '%（持有比例）'
sources:
- title: 乐咕乐股网：数据中心 data-hub（公募基金申万行业持有比例系列，2026-11-29 pass2 逐 key 精审 vip_blocked，preview 返回 restrict:true）
  url: https://www.legulegu.com/stockdata/data-hub
  date: '2026-11-29'
intended_use: 解锁后观察公募基金行业配置结构与抱团方向，供机构行为与行业拥挤风险判断（与 in-0058 拥挤度、in-0060 仓位组合）。
limitations: |
  blocked_by_permission：缺的是 legulegu 站点会员/登录权限——2026-11-29 pass2 逐 key 精审，
  preview 探针对本族 165 key 返回 {"restrict":true}，匿名不可取；解锁条件=站点会员权限（开通后逐 key 复测为准）。
  **不得当成否定结论**：指标定义本身有效，只是本环境无数据；权限开通后即可经就绪管道加载，无需重新定义指标。
  窗口/频率/滞后未实测（vip key 无 window_facts 记录），registry frequency 多为 unknown，不得断言频率或历史深度。
  口径（持仓分布/超配）未声明是本条目最大不确定性；季频推断（基金季报披露），滞后 1~4 个月（通用知识推断），不得当实时配置。
  重仓股（top10）口径还是全持仓口径未声明（对照 in-0060 明示 top10）；行业分类版本未声明。
  与 in-0027/0028/0029（周频仓位估计，免费）频率与口径不同，不可互换。
  站点免责声明：数据来自第三方自动采集，不保证准确。
created: '2026-11-29'
updated: '2026-11-29'
---

# 公募基金申万行业持有比例系列（datahub fund_sw 行业族 165 key，会员权限受限）

## 口径说明

- 覆盖（机械匹配 registry key）：glob `fund_sw_*.si`，共 **165 key**，均 vip_blocked（另有 4 个非 .si 的 top10 仓位 key 归 in-0060）。全量 key 以 registry.json 为准（pass2 逐 key 精审，access_status 为最终事实）。
- 参数表摘要：申万一级+二级 165 行业（如 801010 农林牧渔、801081 半导体、801125 白酒ⅱ、801150 医药生物、801735 光伏设备、801780 银行等），全量以 registry 为准。
- 与现有条目关系：in-0027/0028/0029 为基金股票/平衡/灵活仓位周频估计（免费），本族是行业持有比例（会员受限），维度不同，related 互链。
- ClickHouse 映射：`legulegu.series`，series_id=chartKey 原值（datahub 约定，与产品页 `<endpoint_slug>:<param>:<field>` 不同）；管道就绪，权限开通即可加载。

## 计算步骤

1. （权限开通后）按 ACCESS.md 配方取会话 cookie 与 _csrf（GET /stockdata/a-ttm-lyr 取 meta），token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)，并具备会员登录态；
2. POST preview，requestedDataKeys 按 ≤20 key/批 分批（本族 165 key 分 9 批），限速 ≤1 请求/3 秒；
3. 解析 xAxis/series，series 与 keys 顺序对齐；若仍 restrict=true 表示权限未开通或存在 key 级权限差异，逐 key 记录，不绕权限；
4. 按 key 落库，附 chartKey、窗口起点/末端与频率标签（开通后逐 key 实测为准）；
5. 先采样核实口径（持仓分布 vs 超配比例）与披露期（季报推断），再用于配置结构分析；
6. 与 in-0058 行业拥挤度、in-0055 行业估值组合判断基金抱团；输出附数据日期与口径核实结果。

## 解读注意

- 基金持有比例抬升=机构加仓该行业；与行业拥挤度（in-0058）同高时抱团瓦解风险叠加（解读，推断）。
- 季报披露滞后使配置读数落后市场，极端行情中基金实际仓位可能已大幅偏离披露值。
- 本条目 blocked_by_permission：缺的是站点会员权限，不是指标无效；解锁前不得引用任何数值读数，解锁后先逐 key 实测窗口/频率再使用。
- 解锁后历史分位须注明实测窗口；preview 免费窗口（如有）不是全历史，长周期分析须另取全量并核实口径。
