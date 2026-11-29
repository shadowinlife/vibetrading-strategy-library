---
id: in-0050
type: indicator
title: 交易所/市场板块平均估值系列（datahub 平均PE/PB/股息率族，17 key）
status: candidate
markets: [ashare]
asset_classes: [equity]
horizon: 日频估值观察（PE 8199 点组为混合密度，频率待核）
related: [in-0005, in-0007, in-0008, in-0076]
formula: |
  平均市盈率（10 key）：shangzheng_pe/shenzhen_pe/cyb_pe/kcb_pe 与
  market_daily_info_pe_sh_market/sz_market/sz_gem/sh_star/sz_main/sh_a
  = 对应交易所/市场板块（上证/深证/创业板/科创板/上海市场/深圳市场/深圳主板/沪A）平均市盈率（日线）。
  平均市净率（3 key）：shangzheng_pb/shenzhen_pb/cyb_pb = 上证/深证/创业板平均市净率。
  股息率（4 key）：shanghaia_guxilv=上证a股股息率；shenzhen_guxilv=深证a股股息率；chuangyeban_guxilv=创业板股息率；
  kechuangban_guxilv=科创板股息率（b3 pass2 精审 free_json，窗口未实测）。
  平均PE口径（整体法/算术平均/亏损股剔除规则）与股息率口径（TTM/静态、整体法/算术平均）站点未声明（推断为交易所口径平均值）。
data_source: |
  legulegu data-hub 聚合探针端点 POST /api/get-aggregation-data/preview?token=<MD5(当天 YYYY-MM-DD)>，
  须带 X-CSRF-TOKEN 头（取法见 ACCESS.md），body {"requestedDataKeys":[...]}（每批 ≤20 key）；
  响应 xAxis/series/yAxisNames 与 keys 顺序对齐。本族 chartKey（=series_id 原值）共 17 key，显式列表：
  shangzheng_pe、shenzhen_pe、cyb_pe、kcb_pe、market_daily_info_pe_sh_market、market_daily_info_pe_sz_market、
  market_daily_info_pe_sz_main、market_daily_info_pe_sz_gem、market_daily_info_pe_sh_star、market_daily_info_pe_sh_a、
  shangzheng_pb、shenzhen_pb、cyb_pb、shanghaia_guxilv、shenzhen_guxilv、chuangyeban_guxilv；
  b3 补录 kechuangban_guxilv（科创板股息率，pass2 精审 free_json，窗口未实测，无 window_facts 记录）。
  科创板平均 PB（kcb_pb）为 vip_blocked，见 in-0076。
  频率与窗口以 2026-11-28 preview 审计实测（sheet/window_facts.json）为准，按 key 分组：
  - PE 混合密度组（150.0 点/年，混合/不规则密度，不得断言单一频率）：shangzheng_pe、shenzhen_pe、cyb_pe、kcb_pe、
    market_daily_info_pe_sh_market、market_daily_info_pe_sz_gem、market_daily_info_pe_sh_star、
    market_daily_info_pe_sz_market 各 8199 点 1972-03-31→2026-11-27。
    **异常起点**：1972 早于上交所/深交所成立（1990 年代，通用知识标注推断），早期为回填；
    8199 点÷244 点/年≈33.6 年，密集段推断约 1993 起，推断待核。
  - PE 日频组（237.6 点/年≈交易日尺度）：market_daily_info_pe_sz_main、market_daily_info_pe_sh_a
    各 7209 点 1996-07-24→2026-11-27。
  - PB（日频，243.0 点/年）：shangzheng_pb、shenzhen_pb、cyb_pb 各 3987 点 2010-06-30→2026-11-27。
  - 股息率（日频，237.6 点/年）：shanghaia_guxilv、shenzhen_guxilv、chuangyeban_guxilv
    各 7209 点 1996-07-24→2026-11-27。
  本族无停更 key，末端均 2026-11-27（接近审计日 2026-11-28）。registry description 记 shangzheng_pe/kcb_pe
  数据来自上交所、shenzhen_pe/cyb_pe 数据来自深交所（转引路径未声明）；站点计算口径未声明。
  与 b1 in-0005（指数PE月频）/in-0007（全A等权中位月频）/in-0008（全A等权中位PB）池与频率不同：
  本族是交易所/市场板块日频平均估值，不重复。
  ClickHouse 映射：legulegu.series，datahub 系列 series_id=chartKey 原值（如 shangzheng_pe、market_daily_info_pe_sh_a），
  与产品页端点族的 <endpoint_slug>:<param>:<field> 约定不同（ch-legulegu-sync 管道建设中，仅引用约定）。
computation: |
  1. 按 ACCESS.md 配方取会话 cookie 与 _csrf（GET /stockdata/a-ttm-lyr 取 meta），token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)；
  2. POST preview，requestedDataKeys 按 ≤20 key/批 分批（本族 17 key 一批即可），限速 ≤1 请求/3 秒；
  3. 解析 xAxis/series，series 与 keys 顺序对齐；restrict=true 表示无权限（本族已审计 free_json）；
  4. PE/PB/股息率分别落库，附 chartKey、窗口起点/末端与频率标签（8199 点组标"混合密度待核"，不得当日频直接使用）；
  5. 8199 点组先采样核实日期密度分布（早期回填段/密集段边界）再用于历史分析；1972 起点段不得当真实历史；
  6. 同板块双 key（如 shangzheng_pe vs market_daily_info_pe_sh_market）先采样比对数值是否一致再决定合并或并列；
  7. 输出附数据日期与口径未声明说明。
unit: 平均市盈率/平均市净率为倍；股息率为 %（推断，站点未声明返回形式）。
sources:
  - title: 乐咕乐股网：数据中心 data-hub（平均PE/PB/股息率族 17 key（b2 16 key 实测窗口 + b3 pass2 新 kechuangban_guxilv 窗口未实测））
    url: https://www.legulegu.com/stockdata/data-hub
    date: 2026-11-29
intended_use: 交易所/市场板块层面平均估值（PE/PB/股息率）的日度观察，供板块间估值比较与整体估值高低判断（与 in-0005 指数PE、in-0007/in-0008 全A等权中位口径互补）。
limitations: |
  candidate 未验证。preview 窗口因 key 而异（8199/7209/3987 点三组），不是全历史；末端均 2026-11-27。
  PE 8199 点组 150.0 点/年为混合/不规则密度，不得断言单一频率；1972-03-31 起点早于上交所/深交所成立
  （1990 年代，通用知识标注推断），早期为回填，密集段推断约 1993 起（8199÷244≈33.6 年），推断待核。
  平均PE口径（整体法/算术平均/剔除规则）与股息率口径站点未声明；同板块双 key 是否同值未采样核实；
  沪A 与上海市场、深证与深圳市场池范围差异未声明。与 b1 月频指数/全A等权中位口径不可直接互比。
  b3 补录（2026-11-29）：kechuangban_guxilv 窗口未实测，股息率口径（TTM/静态）未声明；科创板 PB（kcb_pb）vip 见 in-0076。
  站点免责声明：数据来自第三方自动采集，不保证准确。
created: 2026-11-29
updated: 2026-11-29
---

# 交易所/市场板块平均估值系列（datahub 平均PE/PB/股息率族）

## 口径说明

- 覆盖（显式列表，机械匹配 registry free_json key）：PE 10 key（`shangzheng_pe`、`shenzhen_pe`、`cyb_pe`、`kcb_pe`、`market_daily_info_pe_sh_market`、`market_daily_info_pe_sz_market`、`market_daily_info_pe_sz_main`、`market_daily_info_pe_sz_gem`、`market_daily_info_pe_sh_star`、`market_daily_info_pe_sh_a`）+ PB 3 key（`shangzheng_pb`、`shenzhen_pb`、`cyb_pb`）+ 股息率 4 key（`shanghaia_guxilv`、`shenzhen_guxilv`、`chuangyeban_guxilv`、`kechuangban_guxilv`（b3 补录，窗口未实测）），共 **17 key**。
- name 对照（registry 原值）：上海市场/深圳市场/创业板/科创板/深圳主板/沪a 平均市盈率(日线)；上证/深证/创业板平均市净率；上证a股/深证a股/创业板股息率。registry description 记 shangzheng_pe/kcb_pe 数据来自上交所、shenzhen_pe/cyb_pe 数据来自深交所（转引路径未声明）；平均PE口径（整体法/算术平均/剔除规则）站点未声明。
- 窗口分组（2026-11-28 preview 审计实测，频率按点数/年推断）：

| 窗口组 | key | points | first→last | 频率推断 |
| --- | --- | --- | --- | --- |
| PE 混合密度 | shangzheng_pe、shenzhen_pe、cyb_pe、kcb_pe、market_daily_info_pe_sh_market、market_daily_info_pe_sz_gem、market_daily_info_pe_sh_star、market_daily_info_pe_sz_market | 8199 | 1972-03-31→2026-11-27 | 150.0 点/年，混合/不规则密度，不得断言单一频率；密集段推断约 1993 起（8199÷244≈33.6 年），待核 |
| PE 日频 | market_daily_info_pe_sz_main、market_daily_info_pe_sh_a | 7209 | 1996-07-24→2026-11-27 | 237.6 点/年≈交易日尺度 → 日频 |
| PB | shangzheng_pb、shenzhen_pb、cyb_pb | 3987 | 2010-06-30→2026-11-27 | 243.0 点/年 → 日频 |
| 股息率 | shanghaia_guxilv、shenzhen_guxilv、chuangyeban_guxilv | 7209 | 1996-07-24→2026-11-27 | 237.6 点/年 → 日频 |

- **异常起点（必须写明）**：8199 点组 1972-03-31 早于上交所/深交所成立（1990 年代，通用知识标注推断），早期为回填/占位推断；密集段推断约 1993 起，须采样核实密度分布后再用。
- 命名陷阱：同板块存在双 key 族（`shangzheng_pe` vs `market_daily_info_pe_sh_market`、`cyb_pe` vs `market_daily_info_pe_sz_gem`、`kcb_pe` vs `market_daily_info_pe_sh_star`、`shenzhen_pe` vs `market_daily_info_pe_sz_market`），窗口/密度相同，疑似同源不同封装（推断），是否同值须采样核实；`market_daily_info_pe_sh_a`（沪A）与 `market_daily_info_pe_sh_market`（上海市场）池范围差异未声明；`shanghaia_guxilv` name 为"上证a股股息率"（小写 a）。
- 与 b1 区分：in-0005 指数PE月频、in-0007 全A等权/中位PE月频、in-0008 全A等权/中位PB——池与频率不同，本族是交易所/市场板块日频平均估值，不重复编制。
- ClickHouse 映射：`legulegu.series`，series_id=chartKey 原值（`shangzheng_pe`、`market_daily_info_pe_sh_a`…；datahub 约定，与产品页 `<endpoint_slug>:<param>:<field>` 不同，管道建设中仅引用约定）。

## 计算步骤

1. 按 ACCESS.md 配方建立会话（浏览器 UA GET 页面取 cookie，GET /stockdata/a-ttm-lyr 取 _csrf meta），token=MD5(当天日期)。
2. POST `/api/get-aggregation-data/preview`，带 X-CSRF-TOKEN 头，16 key 一批（≤20/批），限速 ≤1 请求/3 秒。
3. 按 keys 顺序对齐 series 与 xAxis；restrict=true 即无权限（本族已审计 free_json）；检查末端日期（均 2026-11-27）。
4. PE/PB/股息率分别存储，频率标签随 key 落库；8199 点组标"混合密度待核"。
5. 8199 点组采样核实日期密度（回填段/密集段边界），1972 起点段不得当真实历史使用。
6. 同板块双 key 采样比对数值，一致才可合并，否则并列保留并注明。
7. 输出附 chartKey、区间、数据日期与口径未声明说明。

## 解读注意

- 平均PE是板块整体估值读数，口径（整体法/算术平均/亏损股处理）未声明，跨板块、跨源比较前必须先核实口径，否则数值不可比。
- 8199 点组早期回填段（1972 起）与混合密度意味着"长历史分位"不可直接自算；长周期分位须另取全量并核实密度。
- 股息率高低与估值高低互为镜像线索，但股息率口径（TTM/静态）未声明，不得与 b1 股息率条目数值直接互比。
- 本族与 in-0005/in-0007/in-0008 池、频率、口径均不同，组合使用时并列呈现而非互相替代。
- 本条目 candidate，引用须标注未验证；preview 窗口不是全历史。
