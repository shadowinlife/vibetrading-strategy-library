---
id: in-0044
type: indicator
title: 国际金银价格水平与本地溢价系列（datahub xau/xag/LBMA/本地溢价族，6 key，日频尺度）
status: candidate
markets: [us]
asset_classes: [commodity]
horizon: 日频尺度，长期宏观与区域实物需求观察
related: [in-0022]
formula: |
  xau_usd = 现货黄金 XAUUSD 报价（name 原值"现货黄金(xauusd)"）；xag_usd = 现货白银 XAGUSD 报价（name 原值"现货白银(xagusd)"）。
  gold_lbma_price = 伦敦金现（description：美元/盎司日 k 收盘价；2026-09-22 之前为 LBMA 黄金下午定盘价 gold pm fix）；
  silver_lbma_price = 伦敦银现（description：美元/盎司日 k 收盘价；2026-09-22 之前为 LBMA 白银定盘价 silver price）。
  china_gold_local_price_premium / india_gold_local_price_premium = 中国/印度本地黄金价格溢价/折价，
  站点计算序列（本地价−国际价，推断；单位与计算方式站点未声明）。
  本条目只提供价格水平与本地溢价，不编制金银比（gold/silver 比值属 b1 in-0022，互补不重复）。
data_source: |
  legulegu data-hub 聚合探针端点 POST /api/get-aggregation-data/preview?token=<MD5(当天 YYYY-MM-DD)>，
  须带 X-CSRF-TOKEN 头（取法见 ACCESS.md），body {"requestedDataKeys":[...]}（每批 ≤20 key）；
  响应 xAxis/series/yAxisNames 与 keys 顺序对齐。本族 chartKey（=series_id 原值）共 6 key：
  xau_usd、xag_usd、gold_lbma_price、silver_lbma_price、china_gold_local_price_premium、india_gold_local_price_premium。
  频率与窗口以 window_facts.json（2026-11-28 preview 审计实测）为准，按 key 分组：
  - 日频尺度（260.7 点/年≈交易日）：xau_usd 1925 点 2019-04-30→2026-09-17。
  - 日频尺度（261.2 点/年）：xag_usd、gold_lbma_price、silver_lbma_price、india_gold_local_price_premium
    各 3616 点 2012-12-04→2026-10-09。
  - 日频尺度（255.0 点/年）：china_gold_local_price_premium 14925 点 1968-04-01→2026-10-14。
    1968 起点与 b1 in-0022 金银比 1968 起点同源异常，早期段为回填/占位推断，引用须核实。
  末端均滞后审计日 2026-11-28（2026-09-17 / 2026-10-09 / 2026-10-14 三组）。
  description 口径事实：LBMA 两 key 描述称"历史可回溯至 1968 年"，但 preview 实测起点 2012-12-04（窗口非全历史）；
  2026-09-22 为 LBMA 定盘价→日 k 收盘价的口径切换点（description 原值）；LBMA 价与站内现货 xauusd/xagusd
  盘中连续报价口径不同，数值不宜相互验证（description 原值）。本地溢价折价的单位/计算方式未声明。
  markets 标签说明：指标本体为国际贵金属（美元计价），schema 闭集内取 us 标签（沿 b1 in-0022 约定），非美股专属指标。
  ClickHouse 映射：legulegu.series，datahub 系列 series_id=chartKey 原值（如 xau_usd、gold_lbma_price），
  与产品页端点族的 <endpoint_slug>:<param>:<field> 约定不同（ch-legulegu-sync 管道并行建设中，仅引用约定）。
computation: |
  1. 按 ACCESS.md 配方取会话 cookie 与 _csrf（GET /stockdata/a-ttm-lyr 取 meta），token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)；
  2. POST preview，requestedDataKeys 按 ≤20 key/批 分批（本族 6 key 一批即可），限速 ≤1 请求/3 秒；
  3. 解析 xAxis/series，series 与 keys 顺序对齐；restrict=true 表示无权限（本族 6 key 已审计 free_json）；
  4. 按 key 落库，附 chartKey、窗口起点/末端与频率标签（日频尺度）；LBMA 两 key 标注 2026-09-22 口径切换点，切换前后分段使用；
  5. 本地溢价序列先采样核实单位与计算口径（本地价−国际价为推断）再用于分析；1968 起点的 china 溢价早期段核实前不引用；
  6. 与 in-0022 金银比对照时只做水平 vs 比值互补，不在本条目重算金银比；输出附数据日期与末端滞后说明。
unit: "xau_usd/xag_usd 推断为美元/盎司（国际现货报价惯例）；gold_lbma_price/silver_lbma_price 美元/盎司（description 明示）；本地溢价折价单位未声明（站点未声明口径）"
sources:
  - title: 乐咕乐股网：数据中心 data-hub（xau/xag/LBMA/本地溢价族 6 key，2026-11-28 逐 key preview 权限审计 free_json）
    url: https://www.legulegu.com/stockdata/data-hub
    date: 2026-11-29
  - title: LBMA 伦敦金银市场协会（伦敦金现/伦敦银现，名称明示 lbma；2026-09-22 前为黄金下午定盘价/白银定盘价，description 原值；转引，站点未声明转引路径）
    url: https://www.lbma.org.uk/
    date: 2026-11-29
  - title: 乐咕乐股网：data-hub（现货 XAUUSD/XAGUSD 为国际现货报价，具体报价源未声明；中国/印度本地黄金溢价折价为站点计算序列，本地价−国际价口径未声明，无单一原始机构）
    url: https://www.legulegu.com/stockdata/data-hub
    date: 2026-11-29
intended_use: 国际金银价格水平与中印本地黄金溢价/折价的观察，供贵金属宏观定价与区域实物需求强弱判断；与 in-0022 金银比互补（价格水平 vs 比值），不重复编制金银比。
limitations: |
  candidate 未验证。preview 窗口因 key 而异（1925/3616/14925 点三组），不是全历史；
  末端滞后审计日 2026-11-28（xau_usd 至 2026-09-17，LBMA/印度溢价至 2026-10-09，中国溢价至 2026-10-14）。
  china_gold_local_price_premium 1968 起点与 in-0022 金银比同源异常，早期段为回填/占位推断，引用须核实；
  LBMA 两 key 2026-09-22 口径切换（定盘价→日 k 收盘价），前后不可直接拼接，且与现货盘中报价不宜相互验证；
  本地溢价折价的单位与计算方式未声明，绝对读数不可跨源比较。
  markets 闭集限制下取 us 标签，实际为全球宏观指标。站点免责声明：数据来自第三方自动采集，不保证准确。
created: 2026-11-29
updated: 2026-11-29
---

# 国际金银价格水平与本地溢价系列（datahub xau/xag/LBMA/本地溢价族）

## 口径说明

- 显式 key 清单（机械匹配 registry free_json，共 **6 key**）：`xau_usd`、`xag_usd`、`gold_lbma_price`、`silver_lbma_price`、`china_gold_local_price_premium`、`india_gold_local_price_premium`。
- name 对照（registry 原值）：xau_usd=现货黄金(xauusd)、xag_usd=现货白银(xagusd)、gold_lbma_price=伦敦金现、silver_lbma_price=伦敦银现、china_gold_local_price_premium=中国本地黄金价格溢价/折价、india_gold_local_price_premium=印度本地黄金价格溢价/折价。
- 窗口分组（window_facts.json 实测，频率按点数/年推断）：

| 窗口组 | key | points | first→last | 点/年 | 频率推断 |
| --- | --- | --- | --- | --- | --- |
| 日频尺度 A | xau_usd | 1925 | 2019-04-30→2026-09-17 | 260.7 | ≈交易日尺度 → 日频 |
| 日频尺度 B | xag_usd、gold_lbma_price、silver_lbma_price、india_gold_local_price_premium | 3616 | 2012-12-04→2026-10-09 | 261.2 | ≈交易日尺度 → 日频 |
| 日频尺度 C | china_gold_local_price_premium | 14925 | 1968-04-01→2026-10-14 | 255.0 | 日频尺度；1968 起点异常，见下 |

- 命名与口径陷阱：
  - name 原值 xauusd/xagusd 为小写连写，chartKey 为 xau_usd/xag_usd，落库以 chartKey 原值为准。
  - LBMA 两 key description 称"历史可回溯至 1968 年"，但 preview 实测起点 2012-12-04——描述宣称的历史与可取窗口不一致，长周期研究须另取全量。
  - **2026-09-22 口径切换**：此前为 LBMA 黄金下午定盘价（gold pm fix）/白银定盘价（silver price），此后为日 k 收盘价（description 原值）；切换前后价格形成机制不同，不可直接拼接。
  - LBMA 价与站内现货 xauusd/xagusd 盘中连续报价口径不同，数值不宜相互验证（description 原值）；伦敦银现与 comex 白银期货口径亦不同。
  - 本地溢价折价为站点计算序列（本地价−国际价，推断），单位/计算方式未声明，无单一原始机构。
  - china_gold_local_price_premium 的 1968-04-01 起点与 b1 in-0022 金银比 1968 起点同源异常，早期段为回填/占位推断，引用须核实。
- 与 in-0022 的关系：in-0022 提供 gold/silver 比值（金银比），本条目提供价格水平与区域溢价，互补不重复；不在本条目重算或落库金银比序列。
- ClickHouse 映射：`legulegu.series`，series_id=chartKey 原值（`xau_usd`、`gold_lbma_price`…；datahub 约定，与产品页 `<endpoint_slug>:<param>:<field>` 约定不同，管道建设中仅引用约定）。

## 计算步骤

1. 按 ACCESS.md 配方建立会话（浏览器 UA GET 页面取 cookie，GET /stockdata/a-ttm-lyr 取 _csrf meta），token=MD5(当天日期，Asia/Shanghai)。
2. POST `/api/get-aggregation-data/preview`，带 X-CSRF-TOKEN 头，6 key 一批（≤20/批），限速 ≤1 请求/3 秒。
3. 按 keys 顺序对齐 series 与 xAxis；restrict=true 即无权限（本族已审计 free_json）；检查末端日期（三组均滞后审计日 2026-11-28）。
4. 按 key 落库并附窗口/频率标签；LBMA 两 key 以 2026-09-22 为界分段标注口径。
5. 本地溢价先采样核实单位与计算口径；china 溢价 1968 早期段核实前不引用；长周期分位注明窗口非全历史。
6. 输出附 chartKey、区间、数据日期与末端滞后说明；与 in-0022 对照时标注各自口径。

## 解读注意

- 本地溢价/折价反映区域实物需求相对国际价的强弱（溢价为正推断本地需求偏紧，通用解读标注）；口径未声明前只做方向性参考，不做绝对水平比较。
- LBMA 定盘价是日度基准价，适合长周期与周期位置研究，不适合日内或短线波动（description 原值）；2026-09-22 切换后的日 k 收盘价与前期定盘价机制不同，跨切换点分位须分段。
- 现货（xauusd/xagusd）与 LBMA 价口径不同，相互"验证"数值一致与否没有意义（description 明示不宜相互验证）。
- 1968 起点的中国溢价早期段与 in-0022 同源异常，未核实前不得进入长历史统计；1968–1971 官方价时期与浮动时期机制不同（沿 in-0022 分段纪律）。
- 三组窗口起点不同（2019/2012/1968），跨 key 比较须先对齐区间；末端滞后约 1.5–2.5 个月，不得当作最新行情。
- 本条目 candidate，引用须标注未验证；preview 窗口不是全历史，长周期分位须另取全量数据。
