---
id: in-0014
type: indicator
title: 两融余额与资金变动（margin-trading-data，分交易所，日频）
status: candidate
markets: [ashare]
asset_classes: [equity]
horizon: 日频
related: [in-0003, in-0015]
formula: |
  rzye = 融资余额；rzmre = 融资买入额；rzche = 融资偿还额
  rqye = 融券余额；rqmcl = 融券卖出量；rzrqye = 融资融券余额
  单位已交叉验证：金额字段为亿元，rqmcl 为万股（见口径说明）
  净融资买入 = rzmre − rzche（自算）
  datahub 融资买入强度（b3 补录 2 key）：rzmre_divide_vol = 融资买入/成交额；rzmre_divide_total_mv = 融资买入(亿元)/总市值(亿元)（name 原值，口径待核）。
data_source: |
  legulegu 端点 /stockdata/margin-trading-data?token=（margin-trading 页，jQuery 族；ACCESS.md 记两融属部分免 token 端点）。
  频率：日频；匿名窗口实测 598 行 = 2 交易所 × 299 交易日，2025-09-01→2026-11-26（约 15 个月，全历史深度未验证）。
  字段：date/exchangeId/rzye/rzmre/rzche/rqye/rqmcl/rzrqye；样本按日期降序（最新在前）。
  exchangeId ∈ {0,1} 分交易所；与沪/深的对应关系未随样本声明，使用前须核对。
  单位交叉验证（rzrqye 页 meta 2026-11-26 vs 样本同日两所合计）：
  rzrqye 11197.32+10079.23=21276.55 亿 = 页面公布"融资融券余额 21276.55 亿"；
  rzmre 537.81+459.68=997.49 亿 = 页面"融资买入额 997.49 亿"；
  rqmcl 8388.68+5326.11=13714.79 万股 = 页面"融券卖出量 13714.79(万股)"。
  ClickHouse 映射：legulegu.series，series_id 约定 <endpoint_slug>:<param>:<field>，
  如 margin-trading-data:0:rzye、margin-trading-data:1:rzrqye（ch-legulegu-sync 管道并行建设中，仅引用约定）。
  datahub 现成 key（2026-11-29 b2 补录）：rzrqye（融资融券余额，两市合计口径），
  POST /api/get-aggregation-data/preview?token=（X-CSRF-TOKEN 头），series_id=chartKey 原值 rzrqye。
  窗口（window_facts.json 实测）：3987 点 2010-06-30→2026-11-27（243 点/年≈日频）——
  **远长于产品页 margin-trading-data 匿名窗口（约 15 个月）**，是合计余额长历史的补充取数路径；
  但 datahub 仅合计余额单序列，分交易所/融资买入/融券明细仍须产品页端点（短窗口）。数值与产品页两所合计未交叉核对。
  b3 补录（2026-11-29，2 key）：rzmre_divide_vol（全部a股 融资买入/成交额）、rzmre_divide_total_mv（全部a股 融资买入(亿元)/总市值(亿元)），
  pass2 逐 key 精审 free_json，窗口未实测（无 window_facts 记录）。融资买入强度比值（相对成交/市值），
  分子分母单位与合计口径站点未声明，使用前须核实；与产品页 rzmre 未交叉核对。
computation: |
  1. GET /stockdata/margin-trading-data?token=<MD5(当天 YYYY-MM-DD)>；
  2. 按 exchangeId 分组、按 date 升序重排（原始降序）；
  3. 两市合计 = 同日期两所相加（合计口径与 rzrqye 页一致，已验证）；
  4. 净融资买入 = rzmre − rzche；融资余额增速/新高状态自行计算；
  5. 输出附交易所映射核对结果、窗口起点与数据日期。
unit: rzye/rzmre/rzche/rqye/rzrqye 为亿元；rqmcl 为万股。
sources:
  - title: 乐咕乐股网：融资融券资金变动（margin-trading）
    url: https://www.legulegu.com/stockdata/margin-trading
    date: 2026-11-28
  - title: 乐咕乐股网：融资融券余额(沪深)（rzrqye，页面 meta 用于单位交叉验证；其自有端点 rzrqye-data 404 未验证）
    url: https://www.legulegu.com/stockdata/rzrqye
    date: 2026-11-28
  - title: 乐咕乐股网：数据中心 data-hub（rzrqye 合计余额 1 key（3987 点 2010-06-30→2026-11-27）+ b3 补 rzmre_divide_vol/rzmre_divide_total_mv 2 key（pass2 精审 free_json，窗口未实测））
    url: https://www.legulegu.com/stockdata/data-hub
    date: 2026-11-29
intended_use: A 股杠杆资金规模与动能的日频度量，供 in-0003 两融背离子信号与杠杆情绪判断使用。
limitations: |
  candidate 未验证。匿名窗口仅约 15 个月（2025-09-01 起），2010 年以来的完整历史不可得（全历史深度未验证，
  非会员时间窗限制疑似存在）；exchangeId 与沪/深映射未声明；rzrqye 页自有端点 404，合计口径靠页面 meta 交叉验证。
  融券字段（rqye/rqmcl）在 2024 年融券政策收紧后量级极小，历史比较须注意政策断点。
  datahub 补录（2026-11-29）：rzrqye 合计余额长历史（2010 起）经 preview 可取，但仅合计单序列，
  分交易所/融资买入/融券明细仍受产品页短窗口限制；datahub 与产品页数值未交叉核对；preview 窗口非全历史。
  b3 补录 rzmre_divide_vol/rzmre_divide_total_mv 窗口未实测，比值口径（单位/合计范围）未声明，核实前不得跨源比较。
  站点免责声明：第三方自动采集不保证准确。
created: 2026-11-28
updated: 2026-11-29
---

# 两融余额与资金变动（margin-trading-data）

## 口径说明

- 分交易所日频序列：exchangeId ∈ {0,1}（沪/深映射未声明，须核对）；样本降序排列。
- 单位已用 rzrqye 页面 meta 交叉验证（2026-11-26）：金额亿元、融券卖出量万股，两所合计与页面公布值逐项一致。
- 样本最新行（2026-11-26）：exchangeId=0 rzye=11010.7、rzrqye=11197.32；exchangeId=1 rzye=9975.22、rzrqye=10079.23。
- 匿名窗口：2025-09-01→2026-11-26（598 行）；更早历史未验证。
- ClickHouse 映射：`legulegu.series`，series_id=`margin-trading-data:<exchangeId>:<field>`（管道建设中，仅引用约定）。
- datahub 现成 key（2026-11-29 b2 补录）：rzrqye（融资融券余额合计），series_id=chartKey 原值，3987 点 2010-06-30→2026-11-27（日频）——长历史合计余额补充路径（产品页匿名窗口仅约 15 个月）；分交易所/明细仍走产品页短窗口。datahub 合计与产品页两所合计未交叉核对。
- datahub b3 补录（2026-11-29，2 key）：`rzmre_divide_vol`（融资买入/成交额）、`rzmre_divide_total_mv`（融资买入/总市值），pass2 精审 free_json，窗口未实测；融资买入强度比值，口径未声明须核实。

## 计算步骤

1. 带当天 token 请求端点（ACCESS.md 记两融属部分免 token 族，token 仍按配方携带）。
2. 按 exchangeId 分组，date 升序重排。
3. 核对交易所映射（与交易所官方公布值对照）后再标注沪/深。
4. 两市合计、净融资买入（rzmre−rzche）、余额滚动新高/增速自行计算。
5. 输出附窗口起点、映射核对与数据日期。

## 解读注意

- 融资余额创新高而指数不创新高 = 杠杆动能背离（in-0003 子信号），顶部风险辅助证据。
- 余额是存量，买入额是流量：存量高位+流量萎缩 = 杠杆盘钝化，信号含义减弱。
- 融券端政策断点（2024 收紧）使 rqye/rqmcl 历史不可比。
- 匿名窗口短，长期分位不可算；需要长历史时走交易所官方/Tushare 口径并声明来源切换。
- 本条目 candidate，引用须标注未验证。
