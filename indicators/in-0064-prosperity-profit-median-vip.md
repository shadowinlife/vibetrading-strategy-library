---
id: in-0064
type: indicator
title: 景气度：归母净利润同比增长中位数系列（datahub mid_profit 申万行业+指数 34 key，会员权限受限）
status: blocked_by_permission
markets:
- ashare
asset_classes:
- equity
- industry
horizon: 财报季驱动（description：公告家数达 4000 家以上开始更新最新公告期并每日更新），中观景气观察
related:
- in-0026
- in-0030
formula: |
  指数/板块成分股归属母公司股东的净利润同比增长率(%)的**中位数**（description 原值：即指数或板块的成分股的财报中位数值）。
  特别说明（description 原值）：该值最新财报已公告家数达到 4000 家以上时，开始更新最新公告期的中位数值，并每日更新。
  参数维度：申万一级行业 31（mid_profit_801*.si）+ 沪深300/中证500/中证1000（mid_profit_000300.sh / mid_profit_000905.sh / mid_profit_000852.sh）。
data_source: |
  legulegu data-hub 聚合探针端点 POST /api/get-aggregation-data/preview?token=<MD5(当天 YYYY-MM-DD)>，
  须带 X-CSRF-TOKEN 头（取法见 ACCESS.md），body {"requestedDataKeys":[...]}（每批 ≤20 key）；
  响应 xAxis/series/yAxisNames 与 keys 顺序对齐。本族 chartKey（=series_id 原值）：glob `mid_profit_*` 机械匹配 35 key：其中 mid_profit_all（全部a股）free_json 已由 in-0026 覆盖（实测停更 2025-07）；本条目覆盖其余 **34 key vip_blocked**（申万一级 31 + 指数 3）
  **权限事实（最终）**：2026-11-29 pass2 逐 key 精审，本族 34 key 均 vip_blocked，
  preview 探针返回 {"restrict":true}，匿名不可取；解锁条件=legulegu 站点会员/登录权限。
  窗口/频率未实测（vip key 无 window_facts 记录），权限开通后逐 key 实测为准，不得断言频率与历史深度。
  ClickHouse 映射：legulegu.series，datahub 系列 series_id=chartKey 原值（如 mid_profit_801120.si、mid_profit_000300.sh），
  与产品页端点族的 <endpoint_slug>:<param>:<field> 约定不同；管道就绪，权限开通即可加载。
computation: |
  1. （权限开通后）按 ACCESS.md 配方取会话 cookie 与 _csrf（GET /stockdata/a-ttm-lyr 取 meta），token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)，并具备会员登录态；
  2. POST preview，requestedDataKeys 按 ≤20 key/批 分批（本族 34 key 分 2 批），限速 ≤1 请求/3 秒；
  3. 解析 xAxis/series，series 与 keys 顺序对齐；若仍 restrict=true 表示权限未开通或存在 key 级权限差异，逐 key 记录，不绕权限；
  4. 按 key 落库，附 chartKey、窗口起点/末端与频率标签（开通后逐 key 实测为准）；
  5. 按行业/指数落库并附 name 原值；标注最新公告期与公告进度（4000 家阈值），未达阈值期读数为旧期；
  6. 与 in-0063 营收中位数交叉验证（营收增而利润降=利润率承压）；输出附数据日期、公告期与阈值说明。
unit: '%（归母净利润同比增长率中位数）'
sources:
- title: 乐咕乐股网：数据中心 data-hub（景气度：归母净利润同比增长中位数系列，2026-11-29 pass2 逐 key 精审 vip_blocked，preview 返回 restrict:true）
  url: https://www.legulegu.com/stockdata/data-hub
  date: '2026-11-29'
intended_use: 解锁后判断行业/指数利润侧景气中位数拐头，供盈利周期与行业比较（与 in-0063 营收侧、in-0026 全A免费 key 组合）。
limitations: |
  blocked_by_permission：缺的是 legulegu 站点会员/登录权限——2026-11-29 pass2 逐 key 精审，
  preview 探针对本族 34 key 返回 {"restrict":true}，匿名不可取；解锁条件=站点会员权限（开通后逐 key 复测为准）。
  **不得当成否定结论**：指标定义本身有效，只是本环境无数据；权限开通后即可经就绪管道加载，无需重新定义指标。
  窗口/频率/滞后未实测（vip key 无 window_facts 记录），registry frequency 多为 unknown，不得断言频率或历史深度。
  4000 家公告阈值（description 原值）同 in-0063；净利润同比基数效应比营收更强（亏损/微利年同比爆炸，通用解读）。
  全A免费 key mid_profit_all 在 in-0026（实测 199 点停更 2025-07），本 vip 子集窗口未实测，不得类比免费 key 的停更事实。
  申万分类版本修订使历史不可比；财报发布滞后 1~4 个月。
  站点免责声明：数据来自第三方自动采集，不保证准确。
created: '2026-11-29'
updated: '2026-11-29'
---

# 景气度：归母净利润同比增长中位数系列（datahub mid_profit 申万行业+指数 34 key，会员权限受限）

## 口径说明

- 覆盖（机械匹配 registry key）：glob `mid_profit_*` 机械匹配 35 key：其中 mid_profit_all（全部a股）free_json 已由 in-0026 覆盖（实测停更 2025-07）；本条目覆盖其余 **34 key vip_blocked**（申万一级 31 + 指数 3）。全量 key 以 registry.json 为准（pass2 逐 key 精审，access_status 为最终事实）。
- 参数表摘要：申万一级 31 行业（代码表同 in-0055）+ 沪深300/中证500/中证1000 三指数，全量以 registry 为准。
- 与现有条目关系：in-0026 覆盖免费 mid_profit_all（停更 2025-07）与产品页路径；本族是行业/指数参数化 vip 子集，related 互链。
- ClickHouse 映射：`legulegu.series`，series_id=chartKey 原值（datahub 约定，与产品页 `<endpoint_slug>:<param>:<field>` 不同）；管道就绪，权限开通即可加载。

## 计算步骤

1. （权限开通后）按 ACCESS.md 配方取会话 cookie 与 _csrf（GET /stockdata/a-ttm-lyr 取 meta），token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)，并具备会员登录态；
2. POST preview，requestedDataKeys 按 ≤20 key/批 分批（本族 34 key 分 2 批），限速 ≤1 请求/3 秒；
3. 解析 xAxis/series，series 与 keys 顺序对齐；若仍 restrict=true 表示权限未开通或存在 key 级权限差异，逐 key 记录，不绕权限；
4. 按 key 落库，附 chartKey、窗口起点/末端与频率标签（开通后逐 key 实测为准）；
5. 按行业/指数落库并附 name 原值；标注最新公告期与公告进度（4000 家阈值），未达阈值期读数为旧期；
6. 与 in-0063 营收中位数交叉验证（营收增而利润降=利润率承压）；输出附数据日期、公告期与阈值说明。

## 解读注意

- 利润中位数与营收中位数（in-0063）背离提示利润率变化：营收增利润降=成本挤压/价格战，营收降利润增=收缩提效（解读，推断）。
- 季频阶梯跳变不是连续信号；三级行业样本少时中位数噪声大（参照 in-0001 小样本警示，本族为一级行业）。
- 本条目 blocked_by_permission：缺的是站点会员权限，不是指标无效；解锁前不得引用任何数值读数，解锁后先逐 key 实测窗口/频率再使用。
- 解锁后历史分位须注明实测窗口；preview 免费窗口（如有）不是全历史，长周期分析须另取全量并核实口径。
