---
id: in-0071
type: indicator
title: 中国宏观杠杆率系列（datahub NIFD 部门杠杆率 8 key，转引国家资产负债表研究中心，会员权限受限）
status: blocked_by_permission
markets:
- ashare
asset_classes:
- macro
- credit
horizon: 季频推断（NIFD 季度发布，通用知识推断），宏观债务周期观察
related:
- in-0052
- in-0038
formula: |
  宏观杠杆率 = 部门债务余额 / GDP（NIFD 口径，通用知识推断；description 原值：数据来源国家资产负债表研究中心）。
  8 key（name 原值）：cn_household_lr=居民部门；cn_general_governmentr=政府部门；cn_central_government_lr=中央政府；
  cn_local_government_lr=地方政府；cn_non_financial_corporations_lr=非金融企业部门；cn_non_financial_sector_r=实体经济部门；
  cn_financial_sector_asset_sider=金融部门资产方；cn_financial_sector_liability_sider=金融部门负债方。
data_source: |
  legulegu data-hub 聚合探针端点 POST /api/get-aggregation-data/preview?token=<MD5(当天 YYYY-MM-DD)>，
  须带 X-CSRF-TOKEN 头（取法见 ACCESS.md），body {"requestedDataKeys":[...]}（每批 ≤20 key）；
  响应 xAxis/series/yAxisNames 与 keys 顺序对齐。本族 chartKey（=series_id 原值）：显式 8 key：`cn_household_lr`、`cn_general_governmentr`、`cn_central_government_lr`、`cn_local_government_lr`、`cn_non_financial_corporations_lr`、`cn_non_financial_sector_r`、`cn_financial_sector_asset_sider`、`cn_financial_sector_liability_sider`，均 vip_blocked
  **权限事实（最终）**：2026-11-29 pass2 逐 key 精审，本族 8 key 均 vip_blocked，
  preview 探针返回 {"restrict":true}，匿名不可取；解锁条件=legulegu 站点会员/登录权限。
  窗口/频率未实测（vip key 无 window_facts 记录），权限开通后逐 key 实测为准，不得断言频率与历史深度。
  ClickHouse 映射：legulegu.series，datahub 系列 series_id=chartKey 原值（如 cn_household_lr、cn_non_financial_sector_r），
  与产品页端点族的 <endpoint_slug>:<param>:<field> 约定不同；管道就绪，权限开通即可加载。
computation: |
  1. （权限开通后）按 ACCESS.md 配方取会话 cookie 与 _csrf（GET /stockdata/a-ttm-lyr 取 meta），token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)，并具备会员登录态；
  2. POST preview，requestedDataKeys 按 ≤20 key/批 分批（本族 8 key 分 1 批），限速 ≤1 请求/3 秒；
  3. 解析 xAxis/series，series 与 keys 顺序对齐；若仍 restrict=true 表示权限未开通或存在 key 级权限差异，逐 key 记录，不绕权限；
  4. 按 key 落库，附 chartKey、窗口起点/末端与频率标签（开通后逐 key 实测为准）；
  5. 按部门落库，key 拼写原样保留（cn_general_governmentr 无下划线、cn_non_financial_sector_r 截断、sider 后缀，均为站点原值）；
  6. 与 in-0052 免费环比变化 key（cn_household_lr_mom_change/cn_general_government_r_mom_change）组合；输出附数据日期与原始来源（NIFD）说明。
unit: '%（杠杆率，推断）'
sources:
- title: 乐咕乐股网：数据中心 data-hub（中国宏观杠杆率系列，2026-11-29 pass2 逐 key 精审 vip_blocked，preview 返回 restrict:true）
  url: https://www.legulegu.com/stockdata/data-hub
  date: '2026-11-29'
- title: 国家资产负债表研究中心 NIFD（中国宏观杠杆率原始发布机构，description 原值；转引，站点未声明转引路径）
  url: http://www.nifd.cn/
  date: '2026-11-29'
intended_use: 解锁后判断宏观债务周期与部门杠杆结构（居民/政府/非金融企业/金融），供长期金融风险与政策空间判断。
limitations: |
  blocked_by_permission：缺的是 legulegu 站点会员/登录权限——2026-11-29 pass2 逐 key 精审，
  preview 探针对本族 8 key 返回 {"restrict":true}，匿名不可取；解锁条件=站点会员权限（开通后逐 key 复测为准）。
  **不得当成否定结论**：指标定义本身有效，只是本环境无数据；权限开通后即可经就绪管道加载，无需重新定义指标。
  窗口/频率/滞后未实测（vip key 无 window_facts 记录），registry frequency 多为 unknown，不得断言频率或历史深度。
  原始来源：国家资产负债表研究中心（NIFD，description 原值），转引必须标注；季频推断（NIFD 季度发布，通用知识）。
  金融部门资产方/负债方口径与实体经济部门不同（金融同业资产/负债），不可直接加总；实体经济部门≈居民+政府+非金融企业（NIFD 口径，推断）。
  免费环比变化 2 key（cn_household_lr_mom_change/cn_general_government_r_mom_change）在 in-0052，水平值在本条目，组合须对齐窗口。
  key 命名不规则（站点原值照抄，防断 series_id 映射）。
  站点免责声明：数据来自第三方自动采集，不保证准确。
created: '2026-11-29'
updated: '2026-11-29'
---

# 中国宏观杠杆率系列（datahub NIFD 部门杠杆率 8 key，转引国家资产负债表研究中心，会员权限受限）

## 口径说明

- 覆盖（机械匹配 registry key）：显式 8 key：`cn_household_lr`、`cn_general_governmentr`、`cn_central_government_lr`、`cn_local_government_lr`、`cn_non_financial_corporations_lr`、`cn_non_financial_sector_r`、`cn_financial_sector_asset_sider`、`cn_financial_sector_liability_sider`，均 vip_blocked。全量 key 以 registry.json 为准（pass2 逐 key 精审，access_status 为最终事实）。
- 与现有条目关系：in-0052（宏观增长物价流动性）补录免费环比变化 2 key；in-0038（信贷/居民存款）为债务结构互补，related 互链。
- 命名陷阱：cn_general_governmentr（无下划线）与免费 key cn_general_government_r_mom_change（有下划线）拼写不同，均照抄原值。
- ClickHouse 映射：`legulegu.series`，series_id=chartKey 原值（datahub 约定，与产品页 `<endpoint_slug>:<param>:<field>` 不同）；管道就绪，权限开通即可加载。

## 计算步骤

1. （权限开通后）按 ACCESS.md 配方取会话 cookie 与 _csrf（GET /stockdata/a-ttm-lyr 取 meta），token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)，并具备会员登录态；
2. POST preview，requestedDataKeys 按 ≤20 key/批 分批（本族 8 key 分 1 批），限速 ≤1 请求/3 秒；
3. 解析 xAxis/series，series 与 keys 顺序对齐；若仍 restrict=true 表示权限未开通或存在 key 级权限差异，逐 key 记录，不绕权限；
4. 按 key 落库，附 chartKey、窗口起点/末端与频率标签（开通后逐 key 实测为准）；
5. 按部门落库，key 拼写原样保留（cn_general_governmentr 无下划线、cn_non_financial_sector_r 截断、sider 后缀，均为站点原值）；
6. 与 in-0052 免费环比变化 key（cn_household_lr_mom_change/cn_general_government_r_mom_change）组合；输出附数据日期与原始来源（NIFD）说明。

## 解读注意

- 杠杆率增速放缓/去化常对应信用收缩与增长压力（通用解读）；部门间杠杆迁移（如企业→政府）提示政策对冲。
- 杠杆率水平跨国比较须注意金融结构差异（间接融资为主的经济体企业杠杆偏高，推断）。
- 本条目 blocked_by_permission：缺的是站点会员权限，不是指标无效；解锁前不得引用任何数值读数，解锁后先逐 key 实测窗口/频率再使用。
- 解锁后历史分位须注明实测窗口；preview 免费窗口（如有）不是全历史，长周期分析须另取全量并核实口径。
