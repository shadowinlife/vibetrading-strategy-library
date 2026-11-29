---
id: in-0048
type: indicator
title: 指数成交额占比拥挤度与大小盘风格系列（datahub 拥挤度/市场风格/风格轮动族，20 key）
status: candidate
markets: [ashare]
asset_classes: [equity, index]
horizon: 日频，风格轮动与抱团拥挤观察
related: [in-0003, in-0073]
formula: |
  指数成交额占比拥挤度（5 key）：hs300/sz50/zz500/zz1000/zzhl_amount_congestion = 对应指数成交额 / 全A成交额
  （registry description 原值；返回百分比还是小数未声明，推断为占比）。
  小市值因子估值：low_market_cap_pb = 沪深A股按市值从小到大分30组，最小组平均市净率 / 最大组平均市净率（倍）。
  小市值因子拥挤度：low_market_cap_turnover = 同30分组中最小组平均换手率。
  大小盘风格（沪深300−中证2000，7 key）：相对收益率 = 沪深300日收益率 − 中证2000日收益率；
  relative_return_momentum_20d/60d = 过去20/60日相对收益率累加；
  relative_return_ma_5d/20d = 相对收益率的5/20日移动平均；
  relative_return_ma_diff_5d_20d = ma5 − ma20；
  cumulative_return_diff_20d = 沪深300过去20日累计收益率 − 中证2000过去20日累计收益率；
  standardized_momentum_hs300_zz2000 = (20日相对收益率累加 − 过去250日滚动均值μ) / 过去250日滚动标准差σ（z-score）。
  风格轮动因子（b3 补录 6 key，窗口未实测）：gz2000_divide_hs300=国证2000/沪深300；gzcz_divide_hs300=国证成长/沪深300；
  hs300_ma20_gz2000_ma20=沪深300(20日线)−国证2000(20日线)；hs300_ma20_minus_zz1000_ma20=沪深300(20日线)−中证1000(20日线)；
  hs300_ma20_minus_weipan_ma20=沪深300(20日线)−微盘股(20日线)；hs300_k_minus_zz500_k=沪深300(kdj-k值)−中证500(kdj-k值)
  （name 原值；"20日线"语义参照 in-0049 above-MA 占比推断，待核）。
data_source: |
  legulegu data-hub 聚合探针端点 POST /api/get-aggregation-data/preview?token=<MD5(当天 YYYY-MM-DD)>，
  须带 X-CSRF-TOKEN 头（取法见 ACCESS.md），body {"requestedDataKeys":[...]}（每批 ≤20 key）；
  响应 xAxis/series/yAxisNames 与 keys 顺序对齐。本族 chartKey（=series_id 原值）共 20 key，
  glob 机械匹配：*_amount_congestion（5）、low_market_cap_*（2）、relative_return_*（5）、
  cumulative_return_diff_20d、standardized_momentum_hs300_zz2000（2 显式）；
  b3 补录显式 6 key（pass2 精审 free_json，窗口未实测，无 window_facts 记录）：gz2000_divide_hs300、gzcz_divide_hs300、
  hs300_ma20_gz2000_ma20、hs300_ma20_minus_zz1000_ma20、hs300_ma20_minus_weipan_ma20、hs300_k_minus_zz500_k。
  频率与窗口以 2026-11-28 preview 审计实测（sheet/window_facts.json）为准，按 key 分组：
  - 拥挤度 A（日频，245.7 点/年≈交易日尺度）：sz50_amount_congestion、zzhl_amount_congestion、
    zz1000_amount_congestion、low_market_cap_pb 各 2120 点 2018-02-28→2026-10-16。
  - 拥挤度 B（日频，241.9 点/年）：hs300_amount_congestion、zz500_amount_congestion、
    low_market_cap_turnover 各 6200 点 2001-02-28→2026-10-16。
  - 市场风格（日频，237.6 点/年）：relative_return_momentum_20d、standardized_momentum_hs300_zz2000、
    relative_return_momentum_60d、relative_return_ma_5d、relative_return_ma_20d、
    cumulative_return_diff_20d、relative_return_ma_diff_5d_20d 各 7209 点 1996-07-24→2026-11-27。
  本族无停更 key；拥挤度两组末端 2026-10-16 滞后审计日 2026-11-28 约 6 周，风格组末端 2026-11-27 接近审计日。
  与 b1 in-0003 的大盘拥挤度（a_shares_congestion，成交额前5%个股占比）口径不同：本族是指数成交占比与大小盘风格，
  不重复编制 a_shares_congestion。指数成交额占比的"全A"池范围与风格系列的指数收盘价复权方式站点未声明。
  ClickHouse 映射：legulegu.series，datahub 系列 series_id=chartKey 原值（如 hs300_amount_congestion），
  与产品页端点族的 <endpoint_slug>:<param>:<field> 约定不同（ch-legulegu-sync 管道建设中，仅引用约定）。
computation: |
  1. 按 ACCESS.md 配方取会话 cookie 与 _csrf（GET /stockdata/a-ttm-lyr 取 meta），token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)；
  2. POST preview，requestedDataKeys 按 ≤20 key/批 分批（本族 20 key 一批即可），限速 ≤1 请求/3 秒；
  3. 解析 xAxis/series，series 与 keys 顺序对齐；restrict=true 表示无权限（本族已审计 free_json）；
  4. 拥挤度（指数成交占比/小市值因子）与风格（沪深300−中证2000）分别落库，附 chartKey、窗口起点/末端与频率标签；
  5. 占比序列先采样核实返回的是百分比还是小数再换算；风格动量/均线差如需自算复现，按 formula 的 registry 定义执行并注明窗口；
  6. 输出附数据日期与末端滞后说明（拥挤度组滞后约 6 周）。
unit: 成交额占比为占比（%，百分比还是小数返回未声明，推断）；low_market_cap_pb 为倍；low_market_cap_turnover 为换手率（%，推断）；风格动量/均线/收益差为收益率差（百分点，推断）；标准化动量为无量纲 z-score。
sources:
  - title: 乐咕乐股网：数据中心 data-hub（拥挤度/市场风格/风格轮动族 20 key（b2 14 key 实测窗口 + b3 pass2 新 6 key 窗口未实测））
    url: https://www.legulegu.com/stockdata/data-hub
    date: 2026-11-29
intended_use: 指数层面资金抱团（成交额占比）与大小盘风格相对强弱的日度观察，供风格轮动、小市值拥挤与抱团风险判断（与 in-0003 个股成交集中度互补）。
limitations: |
  candidate 未验证。preview 窗口因 key 而异（2120/6200/7209 点三组），不是全历史；
  拥挤度两组末端 2026-10-16 滞后审计日 2026-11-28 约 6 周，风格组末端 2026-11-27。
  部分序列起点早于对应指数发布年代（风格组 1996 起点、hs300/zz500 成交占比 2001 起点；沪深300 发布于 2005 年、
  中证2000 发布于 2023 年，通用知识标注推断），早期段推断为回填，须采样核实。
  占比返回形式（%/小数）、"全A"池范围、30分组的具体边界与复权方式站点未声明；
  小市值因子估值高=小票相对贵，是相对估值不是绝对估值。
  b3 补录（2026-11-29）：6 风格轮动 key 窗口未实测，停更/滞后以实测为准；"20日线"差值语义（above-MA 占比差 vs 均线值差）待核；
  上证50/红利低波/美股维度风格轮动 vip 子集见 in-0073。
  站点免责声明：数据来自第三方自动采集，不保证准确。
created: 2026-11-29
updated: 2026-11-29
---

# 指数成交额占比拥挤度与大小盘风格系列（datahub 拥挤度/市场风格族）

## 口径说明

- 覆盖（glob 机械匹配 registry free_json key）：`*_amount_congestion`（5）+ `low_market_cap_*`（2）+ `relative_return_*`（5）+ `cumulative_return_diff_20d` + `standardized_momentum_hs300_zz2000` + b3 补录 6 key（`gz2000_divide_hs300`、`gzcz_divide_hs300`、`hs300_ma20_gz2000_ma20`、`hs300_ma20_minus_zz1000_ma20`、`hs300_ma20_minus_weipan_ma20`、`hs300_k_minus_zz500_k`，窗口未实测），共 **20 key**。
- 定义按 registry description 原值：指数成交额占比 = 指数成交额/全A成交额；小市值因子估值 = 市值最小30分组平均PB/最大组平均PB；小市值因子拥挤度 = 最小组平均换手率；风格系列 = 沪深300−中证2000 相对收益率的 20/60 日动量、5/20 日均线、均线差、20 日累计收益差与 250 日滚动标准化动量。
- 窗口分组（2026-11-28 preview 审计实测，频率按点数/年推断）：

| 窗口组 | key | points | first→last | 频率推断 |
| --- | --- | --- | --- | --- |
| 拥挤度 A | sz50_amount_congestion、zzhl_amount_congestion、zz1000_amount_congestion、low_market_cap_pb | 2120 | 2018-02-28→2026-10-16 | 245.7 点/年≈交易日尺度 → 日频 |
| 拥挤度 B | hs300_amount_congestion、zz500_amount_congestion、low_market_cap_turnover | 6200 | 2001-02-28→2026-10-16 | 241.9 点/年 → 日频 |
| 市场风格 | relative_return_momentum_20d、relative_return_momentum_60d、relative_return_ma_5d、relative_return_ma_20d、relative_return_ma_diff_5d_20d、cumulative_return_diff_20d、standardized_momentum_hs300_zz2000 | 7209 | 1996-07-24→2026-11-27 | 237.6 点/年 → 日频 |

- b3 补录 6 key 窗口未实测（无 window_facts 记录），不得类比上表三组窗口；比值（divide）为相对强弱，均线差/KDJ差语义待核。
- 命名陷阱：本族 `*_amount_congestion` 是**指数成交额占比**，与 b1 in-0003 的 `a_shares_congestion`（成交额前5%个股占比）口径不同，不重复编制；`zzhl`=中证红利；`low_market_cap_pb` 名为"估值"实为小/大组 PB 比值（相对估值）；风格系列正值=大盘强于中小盘。
- 异常起点（推断）：风格组 1996 起点、hs300/zz500 占比 2001 起点早于对应指数发布年代（沪深300 2005 年、中证2000 2023 年发布，通用知识标注推断），早期段推断为回填，须采样核实。
- ClickHouse 映射：`legulegu.series`，series_id=chartKey 原值（`hs300_amount_congestion`、`low_market_cap_pb`…；datahub 约定，与产品页 `<endpoint_slug>:<param>:<field>` 不同，管道建设中仅引用约定）。

## 计算步骤

1. 按 ACCESS.md 配方建立会话（浏览器 UA GET 页面取 cookie，GET /stockdata/a-ttm-lyr 取 _csrf meta），token=MD5(当天日期)。
2. POST `/api/get-aggregation-data/preview`，带 X-CSRF-TOKEN 头，14 key 一批（≤20/批），限速 ≤1 请求/3 秒。
3. 按 keys 顺序对齐 series 与 xAxis；restrict=true 即无权限（本族已审计 free_json）；检查末端日期（拥挤度组滞后审计日约 6 周）。
4. 拥挤度与风格分别存储，频率标签随 key 落库；占比序列先采样核实 %/小数形式。
5. 如需自算风格信号复现站点值，按 registry 定义（20/60 日累加、5/20 日均线、250 日滚动 z-score）执行并注明窗口与复权假设。
6. 输出附 chartKey、区间与数据日期；跨组比较先对齐区间（2018/2001/1996 三种起点）。

## 解读注意

- 指数成交占比抬升=资金向该指数成分抱团；与 in-0003 个股成交集中度同向时拥挤风险叠加，但两者池与口径不同，数值不可直接比较。
- 小市值因子估值（low_market_cap_pb）高=小票相对大票贵（相对估值），不是绝对估值高低；与小市值因子拥挤度（换手率）同高时小票风格过热风险叠加（解读，推断）。
- 风格动量为正=大盘强于中小盘；ma5−ma20 差值拐头可作风格转折线索，但均线类信号滞后，标准化动量受 250 日滚动窗口影响，窗口内 regime 变化会钝化读数。
- 早期回填段（1996/2001 起点）不可用于长周期分位；preview 窗口不是全历史，长周期分位须另取全量数据。
- 本条目 candidate，引用须标注未验证。
