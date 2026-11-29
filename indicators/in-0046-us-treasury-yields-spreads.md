---
id: in-0046
type: indicator
title: 美债收益率曲线与中美利差系列（datahub treasury yield 族，13 key，含命名陷阱与重复利差对）
status: candidate
markets: [ashare, us]
asset_classes: [bond, macro]
horizon: 日频尺度，宏观周期与跨境资金观察
related: [in-0011, in-0066]
formula: |
  收益率水平：us_3m_treasury_yield=美国3月期、us_2y_treasury_yield=美国2年期、us_10y_treasury_yield=美国10年期、
  us_30y_treasury_yield=美国30年期国债收益率；us_10y_real_treasury_yield=美国10年期实际收益率（description 明示 TIPS 口径）；
  us_20y_treasury_yield=美国20年期国债收益率（b3 pass2 精审 free_json，窗口未实测）。
  利差（以 registry name 为准，不以 key 字面为准）：
  us_10y_2y_dif = 美10y − 美2y；us_10y_minus_1y_treasury_yield = 美10y − 美1y；
  us_3m_minus_10y_treasury_yield = 美10y − 美3m（**key 字面 3m−10y 与 name 相反，name="美国10年期国债收益率-美国3月期国债收益率"，以 name 为准**）；
  us10y2y_treasury_yield_dif = 美债10年−2年利差；us10y3m_treasury_yield_dif = 美债10年−3个月利差（5480 点组，与 5159 点组同语义不同窗口）。
  中美利差：cn_us_10y_dif = 中国10y − 美国10y；
  cn10y_minus_us_10y3m = 中国10y − max(美国10y, 美国3m)（name="中国10年期国债收益率－美国10年期/3个月期国债收益率中的较高者"，
  description：为兼顾美债曲线倒挂情形；中国利率日期缺失时向前匹配最近 10 个自然日内的可用数据）。
data_source: |
  legulegu data-hub 聚合探针端点 POST /api/get-aggregation-data/preview?token=<MD5(当天 YYYY-MM-DD)>，
  须带 X-CSRF-TOKEN 头（取法见 ACCESS.md），body {"requestedDataKeys":[...]}（每批 ≤20 key）；
  响应 xAxis/series/yAxisNames 与 keys 顺序对齐。本族 chartKey（=series_id 原值）共 13 key：
  us_10y_treasury_yield、us_3m_treasury_yield、us_10y_real_treasury_yield、us_10y_2y_dif、cn_us_10y_dif、
  us_2y_treasury_yield、us_3m_minus_10y_treasury_yield、cn10y_minus_us_10y3m、us_30y_treasury_yield、
  us_10y_minus_1y_treasury_yield、us10y2y_treasury_yield_dif、us10y3m_treasury_yield_dif；
  b3 补录 us_20y_treasury_yield（美国20年期国债收益率，pass2 精审 free_json，窗口未实测，无 window_facts 记录）。
  频率与窗口以 window_facts.json（2026-11-28 preview 审计实测）为准，按 key 分组：
  - 日频尺度（250.2 点/年≈交易日）：us_10y_treasury_yield、us_3m_treasury_yield、us_10y_real_treasury_yield、
    us_10y_2y_dif、cn_us_10y_dif、us_2y_treasury_yield、us_3m_minus_10y_treasury_yield、cn10y_minus_us_10y3m、
    us_30y_treasury_yield、us_10y_minus_1y_treasury_yield 共 10 key，各 5159 点 2006-03-01→2026-10-14。
  - 日频尺度（253.5 点/年）：us10y2y_treasury_yield_dif、us10y3m_treasury_yield_dif 共 2 key，
    各 5480 点 2005-01-31→2026-09-15。
  两组末端均滞后审计日 2026-11-28（2026-10-14 / 2026-09-15）。
  重复利差对：us_10y_2y_dif 与 us10y2y_treasury_yield_dif 同为 10y−2y，us_3m_minus_10y_treasury_yield（按 name）
  与 us10y3m_treasury_yield_dif 同为 10y−3m，但窗口不同（5159 vs 5480），口径/来源差异未声明，不得混用或拼接。
  中国国债收益率的转引路径站点未声明（中国债券信息网/财政部为推断）。
  ClickHouse 映射：legulegu.series，datahub 系列 series_id=chartKey 原值（如 us_10y_treasury_yield、cn_us_10y_dif），
  与产品页端点族的 <endpoint_slug>:<param>:<field> 约定不同（ch-legulegu-sync 管道并行建设中，仅引用约定）。
computation: |
  1. 按 ACCESS.md 配方取会话 cookie 与 _csrf（GET /stockdata/a-ttm-lyr 取 meta），token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)；
  2. POST preview，requestedDataKeys 按 ≤20 key/批 分批（本族 13 key 一批即可），限速 ≤1 请求/3 秒；
  3. 解析 xAxis/series，series 与 keys 顺序对齐；restrict=true 表示无权限（本族 13 key 已审计 free_json）；
  4. 按 key 落库，附 chartKey、窗口起点/末端与频率标签（日频尺度）；利差方向一律以 registry name 为准
    （us_3m_minus_10y_treasury_yield 实为 10y−3m），落库时附 name 原值防误读；
  5. 重复利差对（10y−2y 两 key、10y−3m 两 key）分别存储，不混用不拼接；跨组比较先对齐区间并注明窗口差异；
  6. cn10y_minus_us_10y3m 注意中国利率缺失日向前匹配 ≤10 自然日的口径（description 原值），对齐中美日期时标注匹配 lag；
  7. 利差倒挂/分位自算（窗口注明）；输出附数据日期与末端滞后说明。
unit: "收益率为 %（年化收益率惯例，推断）；利差为百分点（pct，推断）；站点未随接口声明单位"
sources:
  - title: 乐咕乐股网：数据中心 data-hub（treasury yield 族 13 key（b2 12 key 实测窗口 + b3 pass2 新 us_20y_treasury_yield 窗口未实测））
    url: https://www.legulegu.com/stockdata/data-hub
    date: 2026-11-29
  - title: 美国财政部（美债收益率曲线；转引，站点未声明转引路径）
    url: https://home.treasury.gov/
    date: 2026-11-29
  - title: 中国债券信息网（中国国债收益率，站点未声明转引路径，url 标注推断；原始发布方为中国债券信息网/财政部）
    url: https://www.chinabond.com.cn/
    date: 2026-11-29
intended_use: 美债收益率曲线形态（3m/2y/10y/30y 与 10y−2y、10y−3m、10y−1y 利差）、实际利率（TIPS）与中美利差（含倒挂兼容口径）的宏观观察，供景气周期、货币政策差异与跨境资金/人民币方向判断；与 in-0011 中国10年国债收益率倒数互补。
limitations: |
  candidate 未验证。preview 窗口因组而异（5159/5480 点两组），不是全历史；末端滞后审计日 2026-11-28
  （10 key 组至 2026-10-14，2 key 组至 2026-09-15）。
  命名陷阱：us_3m_minus_10y_treasury_yield 实为 10y−3m（以 name 为准）；cn10y_minus_us_10y3m 为 CN10y−max(US10y,US3m)，
  不是简单中美 10y 利差。重复利差对（10y−2y、10y−3m 各两 key）窗口不同、口径/来源差异未声明，不得混用。
  中国利率缺失日向前匹配 ≤10 自然日（description），中美对齐存在匹配 lag；中国国债收益率转引路径未声明（推断）。
  期限利差倒挂的衰退含义为通用解读（description 亦持此说），不是本库验证结论。
  b3 补录（2026-11-29）：us_20y_treasury_yield 窗口未实测，不得类比 5159/5480 点两组；20年期为超长端，流动性与 10y/30y 不同（通用知识推断）。
  站点免责声明：数据来自第三方自动采集，不保证准确。
created: 2026-11-29
updated: 2026-11-29
---

# 美债收益率曲线与中美利差系列（datahub treasury yield 族）

## 口径说明

- 显式 key 清单（机械匹配 registry free_json，共 **13 key**）：`us_10y_treasury_yield`、`us_3m_treasury_yield`、`us_10y_real_treasury_yield`、`us_10y_2y_dif`、`cn_us_10y_dif`、`us_2y_treasury_yield`、`us_3m_minus_10y_treasury_yield`、`cn10y_minus_us_10y3m`、`us_30y_treasury_yield`、`us_10y_minus_1y_treasury_yield`、`us10y2y_treasury_yield_dif`、`us10y3m_treasury_yield_dif`、`us_20y_treasury_yield`（b3 补录，窗口未实测）。
- 窗口分组（window_facts.json 实测，频率按点数/年推断）：

| 窗口组 | key | points | first→last | 点/年 | 频率推断 |
| --- | --- | --- | --- | --- | --- |
| 日频尺度 A（10 key） | us_10y_treasury_yield、us_3m_treasury_yield、us_10y_real_treasury_yield、us_10y_2y_dif、cn_us_10y_dif、us_2y_treasury_yield、us_3m_minus_10y_treasury_yield、cn10y_minus_us_10y3m、us_30y_treasury_yield、us_10y_minus_1y_treasury_yield | 5159 | 2006-03-01→2026-10-14 | 250.2 | ≈交易日尺度 → 日频 |
| 日频尺度 B（2 key） | us10y2y_treasury_yield_dif、us10y3m_treasury_yield_dif | 5480 | 2005-01-31→2026-09-15 | 253.5 | ≈交易日尺度 → 日频 |

- **命名陷阱（必须写明，以 registry name 为准）**：
  - `us_3m_minus_10y_treasury_yield`：key 字面暗示 3m−10y，但 name="美国10年期国债收益率-美国3月期国债收益率"，实际为 **10y−3m**，方向与 key 字面相反。
  - `cn10y_minus_us_10y3m`：name="中国10年期国债收益率－美国10年期/3个月期国债收益率中的较高者"，即 **CN10y − max(US10y, US3m)**（description：为兼顾美债曲线倒挂情形）；不是简单中美 10y 利差。中国利率日期缺失时向前匹配最近 10 个自然日内的可用数据（description 原值）。
  - **重复利差对**：`us_10y_2y_dif` 与 `us10y2y_treasury_yield_dif` 同为 10y−2y 利差，但窗口不同（5159 vs 5480）；同理 `us_3m_minus_10y_treasury_yield`（按 name 为 10y−3m）与 `us10y3m_treasury_yield_dif` 同为 10y−3m、窗口不同。口径/来源差异未声明，**不得混用或拼接**，跨组比较先对齐区间。
  - `us_10y_real_treasury_yield` = 实际收益率，description 明示为 10 年期通胀保值债券（TIPS）收益率。
  - `cn_us_10y_dif` = 中美 10 年利差（CN10y − US10y，name 原值）。
- 单位：收益率 %、利差百分点（均为惯例推断，站点未声明）。
- 与 in-0011 的关系：in-0011 为中国 10 年国债收益率倒数（股债性价比口径），本条目提供收益率水平与利差本体，互补不重复。
- ClickHouse 映射：`legulegu.series`，series_id=chartKey 原值（`us_10y_treasury_yield`、`cn_us_10y_dif`…；datahub 约定，与产品页 `<endpoint_slug>:<param>:<field>` 约定不同，管道建设中仅引用约定）。

## 计算步骤

1. 按 ACCESS.md 配方建立会话（浏览器 UA GET 页面取 cookie，GET /stockdata/a-ttm-lyr 取 _csrf meta），token=MD5(当天日期，Asia/Shanghai)。
2. POST `/api/get-aggregation-data/preview`，带 X-CSRF-TOKEN 头，12 key 一批（≤20/批），限速 ≤1 请求/3 秒。
3. 按 keys 顺序对齐 series 与 xAxis；restrict=true 即无权限（本族已审计 free_json）；检查末端日期（两组均滞后审计日 2026-11-28）。
4. 按 key 落库并附窗口/频率标签；利差方向以 name 为准，落库附 name 原值（尤其 us_3m_minus_10y_treasury_yield 实为 10y−3m）。
5. 重复利差对分别存储、不混用；cn10y_minus_us_10y3m 标注中国利率向前匹配 ≤10 自然日的 lag。
6. 倒挂识别（利差 < 0）与滚动分位自算（窗口注明，两组各自计算）；输出附 chartKey、区间、数据日期与末端滞后说明。

## 解读注意

- 期限利差倒挂（10y−2y、10y−3m 转负）通常被视为经济衰退的领先信号（通用解读标注，description 亦持此说）；description 称 10y−3m 在判断美国衰退时价值相对更高。倒挂是领先指标不是即时信号，领先时长不稳定。
- description 给出利差与景气循环四阶段的对应（增速缩窄→过热翻负→衰退扩大→复苏持稳），属站点解读框架，引用须标注未验证。
- 中美利差（cn_us_10y_dif）反映两国景气与货币政策差异，影响外资流入意愿与人民币方向（description 原值解读）；cn10y_minus_us_10y3m 是倒挂兼容口径，读数与简单中美利差不可互换。
- 实际收益率（TIPS）更直接反映美联储货币政策变化（description 原值），与名义 10y 的差隐含通胀预期（推断）。
- 重复利差对窗口/口径差异未声明，混用会引入不可解释的跳变；两组末端滞后不同（2026-10-14 vs 2026-09-15），"最新利差"须注明取自哪组。
- 本条目 candidate，引用须标注未验证；preview 窗口不是全历史，长周期分位须另取全量数据。
