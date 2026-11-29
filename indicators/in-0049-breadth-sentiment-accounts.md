---
id: in-0049
type: indicator
title: 市场宽度、涨跌停情绪与投资者数系列（datahub 技术指标统计/情绪/中国结算族，22 key）
status: candidate
markets: [ashare]
asset_classes: [equity]
horizon: 日频（宽度/情绪）+ 月频（投资者数，已停更）
related: [in-0003, in-0017, in-0070]
formula: |
  市场宽度（above-MA 占比，6 key）：ma20_all/ma60_all/ma20_hs300/ma60_gz2000/ma60_zz1000/ma_tech_weipan_5_20_60_60
  = 对应股票池（全部A股/沪深300/国证2000/中证1000/微盘股）中收盘价高于20日或60日均线的股票数量占比（0%~100%，剔除停牌股）。
  KDJ 均值：kdj_all_k = 全部A股 K 值均值，k = ∑k / 总成分股数（剔除停牌股）。
  KDJ 指数 K 值（b3 补录 2 key，窗口未实测）：kdj_hs300_k = 沪深300 KDJ-K 值；kdj_zz500_k = 中证500 KDJ-K 值（name 原值，KDJ 参数未声明）。
  涨跌停情绪（3 key）：high_limit=涨停板家数；low_limit=跌停板家数；high_limit_continue=涨停连板家数。
  中国结算投资者数（3 key）：new_investor_count=新增投资者数；investor_count=期末投资者数(万)；
  nnvestor_count_yoy=期末投资者数同比增长(%)（key 名拼写缺 i，以 name 为准）。
data_source: |
  legulegu data-hub 聚合探针端点 POST /api/get-aggregation-data/preview?token=<MD5(当天 YYYY-MM-DD)>，
  须带 X-CSRF-TOKEN 头（取法见 ACCESS.md），body {"requestedDataKeys":[...]}（每批 ≤20 key）；
  响应 xAxis/series/yAxisNames 与 keys 顺序对齐。本族 chartKey（=series_id 原值）共 22 key，
  glob 机械匹配（b3 按 pass2 终审 registry 核对计数）：ma20_*（5：ma20_all/hs300/gz2000/zz500/zz1000）、
  ma60_*（5：ma60_all/hs300/gz2000/zz500/zz1000）、ma_tech_*（3：微盘股 5/20/60 日线）、
  kdj_all_k、high_limit、low_limit、high_limit_continue、new_investor_count、nnvestor_count_yoy、investor_count（7 显式）；
  b3 补录显式 2 key（pass2 精审 free_json，窗口未实测，无 window_facts 记录）：kdj_hs300_k、kdj_zz500_k。
  b2 未显式列出的 glob 命中 key 窗口（window_facts.json 实测）：ma20_gz2000 3029 点 2014-04-01→2026-09-10、
  ma20_zz1000 2895 点 2014-10-20→2026-09-10、ma20_zz500 4779 点 2007-01-15→2026-09-10、
  ma60_hs300 5208 点 2005-04-08→2026-09-10、ma60_zz500 4779 点 2007-01-15→2026-09-10、
  ma_tech_weipan_5_20_60_5/ma_tech_weipan_5_20_60_20 各 3568 点 2012-01-04→2026-09-10（均日频尺度，末端滞后审计日约 2.5 个月）。
  频率与窗口以 2026-11-28 preview 审计实测（sheet/window_facts.json）为准，按 key 分组：
  - 技术指标统计 A（日频，243.0 点/年≈交易日尺度）：ma20_all、ma60_all 各 1642 点 2020-02-03→2026-11-06。
  - 技术指标统计 B（日频，243.1 点/年）：kdj_all_k、ma60_gz2000、ma60_zz1000、
    ma_tech_weipan_5_20_60_60、ma20_hs300 各 2354 点 2017-01-03→2026-09-10。
  - 情绪（日频，243.0 点/年）：high_limit、low_limit、high_limit_continue 各 1642 点 2020-02-03→2026-11-06。
  - 中国结算（月频，12.1 点/年≈12 月/年）：new_investor_count、nnvestor_count_yoy、investor_count
    各 112 点 2016-04-30→2025-07-31。**停更/滞后 2025-07**：末端 2025-07-31 落后审计日 2026-11-28 约 16 个月，
    ACCESS.md 记新增开户数中国结算停止披露；停更后不得外推。
  名称明示中国结算类统计（registry description：数据来自中国证券登记结算统计），站点转引路径未声明。
  ClickHouse 映射：legulegu.series，datahub 系列 series_id=chartKey 原值（如 high_limit、ma20_all），
  与产品页端点族的 <endpoint_slug>:<param>:<field> 约定不同（ch-legulegu-sync 管道建设中，仅引用约定）。
computation: |
  1. 按 ACCESS.md 配方取会话 cookie 与 _csrf（GET /stockdata/a-ttm-lyr 取 meta），token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)；
  2. POST preview，requestedDataKeys 按 ≤20 key/批 分批（本族 22 key 分 2 批），限速 ≤1 请求/3 秒；
  3. 解析 xAxis/series，series 与 keys 顺序对齐；restrict=true 表示无权限（本族已审计 free_json）；
  4. 宽度/KDJ/涨跌停（日频）与投资者数（月频）分别落库，附 chartKey、窗口起点/末端与频率标签；
  5. 投资者数组标记停更（last=2025-07-31），只做历史分析，不外推、不与最新月份拼接；
  6. 宽度/情绪如需自算复现，按 formula 定义（剔除停牌股）执行并注明股票池；输出附数据日期与末端滞后说明。
unit: above-MA 占比为 %（0%~100%）；kdj_all_k 为 K 值（无量纲，0~100 区间为 KDJ 惯例推断，站点未声明）；涨停/跌停/连板为家数；investor_count 为万人；nnvestor_count_yoy 为 %；new_investor_count 单位未声明（人或万人，待核）。
sources:
  - title: 乐咕乐股网：数据中心 data-hub（技术指标统计/情绪/中国结算族 22 key（b2 13 key + glob 计数核对 7 key + b3 pass2 新 kdj 2 key 窗口未实测））
    url: https://www.legulegu.com/stockdata/data-hub
    date: 2026-11-29
  - title: 中国结算（新增/期末投资者数原始来源；名称明示中国结算类统计，转引，站点未声明转引路径；ACCESS.md 记新增开户数中国结算停止披露）
    url: https://www.chinaclear.cn/
    date: 2026-11-29
intended_use: 市场宽度（above-MA 占比）与涨跌停情绪的日度温度计，供参与度、短线情绪过热/冰点判断；投资者数作历史增量资金观察（与 in-0017 赚钱效应、in-0003 拥挤度互补）。
limitations: |
  candidate 未验证。preview 窗口因 key 而异（1642/2354/112 点三组），不是全历史；
  末端滞后：宽度 A/情绪组 2026-11-06、宽度 B/KDJ 组 2026-09-10（均落后审计日 2026-11-28）。
  中国结算 3 key 停更/滞后 2025-07（last=2025-07-31，ACCESS.md 记新增开户数中国结算停止披露），停更后不得外推。
  ma_tech_weipan_5_20_60_60 key 名含 5_20_60 但 name 为"微盘股:60日线"（description 又写 20/60 均线），以 name 为准，口径待采样核实；
  nnvestor_count_yoy key 名拼写缺 i；微盘股池定义、KDJ 参数（周期/平滑）站点未声明。
  b3 补录（2026-11-29）：kdj_hs300_k/kdj_zz500_k 窗口未实测，KDJ 参数未声明；60/120 日新高新低 vip 族见 in-0070。
  站点免责声明：数据来自第三方自动采集，不保证准确。
created: 2026-11-29
updated: 2026-11-29
---

# 市场宽度、涨跌停情绪与投资者数系列（datahub 技术指标统计/情绪/中国结算族）

## 口径说明

- 覆盖（glob 机械匹配 registry free_json key，b3 按 pass2 终审 registry 核对计数）：`ma20_*`（5）+ `ma60_*`（5）+ `ma_tech_*`（3）+ `kdj_all_k`、`high_limit`、`low_limit`、`high_limit_continue`、`new_investor_count`、`nnvestor_count_yoy`、`investor_count`（7 显式）+ b3 补录 `kdj_hs300_k`、`kdj_zz500_k`（窗口未实测），共 **22 key**。
- 定义按 registry description 原值：above-MA 占比 = 收盘价高于 20/60 日均线的股票数量占比（0%~100%，剔除停牌股）；kdj_all_k = K 值均值（k=∑k/总成分股数，剔除停牌）；涨跌停/连板为家数；投资者数三 key 明示"数据来自中国证券登记结算统计"。
- 窗口分组（2026-11-28 preview 审计实测，频率按点数/年推断）：

| 窗口组 | key | points | first→last | 频率推断 |
| --- | --- | --- | --- | --- |
| 技术指标统计 A | ma20_all、ma60_all | 1642 | 2020-02-03→2026-11-06 | 243.0 点/年≈交易日尺度 → 日频 |
| 技术指标统计 B | kdj_all_k、ma60_gz2000、ma60_zz1000、ma_tech_weipan_5_20_60_60、ma20_hs300 | 2354 | 2017-01-03→2026-09-10 | 243.1 点/年 → 日频 |
| 情绪 | high_limit、low_limit、high_limit_continue | 1642 | 2020-02-03→2026-11-06 | 243.0 点/年 → 日频 |
| 中国结算（**停更**） | new_investor_count、nnvestor_count_yoy、investor_count | 112 | 2016-04-30→2025-07-31 | 12.1 点/年≈12 月/年 → 月频；**停更/滞后 2025-07** |

- 命名陷阱：`ma20_all` 等是 **above-MA 占比**（市场宽度），不是均线值本身；`ma_tech_weipan_5_20_60_60` key 名含 5_20_60 但 name 为"微盘股:60日线"，以 name 为准（description 写 20/60 均线，口径待核）；`nnvestor_count_yoy` key 名拼写缺 i，实为期末投资者数同比增长；`ma60_gz2000`=国证2000（非中证2000）。
- 中国结算组末端 2025-07-31 落后审计日约 16 个月，ACCESS.md 记新增开户数中国结算停止披露——停更事实，不是普通滞后。
- ClickHouse 映射：`legulegu.series`，series_id=chartKey 原值（`high_limit`、`ma20_all`…；datahub 约定，与产品页 `<endpoint_slug>:<param>:<field>` 不同，管道建设中仅引用约定）。

## 计算步骤

1. 按 ACCESS.md 配方建立会话（浏览器 UA GET 页面取 cookie，GET /stockdata/a-ttm-lyr 取 _csrf meta），token=MD5(当天日期)。
2. POST `/api/get-aggregation-data/preview`，带 X-CSRF-TOKEN 头，13 key 一批（≤20/批），限速 ≤1 请求/3 秒。
3. 按 keys 顺序对齐 series 与 xAxis；restrict=true 即无权限（本族已审计 free_json）；检查末端日期（宽度 B/KDJ 组滞后审计日约 2.5 个月）。
4. 日频宽度/KDJ/涨跌停与月频投资者数分别存储，频率标签随 key 落库。
5. 投资者数组打停更标记（last=2025-07-31），仅用于历史分析；不得外推或伪造最新月份。
6. 宽度/情绪自算复现时按 registry 定义剔除停牌股并注明股票池；输出附 chartKey、区间与数据日期。

## 解读注意

- 市场宽度（above-MA 占比）是情绪/参与度指标：占比极高=普涨过热，极低=冰点；与指数点位背离（指数新高而宽度回落）是抱团/宽度恶化线索（与 in-0003 逻辑互补）。
- 涨停家数与连板高度是短线情绪温度：连板家数抬升=投机情绪升温；跌停家数激增=恐慌；绝对家数受上市股票总数变化影响，跨年代比较须注意池扩张（解读，推断）。
- 不同股票池（全部A股/沪深300/国证2000/中证1000/微盘股）宽度不可直接互比；微盘股宽度对流动性危机更敏感（解读，推断）。
- 投资者数为月频且已停更（2025-07），只能作历史增量资金观察，不得外推；新增投资者数单位未声明，换算前先采样核实。
- 本条目 candidate，引用须标注未验证；preview 窗口不是全历史，长周期分位须另取全量数据。
