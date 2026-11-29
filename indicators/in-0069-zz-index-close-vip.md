---
id: in-0069
type: indicator
title: 中证红利/行业主题指数收盘系列（datahub zz_index 族 13 key，会员权限受限）
status: blocked_by_permission
markets:
- ashare
asset_classes:
- equity
- index
horizon: 日频推断（registry frequency unknown），红利风格与行业主题观察
related:
- in-0043
- in-0073
formula: |
  中证指数收盘价（description 原值"XX收盘价"，指数点）：
  zz_index_000922.csi=中证红利；zz_index_h30269.csi=红利低波；zz_index_931468.csi=红利质量；zz_index_h30089.csi=红利潜力；
  zz_index_h30094.csi=消费红利；zz_index_399998.sz=中证煤炭指数；zz_index_399986.sz=中证银行；zz_index_000991.sh=中证全指医药卫生指数；
  zz_index_931139.csi=中证消费50指数；zz_index_931186.csi=中证科技50策略指数；zz_index_h30531.csi=中证精工制造指数；
  zz_index_000944.csi=中证内地资源主题指数；zz_index_000934.sh=中证金融地产指数。
data_source: |
  legulegu data-hub 聚合探针端点 POST /api/get-aggregation-data/preview?token=<MD5(当天 YYYY-MM-DD)>，
  须带 X-CSRF-TOKEN 头（取法见 ACCESS.md），body {"requestedDataKeys":[...]}（每批 ≤20 key）；
  响应 xAxis/series/yAxisNames 与 keys 顺序对齐。本族 chartKey（=series_id 原值）：glob `zz_index_*`，共 **13 key**，均 vip_blocked
  **权限事实（最终）**：2026-11-29 pass2 逐 key 精审，本族 13 key 均 vip_blocked，
  preview 探针返回 {"restrict":true}，匿名不可取；解锁条件=legulegu 站点会员/登录权限。
  窗口/频率未实测（vip key 无 window_facts 记录），权限开通后逐 key 实测为准，不得断言频率与历史深度。
  ClickHouse 映射：legulegu.series，datahub 系列 series_id=chartKey 原值（如 zz_index_000922.csi、zz_index_h30269.csi），
  与产品页端点族的 <endpoint_slug>:<param>:<field> 约定不同；管道就绪，权限开通即可加载。
computation: |
  1. （权限开通后）按 ACCESS.md 配方取会话 cookie 与 _csrf（GET /stockdata/a-ttm-lyr 取 meta），token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)，并具备会员登录态；
  2. POST preview，requestedDataKeys 按 ≤20 key/批 分批（本族 13 key 分 1 批），限速 ≤1 请求/3 秒；
  3. 解析 xAxis/series，series 与 keys 顺序对齐；若仍 restrict=true 表示权限未开通或存在 key 级权限差异，逐 key 记录，不绕权限；
  4. 按 key 落库，附 chartKey、窗口起点/末端与频率标签（开通后逐 key 实测为准）；
  5. 红利族（红利/红利低波/红利质量/红利潜力/消费红利）与行业主题族分别标签落库；
  6. 与 in-0073 红利低波相对强弱比值（hldbdivide*）分子同源核对；输出附数据日期与口径未声明说明。
unit: 指数点
sources:
- title: 乐咕乐股网：数据中心 data-hub（中证红利/行业主题指数收盘系列，2026-11-29 pass2 逐 key 精审 vip_blocked，preview 返回 restrict:true）
  url: https://www.legulegu.com/stockdata/data-hub
  date: '2026-11-29'
- title: 中证指数有限公司（中证系列指数原始编制机构，推断，站点未声明转引路径；转引）
  url: https://www.csindex.com.cn/
  date: '2026-11-29'
intended_use: 解锁后观察红利风格与行业主题指数趋势，供红利配置与行业轮动判断（与 in-0043 宽基、in-0073 红利低波相对强弱组合）。
limitations: |
  blocked_by_permission：缺的是 legulegu 站点会员/登录权限——2026-11-29 pass2 逐 key 精审，
  preview 探针对本族 13 key 返回 {"restrict":true}，匿名不可取；解锁条件=站点会员权限（开通后逐 key 复测为准）。
  **不得当成否定结论**：指标定义本身有效，只是本环境无数据；权限开通后即可经就绪管道加载，无需重新定义指标。
  窗口/频率/滞后未实测（vip key 无 window_facts 记录），registry frequency 多为 unknown，不得断言频率或历史深度。
  转引中证指数有限公司（推断，站点未声明转引路径）；指数编制/复权方式未声明。
  代码段混杂（.csi/.sh/.sz 与 h30xxx 自定义段），key 照抄原值；红利族五指数编制差异（质量/潜力/低波因子）站点未声明。
  与 in-0043（A股宽基 index_* 免费族）池不同，不重复编制。
  站点免责声明：数据来自第三方自动采集，不保证准确。
created: '2026-11-29'
updated: '2026-11-29'
---

# 中证红利/行业主题指数收盘系列（datahub zz_index 族 13 key，会员权限受限）

## 口径说明

- 覆盖（机械匹配 registry key）：glob `zz_index_*`，共 **13 key**，均 vip_blocked。全量 key 以 registry.json 为准（pass2 逐 key 精审，access_status 为最终事实）。
- 参数表：13 指数全列于 formula（代码+name），全量以 registry 为准。
- 与现有条目关系：in-0043 覆盖宽基/风格指数收盘（免费），本族为中证红利/行业主题（会员受限），related 互链。
- ClickHouse 映射：`legulegu.series`，series_id=chartKey 原值（datahub 约定，与产品页 `<endpoint_slug>:<param>:<field>` 不同）；管道就绪，权限开通即可加载。

## 计算步骤

1. （权限开通后）按 ACCESS.md 配方取会话 cookie 与 _csrf（GET /stockdata/a-ttm-lyr 取 meta），token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)，并具备会员登录态；
2. POST preview，requestedDataKeys 按 ≤20 key/批 分批（本族 13 key 分 1 批），限速 ≤1 请求/3 秒；
3. 解析 xAxis/series，series 与 keys 顺序对齐；若仍 restrict=true 表示权限未开通或存在 key 级权限差异，逐 key 记录，不绕权限；
4. 按 key 落库，附 chartKey、窗口起点/末端与频率标签（开通后逐 key 实测为准）；
5. 红利族（红利/红利低波/红利质量/红利潜力/消费红利）与行业主题族分别标签落库；
6. 与 in-0073 红利低波相对强弱比值（hldbdivide*）分子同源核对；输出附数据日期与口径未声明说明。

## 解读注意

- 红利族相对宽基走强常对应防御/低利率环境（通用解读），但红利策略拥挤度须另察（in-0048 拥挤度族）。
- 行业主题指数（煤炭/银行/医药等）与申万行业指数（in-0056）分类口径不同，数值不可直接互换。
- 本条目 blocked_by_permission：缺的是站点会员权限，不是指标无效；解锁前不得引用任何数值读数，解锁后先逐 key 实测窗口/频率再使用。
- 解锁后历史分位须注明实测窗口；preview 免费窗口（如有）不是全历史，长周期分析须另取全量并核实口径。
