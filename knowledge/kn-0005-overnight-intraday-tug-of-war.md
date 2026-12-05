---
id: kn-0005
type: knowledge
title: 隔夜与日内收益的拔河（Lou-Polk-Skouras 2019）
status: candidate
markets: [us]
asset_classes: [equity]
horizon: 月度信号（过去一月），持有月度
frequency: daily
tags: [overnight, intraday, clientele, reversal, paper]
indicators: [in-0083]
related: [st-0007]
sources:
  - title: "Lou, Polk & Skouras (2019), A tug of war: Overnight versus intraday expected returns, Journal of Financial Economics 134(1): 192-213"
    url: https://doi.org/10.1016/j.jfineco.2019.03.011
    date: "2019"
  - title: "Lou-Polk-Skouras 作者工作论文 PDF（分解公式、首半小时 VWAP 口径、样本与效应）"
    url: https://personal.lse.ac.uk/POLK/research/TugOfWar.pdf
    date: "2019"
  - title: "Lou-Polk-Skouras LSE 研究记录页"
    url: https://researchonline.lse.ac.uk/id/eprint/87481/
    date: "2019"
  - title: "Aboody, Even-Tov, Lehavy & Trueman (2018), Overnight Returns and Firm-Specific Investor Sentiment, JFQA 53(2): 485-505（引用更正：此标题属 Aboody 等，非 Lou-Polk-Skouras）"
    url: https://doi.org/10.1017/S0022109017000989
    date: "2018"
intended_use: 判断美股个股收益的时段来源（隔夜 vs 日内），识别隔夜动量与日内反转的"拔河"结构，用于短期反转风险与收益分解判断。
limitations: 样本美股 CRSP-Compustat + TAQ 1993–2013；精确口径需日内首半小时 VWAP，日线开盘价仅为代理；隔夜与日内两腿符号相反，close-to-close 合成 alpha 可能近零；作者明示交易成本使实际盈利"much less attractive"；无发表后衰减检验；A股制度不同（T+1/集合竞价），隔夜收益平均为负且反向预测首半小时，美股符号不可照搬（见 kn-0006）；本条 candidate，未验证，仅供参考。
created: 2026-12-04
updated: 2026-12-04
---

# 隔夜与日内收益的拔河（Lou-Polk-Skouras 2019）

## 主张

美股过去一月隔夜收益相对高的股票，其未来隔夜收益继续显著为正（隔夜动量），而同一组合的日内收益显著为负（日内反转），两腿符号相反形成"拔河"。

## 机制（为什么）

- **投资者 clientele 异质性**：隔夜与日内由不同投资者群体主导，产生各自持续的需求/价格压力。隔夜需求压力推动隔夜收益延续，日内另一群体逆向交易造成反转。
- **跨期反转抵消**：机构倾向于在日内逆动量交易（trade against momentum），使隔夜赢家在日内回吐，形成隔夜正、日内负的拔河结构。
- **前提条件**：存在隔夜/日内投资者分层与临时价格压力；信号按过去一月隔夜（或日内）收益排序。论文报告该模式在信号滞后长达 60 个月时仍持续，联合检验 t 值 >20。
- **效应（论文 PDF 验证，样本 1993–2013）**：隔夜赢家减输家组合的隔夜三因子 alpha **3.47%/月，t=16.83**；同一组合日内三因子 alpha **-3.02%/月，t=-9.74**。按日内收益排序：日内 alpha **2.41%/月，t=7.70**，隔夜 alpha **-1.77%/月，t=-7.89**。

## 用法

1. 用 [in-0083](../indicators/in-0083-overnight-intraday-decomposition.md) 分解隔夜与日内收益（美股简单口径 `r_overnight=(1+r_cc)/(1+r_intraday)-1`）。
2. 判断环节：个股收益来源诊断与短期反转风险评估——隔夜强势股警惕日内回吐，不要只看 close-to-close 总收益。
3. 数据：日线开收盘可作近似（开盘价是首半小时 VWAP 的代理，须标注）；精确复现需 TAQ 首半小时（9:30–10:00）VWAP 与开/收盘执行。
4. 与 [kn-0006](kn-0006-ashare-overnight-discount-t1.md)（A股隔夜折价/T+1）对照：两市场隔夜符号相反，不可直接移植；与 st-0007（短期反转）组合理解日内反转腿。

## 失效情形

- **close-to-close 合成 alpha 近零**：隔夜与日内两腿符号相反，合成后可能互相抵消，这不是一个免费的 close-to-close 多空策略。
- **交易成本**：作者明示交易成本使实际盈利"much less attractive"；精确实现需日内开/收盘执行，容量与成本约束大。
- **样本与衰减**：样本止于 2013，论文无发表后衰减检验；本次采集未验证到独立衰减证据。
- **A股不可照搬**：A股平均隔夜收益为负（T+1 折价），且个股隔夜收益反向预测首半小时（Zhang-Zhang-Xue 2024），与美股隔夜动量符号相反（见 kn-0006）。
- **代理口径失真**：日线开盘价与首半小时 VWAP 在跳空/高波动日差异大，代理口径引入噪声。

## 引用更正（重要）

用户原引标题 "Overnight Returns and Firm-Specific Investor Sentiment"（Lou-Polk-Skouras 2019 JFE）实为 **Aboody, Even-Tov, Lehavy & Trueman (2018), JFQA 53(2): 485-505**（DOI 10.1017/S0022109017000989）。Lou-Polk-Skouras (2019) 的 JFE 论文标题是 **"A tug of war: Overnight versus intraday expected returns"**（134(1): 192-213）。两者不同：Aboody 等用日度 close-to-open 隔夜收益作为公司特定情绪代理，摘要报告短期持续性与长期跑输（**无效应量数字**），日线数据足够；本条的大价差分解数字属 Lou-Polk-Skouras。引用时务必区分，勿把 Aboody 标题挂到 Lou-Polk-Skouras 名下。
