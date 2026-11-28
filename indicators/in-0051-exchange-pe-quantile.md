---
id: in-0051
type: indicator
title: 交易所平均市盈率历史百分位系列（datahub market_daily_info_pe_quantile_* 族，6 key）
status: candidate
markets: [ashare]
asset_classes: [equity]
horizon: 日频估值分位观察
related: [in-0050, kn-0003]
formula: |
  market_daily_info_pe_quantile_<board> = 对应板块平均市盈率(日线)的历史百分位（站点计算）。
  board ∈ {sh_market 上海市场, sh_a 沪A, sh_star 科创板, sz_main 深圳主板, sz_market 深圳市场, sz_gem 创业板}。
  分位窗口（滚动长度/是否全历史/最小样本数）站点未声明（黑盒）；
  语义为 in-0050 对应 PE 序列（market_daily_info_pe_<board>）的站点历史分位（对应关系按 name 推断）。
data_source: |
  legulegu data-hub 聚合探针端点 POST /api/get-aggregation-data/preview?token=<MD5(当天 YYYY-MM-DD)>，
  须带 X-CSRF-TOKEN 头（取法见 ACCESS.md），body {"requestedDataKeys":[...]}（每批 ≤20 key）；
  响应 xAxis/series/yAxisNames 与 keys 顺序对齐。本族 chartKey（=series_id 原值）共 6 key，
  glob 机械匹配：market_daily_info_pe_quantile_*（展开即 sh_a/sh_market/sh_star/sz_gem/sz_main/sz_market 6 key）。
  频率与窗口以 2026-11-28 preview 审计实测（sheet/window_facts.json）为准：
  - 全部 6 key 同组（日频，237.6 点/年≈交易日尺度）：market_daily_info_pe_quantile_sh_a、
    market_daily_info_pe_quantile_sh_market、market_daily_info_pe_quantile_sh_star、
    market_daily_info_pe_quantile_sz_gem、market_daily_info_pe_quantile_sz_main、
    market_daily_info_pe_quantile_sz_market 各 7209 点 1996-07-24→2026-11-27。
  本族无停更 key，末端 2026-11-27 接近审计日 2026-11-28。
  **分位窗口站点未声明（黑盒）**：滚动窗口长度、是否全历史、最小样本数、对应 PE 序列的取数口径均未随接口声明，
  与自算分位不可混用。站点计算口径未声明。
  ClickHouse 映射：legulegu.series，datahub 系列 series_id=chartKey 原值（如 market_daily_info_pe_quantile_sh_market），
  与产品页端点族的 <endpoint_slug>:<param>:<field> 约定不同（ch-legulegu-sync 管道建设中，仅引用约定）。
computation: |
  1. 按 ACCESS.md 配方取会话 cookie 与 _csrf（GET /stockdata/a-ttm-lyr 取 meta），token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)；
  2. POST preview，requestedDataKeys 按 ≤20 key/批 分批（本族 6 key 一批即可），限速 ≤1 请求/3 秒；
  3. 解析 xAxis/series，series 与 keys 顺序对齐；restrict=true 表示无权限（本族已审计 free_json）；
  4. 6 板块分位落库，附 chartKey、窗口起点/末端与频率标签，并标注"站点分位，窗口未声明"；
  5. 如需与自算分位对照，另取 in-0050 对应 PE 序列自算（窗口注明），两者并列呈现，不得互相替代或拼接；
  6. 输出附数据日期与黑盒口径说明。
unit: "%（历史百分位，0~100，推断；站点未声明返回形式）"
sources:
  - title: 乐咕乐股网：数据中心 data-hub（平均PE历史百分位族 6 key，2026-11-28 逐 key preview 权限审计 free_json）
    url: https://www.legulegu.com/stockdata/data-hub
    date: 2026-11-29
intended_use: 交易所/市场板块平均PE的站点历史分位读数，供估值贵贱的相对位置判断（kn-0003 均值回归逻辑的输入线索，candidate）。
limitations: |
  candidate 未验证。preview 窗口 7209 点（1996-07-24→2026-11-27），不是全历史；末端 2026-11-27。
  分位窗口站点未声明（黑盒）：滚动长度/全历史与否/最小样本数未知，与自算分位不可混用；
  分位序列 1996 起点早于部分板块开设年代（科创板 2019 年、创业板 2009 年，通用知识标注推断），
  早期段推断为回填/占位，须采样核实。对应 PE 序列（in-0050）平均口径本身未声明，分位继承该不确定性。
  站点免责声明：数据来自第三方自动采集，不保证准确。
created: 2026-11-29
updated: 2026-11-29
---

# 交易所平均市盈率历史百分位系列（datahub market_daily_info_pe_quantile_* 族）

## 口径说明

- 覆盖（glob 机械匹配 registry free_json key）：`market_daily_info_pe_quantile_*`，共 **6 key**：`market_daily_info_pe_quantile_sh_a`（沪a）、`market_daily_info_pe_quantile_sh_market`（上海市场）、`market_daily_info_pe_quantile_sh_star`（科创板）、`market_daily_info_pe_quantile_sz_gem`（创业板）、`market_daily_info_pe_quantile_sz_main`（深圳主板）、`market_daily_info_pe_quantile_sz_market`（深圳市场）。
- 定义按 registry name/description 原值：各板块"平均市盈率(日线)历史百分位"。是 in-0050 对应 PE 序列（`market_daily_info_pe_<board>`）的站点分位（对应关系按 name 推断）。
- 窗口分组（2026-11-28 preview 审计实测，频率按点数/年推断）：

| 窗口组 | key | points | first→last | 频率推断 |
| --- | --- | --- | --- | --- |
| 全族同组 | market_daily_info_pe_quantile_sh_a、market_daily_info_pe_quantile_sh_market、market_daily_info_pe_quantile_sh_star、market_daily_info_pe_quantile_sz_gem、market_daily_info_pe_quantile_sz_main、market_daily_info_pe_quantile_sz_market | 7209 | 1996-07-24→2026-11-27 | 237.6 点/年≈交易日尺度 → 日频 |

- **黑盒口径（必须写明）**：分位窗口站点未声明——滚动窗口长度、是否全历史、最小样本数、对应 PE 取数口径均未知；站点分位与自算分位不可混用、不可拼接。
- 异常起点（推断）：1996 起点早于科创板（2019 年）/创业板（2009 年）开设年代（通用知识标注推断），早期段推断为回填/占位，须采样核实。
- 命名陷阱：`sh_a`（沪A）与 `sh_market`（上海市场）池范围差异未声明（继承 in-0050）；glob `market_daily_info_pe_*` 会同时命中 in-0050 的 PE 原值 6 key，本族必须用 `market_daily_info_pe_quantile_*` 精确匹配。
- ClickHouse 映射：`legulegu.series`，series_id=chartKey 原值（`market_daily_info_pe_quantile_sh_market`…；datahub 约定，与产品页 `<endpoint_slug>:<param>:<field>` 不同，管道建设中仅引用约定）。

## 计算步骤

1. 按 ACCESS.md 配方建立会话（浏览器 UA GET 页面取 cookie，GET /stockdata/a-ttm-lyr 取 _csrf meta），token=MD5(当天日期)。
2. POST `/api/get-aggregation-data/preview`，带 X-CSRF-TOKEN 头，6 key 一批（≤20/批），限速 ≤1 请求/3 秒。
3. 按 keys 顺序对齐 series 与 xAxis；restrict=true 即无权限（本族已审计 free_json）；检查末端日期（2026-11-27）。
4. 6 板块分位落库，附 chartKey、区间与"站点分位，窗口未声明"标签。
5. 需要自算分位对照时，另取 in-0050 对应 PE 序列按注明窗口自算，与站点分位并列呈现，不得互相替代。
6. 输出附数据日期与黑盒口径说明。

## 解读注意

- 分位高=估值贵（相对自身历史），kn-0003 均值回归逻辑的输入线索；该逻辑本身为 candidate，高分位不构成即时卖出依据，低分位也不保证反弹。
- 黑盒窗口意味着分位读数的"历史"范围未知：同一 PE 在不同窗口下分位可差异巨大，跨源分位比较前必须先核实窗口。
- 早期回填段（1996 起点，板块开设前）的分位值无真实样本支撑，不得用于长周期研究。
- 与 in-0050 PE 原值组合使用：原值看绝对水平，分位看相对位置；两者口径不确定性叠加，引用时一并标注。
- 本条目 candidate，引用须标注未验证；preview 窗口不是全历史。
