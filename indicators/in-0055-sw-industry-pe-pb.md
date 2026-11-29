---
id: in-0055
type: indicator
title: 申万行业滚动PE/PB系列（datahub sw_pe/sw_pb 族 62 key，会员权限受限）
status: blocked_by_permission
markets:
- ashare
asset_classes:
- equity
- industry
horizon: 日频尺度推断（registry frequency 仅个别 key 标 daily，其余 unknown），中长期行业估值观察
related:
- in-0001
- in-0005
- in-0006
- in-0056
- in-0058
formula: |
  申万行业滚动市盈率 PE（sw_pe_*.si，31 key）= 行业成分股总市值 / 成分股滚动四季净利润（整体法，推断；
  站点口径未随接口声明，参考 in-0001 申万行业一览页的中证指数计算法：剔除亏损及暂停上市样本）。
  申万行业市净率 PB（sw_pb_*.si，31 key）= 行业成分股总市值 / 成分股最新一期财报净资产（整体法，推断）。
  参数维度：申万一级行业代码（801010.SI..801980.SI，31 个行业，2021 版分类推断，以 registry 为准）。
data_source: |
  legulegu data-hub 聚合探针端点 POST /api/get-aggregation-data/preview?token=<MD5(当天 YYYY-MM-DD)>，
  须带 X-CSRF-TOKEN 头（取法见 ACCESS.md），body {"requestedDataKeys":[...]}（每批 ≤20 key）；
  响应 xAxis/series/yAxisNames 与 keys 顺序对齐。本族 chartKey（=series_id 原值）：glob `sw_pe_*.si`（31）+ `sw_pb_*.si`（31），共 **62 key**，均 vip_blocked
  **权限事实（最终）**：2026-11-29 pass2 逐 key 精审，本族 62 key 均 vip_blocked，
  preview 探针返回 {"restrict":true}，匿名不可取；解锁条件=legulegu 站点会员/登录权限。
  窗口/频率未实测（vip key 无 window_facts 记录），权限开通后逐 key 实测为准，不得断言频率与历史深度。
  ClickHouse 映射：legulegu.series，datahub 系列 series_id=chartKey 原值（如 sw_pe_801150.si、sw_pb_801010.si），
  与产品页端点族的 <endpoint_slug>:<param>:<field> 约定不同；管道就绪，权限开通即可加载。
computation: |
  1. （权限开通后）按 ACCESS.md 配方取会话 cookie 与 _csrf（GET /stockdata/a-ttm-lyr 取 meta），token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)，并具备会员登录态；
  2. POST preview，requestedDataKeys 按 ≤20 key/批 分批（本族 62 key 分 4 批），限速 ≤1 请求/3 秒；
  3. 解析 xAxis/series，series 与 keys 顺序对齐；若仍 restrict=true 表示权限未开通或存在 key 级权限差异，逐 key 记录，不绕权限；
  4. 按 key 落库，附 chartKey、窗口起点/末端与频率标签（开通后逐 key 实测为准）；
  5. PE/PB 分别落库并附行业名（registry name 原值）；行业分类版本修订处打断点标记；
  6. 与 in-0001 自算申万整体法、in-0062 中证行业系列交叉核对口径后再比较；输出附数据日期与口径未声明说明。
unit: 倍（PE/PB，无量纲）
sources:
- title: 乐咕乐股网：数据中心 data-hub（申万行业滚动PE/PB系列，2026-11-29 pass2 逐 key 精审 vip_blocked，preview 返回 restrict:true）
  url: https://www.legulegu.com/stockdata/data-hub
  date: '2026-11-29'
intended_use: 解锁后观察申万一级行业估值水平与跨行业比较，配合 in-0001 历史分位框架判断行业高估/低估与估值均值回归机会。
limitations: |
  blocked_by_permission：缺的是 legulegu 站点会员/登录权限——2026-11-29 pass2 逐 key 精审，
  preview 探针对本族 62 key 返回 {"restrict":true}，匿名不可取；解锁条件=站点会员权限（开通后逐 key 复测为准）。
  **不得当成否定结论**：指标定义本身有效，只是本环境无数据；权限开通后即可经就绪管道加载，无需重新定义指标。
  窗口/频率/滞后未实测（vip key 无 window_facts 记录），registry frequency 多为 unknown，不得断言频率或历史深度。
  PE 整体法/亏损剔除规则站点未声明（推断）；行业分类版本（2021 版推断）修订使历史不可比。
  **状态陷阱**：sw_pe_801150.si 的 registry note 残留"2026-11-28 单点探针实证匿名可取"旧事实，
  pass2 逐 key 精审终判 vip_blocked——access_status 为最终事实，旧 note 不得当作当前权限依据。
  与 in-0001（中证行业 zz_* 免费子集+申万自算）分类口径不同，数值不可直接互换。
  站点免责声明：数据来自第三方自动采集，不保证准确。
created: '2026-11-29'
updated: '2026-11-29'
---

# 申万行业滚动PE/PB系列（datahub sw_pe/sw_pb 族 62 key，会员权限受限）

## 口径说明

- 覆盖（机械匹配 registry key）：glob `sw_pe_*.si`（31）+ `sw_pb_*.si`（31），共 **62 key**，均 vip_blocked。全量 key 以 registry.json 为准（pass2 逐 key 精审，access_status 为最终事实）。
- 行业参数表（申万一级 31 行业，PE/PB 共用同一代码表，name 原值）：801010 农林牧渔、801030 基础化工、801040 钢铁、801050 有色金属、801080 电子、801110 家用电器、801120 食品饮料、801130 纺织服饰、801140 轻工制造、801150 医药生物、801160 公用事业、801170 交通运输、801180 房地产、801200 商贸零售、801210 社会服务、801230 综合、801710 建筑材料、801720 建筑装饰、801730 电力设备、801740 国防军工、801750 计算机、801760 传媒、801770 通信、801780 银行、801790 非银金融、801880 汽车、801890 机械设备、801950 煤炭、801960 石油石化、801970 环保、801980 美容护理（全量 key 以 registry 为准）。
- 与现有条目关系：in-0001 主口径为申万整体法自算+中证行业 datahub 免费子集；本族是申万行业 datahub 现成 PE/PB（会员受限），related 互链不重复定义。in-0056 行业收盘价、in-0058 行业拥挤度同参数表。
- ClickHouse 映射：`legulegu.series`，series_id=chartKey 原值（datahub 约定，与产品页 `<endpoint_slug>:<param>:<field>` 不同）；管道就绪，权限开通即可加载。

## 计算步骤

1. （权限开通后）按 ACCESS.md 配方取会话 cookie 与 _csrf（GET /stockdata/a-ttm-lyr 取 meta），token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)，并具备会员登录态；
2. POST preview，requestedDataKeys 按 ≤20 key/批 分批（本族 62 key 分 4 批），限速 ≤1 请求/3 秒；
3. 解析 xAxis/series，series 与 keys 顺序对齐；若仍 restrict=true 表示权限未开通或存在 key 级权限差异，逐 key 记录，不绕权限；
4. 按 key 落库，附 chartKey、窗口起点/末端与频率标签（开通后逐 key 实测为准）；
5. PE/PB 分别落库并附行业名（registry name 原值）；行业分类版本修订处打断点标记；
6. 与 in-0001 自算申万整体法、in-0062 中证行业系列交叉核对口径后再比较；输出附数据日期与口径未声明说明。

## 解读注意

- 行业 PE 高低须结合盈利周期：亏损面大的行业 PE 失真，改用 PB（本族 sw_pb_*）或正常化盈利（通用解读）。
- 申万分类与中证分类（in-0062）行业边界不同，跨分类比较前先对齐行业定义。
- 本条目 blocked_by_permission：缺的是站点会员权限，不是指标无效；解锁前不得引用任何数值读数，解锁后先逐 key 实测窗口/频率再使用。
- 解锁后历史分位须注明实测窗口；preview 免费窗口（如有）不是全历史，长周期分析须另取全量并核实口径。
