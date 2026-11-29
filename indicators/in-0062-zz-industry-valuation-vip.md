---
id: in-0062
type: indicator
title: 中证行业PE/PB系列会员受限子集（datahub zz_pe/zz_dv 字母码+40/60 共 42 key）
status: blocked_by_permission
markets:
- ashare
asset_classes:
- equity
- industry
horizon: 月频推断（参照 in-0001 免费子集实测月频，本 vip 子集未实测不得类比），中长期行业估值观察
related:
- in-0001
formula: |
  中证行业滚动市盈率 PE（zz_pe_*）= 行业总市值 / 行业滚动四季净利润（整体法，推断，参照 in-0001 中证指数计算法：剔除亏损及暂停上市样本）。
  中证行业市净率 PB（zz_dv_*）= 行业总市值 / 行业最新一期财报净资产（整体法，推断）。
  **命名陷阱（沿用 b2 教训）：zz_dv_* 的 registry name 是市净率(pb)不是股息率**（dv 字面误导，以 name 为准）。
  参数维度：中证行业分类字母码 a..s（19 行业）+ 数字码 40/60（金融/房地产），PE/PB 各 19+2=21，共 42 key。
data_source: |
  legulegu data-hub 聚合探针端点 POST /api/get-aggregation-data/preview?token=<MD5(当天 YYYY-MM-DD)>，
  须带 X-CSRF-TOKEN 头（取法见 ACCESS.md），body {"requestedDataKeys":[...]}（每批 ≤20 key）；
  响应 xAxis/series/yAxisNames 与 keys 顺序对齐。本族 chartKey（=series_id 原值）：glob `zz_pe_*`（31）/`zz_dv_*`（31）机械匹配共 62 key：其中 20 key free_json（数字码 06/10/15/20/25/30/35/45/50/55）已由 in-0001 覆盖；本条目覆盖其余 **42 key vip_blocked**（字母码 a..s 19 行业×PE/PB + 40/60×PE/PB）
  **权限事实（最终）**：2026-11-29 pass2 逐 key 精审，本族 42 key 均 vip_blocked，
  preview 探针返回 {"restrict":true}，匿名不可取；解锁条件=legulegu 站点会员/登录权限。
  窗口/频率未实测（vip key 无 window_facts 记录），权限开通后逐 key 实测为准，不得断言频率与历史深度。
  ClickHouse 映射：legulegu.series，datahub 系列 series_id=chartKey 原值（如 zz_pe_c、zz_dv_j），
  与产品页端点族的 <endpoint_slug>:<param>:<field> 约定不同；管道就绪，权限开通即可加载。
computation: |
  1. （权限开通后）按 ACCESS.md 配方取会话 cookie 与 _csrf（GET /stockdata/a-ttm-lyr 取 meta），token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)，并具备会员登录态；
  2. POST preview，requestedDataKeys 按 ≤20 key/批 分批（本族 42 key 分 3 批），限速 ≤1 请求/3 秒；
  3. 解析 xAxis/series，series 与 keys 顺序对齐；若仍 restrict=true 表示权限未开通或存在 key 级权限差异，逐 key 记录，不绕权限；
  4. 按 key 落库，附 chartKey、窗口起点/末端与频率标签（开通后逐 key 实测为准）；
  5. 字母码行业分别落库并附 name 原值；40/60 与 j/k 同名行业（金融/房地产）采样比对是否同值，再决定合并或并列；
  6. 与 in-0001 免费数字码子集跨分类版本比较须先对齐行业定义；输出附数据日期与口径未声明说明。
unit: 倍（PE/PB，无量纲）
sources:
- title: 乐咕乐股网：数据中心 data-hub（中证行业PE/PB系列会员受限子集，2026-11-29 pass2 逐 key 精审 vip_blocked，preview 返回 restrict:true）
  url: https://www.legulegu.com/stockdata/data-hub
  date: '2026-11-29'
intended_use: 解锁后补齐中证行业分类（字母码版）估值观察，与 in-0001 免费数字码子集对照，供行业估值比较与分类版本差异核实。
limitations: |
  blocked_by_permission：缺的是 legulegu 站点会员/登录权限——2026-11-29 pass2 逐 key 精审，
  preview 探针对本族 42 key 返回 {"restrict":true}，匿名不可取；解锁条件=站点会员权限（开通后逐 key 复测为准）。
  **不得当成否定结论**：指标定义本身有效，只是本环境无数据；权限开通后即可经就绪管道加载，无需重新定义指标。
  窗口/频率/滞后未实测（vip key 无 window_facts 记录），registry frequency 多为 unknown，不得断言频率或历史深度。
  字母码分类版本站点未声明（中证行业分类旧版推断）；zz_pe_40/zz_pe_60 与 zz_pe_j/zz_pe_k 行业名相同（金融/房地产），
  疑似不同分类版本或重复封装（推断），解锁后须采样比对，未核实前不得合并。
  窗口未实测：in-0001 免费子集实测 174 点月频（2011-05-31→2026-10-31），本 vip 子集不得类比，须开通后实测。
  与 in-0001 同 glob 族：免费子集在 in-0001，vip 子集在本条目，不重复定义。
  站点免责声明：数据来自第三方自动采集，不保证准确。
created: '2026-11-29'
updated: '2026-11-29'
---

# 中证行业PE/PB系列会员受限子集（datahub zz_pe/zz_dv 字母码+40/60 共 42 key）

## 口径说明

- 覆盖（机械匹配 registry key）：glob `zz_pe_*`（31）/`zz_dv_*`（31）机械匹配共 62 key：其中 20 key free_json（数字码 06/10/15/20/25/30/35/45/50/55）已由 in-0001 覆盖；本条目覆盖其余 **42 key vip_blocked**（字母码 a..s 19 行业×PE/PB + 40/60×PE/PB）。全量 key 以 registry.json 为准（pass2 逐 key 精审，access_status 为最终事实）。
- 字母码行业表（registry name 原值，PE/PB 共用）：a 农、林、牧、渔业；b 采矿业；c 制造业；d 电力、热力、燃气及水的生产和供应业；e 建筑业；f 批发和零售业；g 交通运输、仓储和邮政业；h 住宿和餐饮业；i 信息传输、软件和信息技术服务业；j 金融业；k 房地产业；l 租赁和商务服务业；m 科学研究和技术服务业；n 水利、环境和公共设施管理业；o 居民服务、修理和其他服务业；p 教育；q 卫生和社会工作业；r 文化、体育和娱乐业；s 综合；另 40 金融、60 房地产（与 j/k 同名，待核）。全量以 registry 为准。
- 与现有条目关系：in-0001（行业估值百分位，validated）已覆盖 zz_pe_*/zz_dv_* 免费 20 key 并写明 zz_dv 实为 PB；本条目是其 vip 补集，related 互链。
- ClickHouse 映射：`legulegu.series`，series_id=chartKey 原值（datahub 约定，与产品页 `<endpoint_slug>:<param>:<field>` 不同）；管道就绪，权限开通即可加载。

## 计算步骤

1. （权限开通后）按 ACCESS.md 配方取会话 cookie 与 _csrf（GET /stockdata/a-ttm-lyr 取 meta），token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)，并具备会员登录态；
2. POST preview，requestedDataKeys 按 ≤20 key/批 分批（本族 42 key 分 3 批），限速 ≤1 请求/3 秒；
3. 解析 xAxis/series，series 与 keys 顺序对齐；若仍 restrict=true 表示权限未开通或存在 key 级权限差异，逐 key 记录，不绕权限；
4. 按 key 落库，附 chartKey、窗口起点/末端与频率标签（开通后逐 key 实测为准）；
5. 字母码行业分别落库并附 name 原值；40/60 与 j/k 同名行业（金融/房地产）采样比对是否同值，再决定合并或并列；
6. 与 in-0001 免费数字码子集跨分类版本比较须先对齐行业定义；输出附数据日期与口径未声明说明。

## 解读注意

- 中证行业分类与申万分类（in-0055）行业边界不同，跨分类估值比较前先对齐行业定义。
- 亏损面大的行业 PE 失真，改用 PB（zz_dv_*，注意命名陷阱）；字母码版与数字码版数值差异须先核实分类版本再解读。
- 本条目 blocked_by_permission：缺的是站点会员权限，不是指标无效；解锁前不得引用任何数值读数，解锁后先逐 key 实测窗口/频率再使用。
- 解锁后历史分位须注明实测窗口；preview 免费窗口（如有）不是全历史，长周期分析须另取全量并核实口径。
