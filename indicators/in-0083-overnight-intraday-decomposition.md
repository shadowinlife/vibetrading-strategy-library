---
id: in-0083
type: indicator
title: 隔夜与日内收益分解（Overnight / Intraday Return Decomposition）
status: candidate
markets: [us, ashare]
asset_classes: [equity, index]
horizon: 日度分解，月度信号
frequency: daily
completeness: full_rules
tags: [overnight, intraday, decomposition, paper]
related: [st-0007, kn-0005, kn-0006]
formula: |
  简单收益口径（Lou-Polk-Skouras 2019，美股）：
    r_cc(i,s)      = P_close(i,s) / P_close(i,s-1) - 1
    r_intraday(i,s)= P_close(i,s) / P_open(i,s) - 1
    r_overnight(i,s)= (1 + r_cc(i,s)) / (1 + r_intraday(i,s)) - 1
    月度信号：将日度隔夜收益按月聚合（论文表述 "aggregated to the monthly level"）；
    默认复利 ON(i,t) = Π_{s∈t}(1 + r_overnight(i,s)) - 1，求和口径作稳健性对照。
    日内信号同理 ID(i,t) = Π_{s∈t}(1 + r_intraday(i,s)) - 1。
  对数收益口径（Qiao-Dam 2020，A股）：
    R_o(t) = ln(P_open(t) / P_close(t-1))
    R_d(t) = ln(P_close(t) / P_open(t))
    R(t)   = ln(P_close(t) / P_close(t-1)) = R_o(t) + R_d(t)
data_source: |
  日线 OHLC（开盘价、收盘价，复权口径一致）即可计算近似值。
  美股精确复现需 TAQ 首半小时（9:30–10:00）VWAP 作为 "open"；日线开盘价是其代理
  （论文以 CRSP 开盘价做稳健性检验）。A股用日线开收盘即可（Qiao-Dam 对数口径）。
  美股样本 CRSP-Compustat + TAQ；A股样本指数日线开收盘。
computation: |
  1. 取复权日线开盘价 P_open 与收盘价 P_close（前一日收盘 P_close_prev）。
  2. 美股简单口径：先算 r_intraday = P_close/P_open - 1，再算 r_cc = P_close/P_close_prev - 1，
     最后 r_overnight = (1+r_cc)/(1+r_intraday) - 1（保证 r_cc ≈ r_overnight + r_intraday 的分解恒等式）。
     精确口径把 P_open 替换为首半小时 VWAP；日线开盘价为代理，须标注。
  3. A股对数口径：R_o = ln(P_open/P_close_prev)，R_d = ln(P_close/P_open)。
  4. 月度信号：默认对日度收益复利聚合到月（Π(1+r)-1）；论文仅称 "aggregated"，
     未给显式聚合公式，求和口径作稳健性对照。
  5. 横截面按过去一月隔夜（或日内）收益十分位分组，市值加权，做多最高组/做空最低组（美股）。
     A股 Qiao-Dam 为指数/市场层面均值，非横截面多空。
  6. 输出 隔夜收益、日内收益、close-to-close 收益三列，附口径（简单/对数、开盘价代理与否）。
unit: 收益为小数（decimal return）；月度 alpha 以 %/月 报告；对数口径为对数收益。
sources:
  - title: "Lou, Polk & Skouras (2019), A tug of war: Overnight versus intraday expected returns, Journal of Financial Economics 134(1): 192-213"
    url: https://doi.org/10.1016/j.jfineco.2019.03.011
    date: "2019"
  - title: "Lou-Polk-Skouras 作者工作论文 PDF（含分解公式与首半小时 VWAP 口径）"
    url: https://personal.lse.ac.uk/POLK/research/TugOfWar.pdf
    date: "2019"
  - title: "Qiao & Dam (2020), The overnight return puzzle and the 'T+1' trading rule in Chinese stock markets, Journal of Financial Markets 50: 100534（online 2019）"
    url: https://doi.org/10.1016/j.finmar.2020.100534
    date: "2020"
intended_use: 为 kn-0005（美股隔夜/日内拔河）与 kn-0006（A股隔夜折价/T+1）提供可计算的隔夜与日内收益分解信号，区分收益来源时段。
limitations: 美股精确口径需日内首半小时 VWAP，日线开盘价仅为代理，须标注；月度聚合方式论文未给显式公式（"aggregated"），默认复利、求和作对照；A股对数口径与美股简单口径不可直接混用；隔夜与日内两腿符号相反，close-to-close 合成 alpha 可能近零；本指标为 candidate，未独立验证，仅供参考。
created: 2026-12-04
updated: 2026-12-04
---

# 隔夜与日内收益分解（Overnight / Intraday Return Decomposition）

## 口径说明

- **分解恒等式**：close-to-close 收益可拆为隔夜（前收盘→今开盘）与日内（今开盘→今收盘）两段。美股 Lou-Polk-Skouras (2019) 用简单收益比值口径 `r_overnight = (1+r_cc)/(1+r_intraday) - 1`，保证两段复合还原 close-to-close；A股 Qiao-Dam (2020) 用对数收益口径 `R = R_o + R_d`，两段相加还原。两种口径不可混用。
- **"开盘价"的精确含义**：论文的 open 是 TAQ 首半小时（9:30–10:00）VWAP，不是日线官方开盘价。日线开盘价是代理（论文以 CRSP 开盘价做稳健性），用日线复现时必须标注"代理口径"。A股 Qiao-Dam 直接用日线开收盘，无需日内。
- **月度聚合**：论文表述为把日度隔夜/日内收益 "aggregated to the monthly level"，未给显式求和或复利公式。本指标默认复利 `Π(1+r)-1`，并把求和口径列为稳健性对照，不声称这是论文唯一口径。
- **复权与缺失**：开收盘须同一复权口径；停牌/无开盘价日跳过；A股集合竞价开盘价即官方开盘价。

## 计算步骤

1. 取复权日线 `P_open`、`P_close`、`P_close_prev`。
2. 美股简单口径：`r_intraday = P_close/P_open - 1`；`r_cc = P_close/P_close_prev - 1`；`r_overnight = (1+r_cc)/(1+r_intraday) - 1`。精确复现把 `P_open` 换成首半小时 VWAP。
3. A股对数口径：`R_o = ln(P_open/P_close_prev)`；`R_d = ln(P_close/P_open)`。
4. 月度信号：默认复利聚合到月；求和口径作对照。
5. 美股横截面：按过去一月隔夜（或日内）收益十分位分组，市值加权，多最高/空最低。A股为指数层面均值，不做横截面多空。
6. 输出隔夜、日内、close-to-close 三列收益，附口径标注（简单/对数、开盘价是否代理）。

## 解读注意

- **两腿符号相反**：美股隔夜赢家组合的隔夜 alpha 为正（3.47%/月，t=16.83）而日内 alpha 为负（-3.02%/月，t=-9.74）；close-to-close 合成后 alpha 可能近零。不要只存 close-to-close 价差而丢掉分解（见 kn-0005）。
- **A股符号与美股相反**：A股平均隔夜收益为负（约 -6bp，T+1 折价约 14bp），且个股隔夜收益反向预测首半小时（Zhang-Zhang-Xue 2024）。不可把美股"隔夜动量"符号照搬到 A股（见 kn-0006）。
- **代理口径滞后/失真**：日线开盘价与首半小时 VWAP 在跳空/高波动日差异大，代理口径会引入噪声，报告时须注明。
- **聚合方式敏感**：复利与求和在高收益月差异明显，结论应同时报告两种口径。
- 本指标 status=candidate，未独立验证，仅供参考；当前数字须由量化工具取数，本库不提供实时值。
