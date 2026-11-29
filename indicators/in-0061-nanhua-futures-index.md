---
id: in-0061
type: indicator
title: 南华期货指数系列（datahub nh_qh_index 族 56 key，转引南华期货，会员权限受限）
status: blocked_by_permission
markets:
- ashare
asset_classes:
- commodity
- index
horizon: 日频推断（registry frequency unknown），商品趋势与通胀观察
related:
- in-0054
- in-0022
- in-0044
formula: |
  南华期货指数（指数点），原始来源：南华期货（registry original_source 原值）。
  综合/板块指数 8 key：南华商品指数 nhci、工业品指数 nhii、农产品指数 nhai、金属指数 nhmi、
  有色金属指数 nhnfi、贵金属指数 nhpmi、黑色指数 nhfi、能化指数 nheci。
  单品种指数 48 key：南华沪铜 cu、沪黄金 au、沪银 ag、沪铝 al、沪镍 ni、沪锡 sn、沪铅 pb、沪锌 zn、
  沪螺钢 rb、沪热轧卷板 hc、沪线材 wr、沪天胶 ru、沪燃油 fu、沪石油沥青 bu、
  连铁矿石 i、连焦炭 j、连焦煤 jm、连豆粕 m、连豆油 y、连棕油 p、连玉米 c、连玉米淀粉 cs、连大豆 a、
  连鸡蛋 jd、连聚丙烯 pp、连聚氯乙烯 v、连乙烯 l、连胶合板 bb、连纤维板 fb、
  郑白糖 sr、郑棉花 cf、郑棉纱 cy、郑苹果 ap、郑玻璃 fg、郑甲醇 me、郑精对苯二甲酸 ta、郑动力煤 tc、
  郑硅铁 sf、郑锰硅 sm、郑菜籽粕 rm、郑菜油 ro、郑油菜籽 rs、郑籼稻 er、郑粳稻 jr、郑晚籼稻 lr、郑强麦 ws、纸浆 sp、原油 sc。
  编制方法（加权/展期规则）为南华期货官方口径，站点未声明。
data_source: |
  legulegu data-hub 聚合探针端点 POST /api/get-aggregation-data/preview?token=<MD5(当天 YYYY-MM-DD)>，
  须带 X-CSRF-TOKEN 头（取法见 ACCESS.md），body {"requestedDataKeys":[...]}（每批 ≤20 key）；
  响应 xAxis/series/yAxisNames 与 keys 顺序对齐。本族 chartKey（=series_id 原值）：glob `nh_qh_index*.nh`，共 **56 key**（8 综合/板块 + 48 单品种），均 vip_blocked
  **权限事实（最终）**：2026-11-29 pass2 逐 key 精审，本族 56 key 均 vip_blocked，
  preview 探针返回 {"restrict":true}，匿名不可取；解锁条件=legulegu 站点会员/登录权限。
  窗口/频率未实测（vip key 无 window_facts 记录），权限开通后逐 key 实测为准，不得断言频率与历史深度。
  ClickHouse 映射：legulegu.series，datahub 系列 series_id=chartKey 原值（如 nh_qh_indexcu.nh、nh_qh_indexnhci.nh），
  与产品页端点族的 <endpoint_slug>:<param>:<field> 约定不同；管道就绪，权限开通即可加载。
computation: |
  1. （权限开通后）按 ACCESS.md 配方取会话 cookie 与 _csrf（GET /stockdata/a-ttm-lyr 取 meta），token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)，并具备会员登录态；
  2. POST preview，requestedDataKeys 按 ≤20 key/批 分批（本族 56 key 分 3 批），限速 ≤1 请求/3 秒；
  3. 解析 xAxis/series，series 与 keys 顺序对齐；若仍 restrict=true 表示权限未开通或存在 key 级权限差异，逐 key 记录，不绕权限；
  4. 按 key 落库，附 chartKey、窗口起点/末端与频率标签（开通后逐 key 实测为准）；
  5. 综合/板块与单品种分别落库，附品种名（registry name 原值，如"南华沪螺钢指数"照抄）；
  6. 与 in-0054 铜期货价格、in-0022 金银比交叉印证；输出附数据日期与原始来源（南华期货）说明。
unit: 指数点
sources:
- title: 乐咕乐股网：数据中心 data-hub（南华期货指数系列，2026-11-29 pass2 逐 key 精审 vip_blocked，preview 返回 restrict:true）
  url: https://www.legulegu.com/stockdata/data-hub
  date: '2026-11-29'
- title: 南华期货股份有限公司（南华期货指数原始编制机构，registry original_source 原值；转引，站点未声明转引路径）
  url: https://www.nanhua.net/
  date: '2026-11-29'
intended_use: 解锁后观察国内商品期货整体/板块/单品种趋势，供工业需求、通胀传导与商品周期判断（与 in-0054 铜价、in-0022 金银比组合）。
limitations: |
  blocked_by_permission：缺的是 legulegu 站点会员/登录权限——2026-11-29 pass2 逐 key 精审，
  preview 探针对本族 56 key 返回 {"restrict":true}，匿名不可取；解锁条件=站点会员权限（开通后逐 key 复测为准）。
  **不得当成否定结论**：指标定义本身有效，只是本环境无数据；权限开通后即可经就绪管道加载，无需重新定义指标。
  窗口/频率/滞后未实测（vip key 无 window_facts 记录），registry frequency 多为 unknown，不得断言频率或历史深度。
  转引系列，原始来源南华期货（必须标注）；指数加权/展期规则站点未声明，跨源比较须核实。
  部分品种（胶合板 bb、纤维板 fb、强麦 ws、籼稻 er 等）流动性极低或已退市（通用知识推断），指数读数可能陈旧，解锁后须核实末端日期。
  markets 闭集内取 ashare（国内商品期货），asset_classes 标 commodity。
  站点免责声明：数据来自第三方自动采集，不保证准确。
created: '2026-11-29'
updated: '2026-11-29'
---

# 南华期货指数系列（datahub nh_qh_index 族 56 key，转引南华期货，会员权限受限）

## 口径说明

- 覆盖（机械匹配 registry key）：glob `nh_qh_index*.nh`，共 **56 key**（8 综合/板块 + 48 单品种），均 vip_blocked。全量 key 以 registry.json 为准（pass2 逐 key 精审，access_status 为最终事实）。
- 参数表摘要：8 综合/板块 + 48 单品种（name 原值含交易所前缀"沪/连/郑"），全量以 registry 为准。
- 与现有条目关系：in-0054 为 COMEX 铜银期货+EIA 库存+汇率（免费），本族为南华国内商品指数（会员受限），市场与口径不同，related 互链。
- ClickHouse 映射：`legulegu.series`，series_id=chartKey 原值（datahub 约定，与产品页 `<endpoint_slug>:<param>:<field>` 不同）；管道就绪，权限开通即可加载。

## 计算步骤

1. （权限开通后）按 ACCESS.md 配方取会话 cookie 与 _csrf（GET /stockdata/a-ttm-lyr 取 meta），token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)，并具备会员登录态；
2. POST preview，requestedDataKeys 按 ≤20 key/批 分批（本族 56 key 分 3 批），限速 ≤1 请求/3 秒；
3. 解析 xAxis/series，series 与 keys 顺序对齐；若仍 restrict=true 表示权限未开通或存在 key 级权限差异，逐 key 记录，不绕权限；
4. 按 key 落库，附 chartKey、窗口起点/末端与频率标签（开通后逐 key 实测为准）；
5. 综合/板块与单品种分别落库，附品种名（registry name 原值，如"南华沪螺钢指数"照抄）；
6. 与 in-0054 铜期货价格、in-0022 金银比交叉印证；输出附数据日期与原始来源（南华期货）说明。

## 解读注意

- 南华商品/工业品指数是国内通胀与工业需求的综合代理（通用解读）；板块指数分化（黑色 vs 能化 vs 农产品）提示结构性驱动。
- 单品种指数受展期规则影响，长期收益不等于现货涨幅（期货指数通用陷阱）。
- 本条目 blocked_by_permission：缺的是站点会员权限，不是指标无效；解锁前不得引用任何数值读数，解锁后先逐 key 实测窗口/频率再使用。
- 解锁后历史分位须注明实测窗口；preview 免费窗口（如有）不是全历史，长周期分析须另取全量并核实口径。
