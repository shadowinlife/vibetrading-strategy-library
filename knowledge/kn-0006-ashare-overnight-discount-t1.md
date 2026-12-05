---
id: kn-0006
type: knowledge
title: A股隔夜收益折价与 T+1 制度
status: candidate
markets: [ashare]
asset_classes: [equity, index]
horizon: 日度（隔夜/日内分解）
frequency: daily
tags: [overnight, t-plus-1, ashare, institutional, paper]
indicators: [in-0083]
related: [kn-0005]
sources:
  - title: "Qiao & Dam (2020), The overnight return puzzle and the 'T+1' trading rule in Chinese stock markets, Journal of Financial Markets 50: 100534（online 2019）"
    url: https://doi.org/10.1016/j.finmar.2020.100534
    date: "2020"
  - title: "Qiao-Dam 出版商摘要页（ScienceDirect；直接抓取被阻，数字来自搜索返回的出版商摘要/全文摘录，DOI 与期刊元数据经 Crossref 验证）"
    url: https://www.sciencedirect.com/science/article/abs/pii/S1386418120300033
    date: "2020"
  - title: "An, Su & Wang 等 (2022), 隔夜收益异象的非对称性, Journal of Risk and Financial Management 15(11): 534（样本 1995–2021，3665 只）"
    url: https://www.mdpi.com/1911-8074/15/11/534
    date: "2022"
  - title: "Zhang, Zhang & Xue (2024), Overnight return reversal in the Chinese stock market, Applied Economics 57(43): 6933-6947（个股隔夜收益反向预测首半小时）"
    url: https://doi.org/10.1080/00036846.2024.2387365
    date: "2024"
intended_use: 判断 A股开盘折价与隔夜收益为负的结构性原因（T+1 制度），用于隔夜/日内收益分解、开盘定价与制度依赖性评估。
limitations: 样本 A股 2000-01-04 至 2019-05-31，8 大指数；Qiao-Dam 直接 ScienceDirect 抓取被阻，-6bp/14bp 数字来自搜索返回的出版商摘要/全文摘录（DOI/期刊经 Crossref 验证）；论文为指数/市场层面均值，非横截面多空因子；效应制度依赖（T+0 环境下消失）；An et al 2022 摘要无效应量数字（仅方向与样本）；Zhang-Zhang-Xue 2024 摘要无样本/效应量；做空约束与交易成本；本条 candidate，未验证，仅供参考。
created: 2026-12-04
updated: 2026-12-04
---

# A股隔夜收益折价与 T+1 制度

## 主张

A股平均隔夜收益显著为负（8 大指数约 -6bp），源于 T+1 交易制度造成的开盘价折价（估计约 14bp）；该异象是制度性的，在 T+0 环境下消失，而非普适的行为情绪异象。

## 机制（为什么）

- **T+1 折价链条**：T+1 禁止当日买入当日卖出 → 买方承担隔夜持仓风险并要求开盘价折价 → 开盘价被系统性压低 → 隔夜收益（前收盘→今开盘）平均为负。
- **前提条件**：T+1 交易规则存在。论文证据：T+0 时期（1993–1994、B股 2001）平均隔夜收益显著为正；不受 T+1 约束的债券、期货、HS300 期货隔夜收益为正，而 HS300 指数本身为负——同一标的期货与现货符号相反，指向制度而非情绪。
- **效应（Qiao-Dam，样本 2000-01-04–2019-05-31，8 指数）**：平均隔夜收益约 **-6bp**（全部 8 指数显著为负）；估计平均 **T+1 折价 14bp**。
- **非对称性（An et al 2022，样本 1995–2021，3665 只，已验证）**：隔夜异象非对称——日内收益为负后隔夜显著为负，日内收益为正后不显著；与投资者关注有关。摘要未给效应量数字。
- **个股反转（Zhang-Zhang-Xue 2024，摘要级）**：个股层面隔夜收益**反向**预测首半小时收益，由集合竞价机制与 T+1 解释；与美股隔夜动量符号相反。

## 用法

1. 用 [in-0083](../indicators/in-0083-overnight-intraday-decomposition.md) 的对数口径计算 A股隔夜/日内收益：`R_o=ln(P_open/P_close_prev)`，`R_d=ln(P_close/P_open)`。
2. 判断环节：开盘折价评估与隔夜/日内收益归因——A股隔夜弱势是制度折价，不宜简单解读为看空情绪。
3. 数据：日线开盘价与收盘价足够（Qiao-Dam 口径），无需日内。
4. 与 [kn-0005](kn-0005-overnight-intraday-tug-of-war.md)（美股隔夜/日内拔河）对照：美股隔夜动量为正、A股隔夜平均为负，符号相反，不可移植；与 st-0010（A股两融背离择时）等 A股条目组合时注意制度背景。

## 失效情形

- **制度变更**：若交易规则改为 T+0（或试点），折价应衰减/消失；T+0 时期与不受 T+1 约束的品种（债券/期货/HS300 期货）隔夜收益为正，是直接反例。
- **非横截面因子**：论文记录的是指数/市场层面平均隔夜收益，不是横截面多空价差；不能直接当作选股因子使用。
- **做空与成本**：A股做空约束与交易成本使"做空隔夜/做多日内"的操作化难以实现；该操作化是采集者的建议，非论文提出的因子。
- **数字来源限制**：Qiao-Dam 直接抓取被阻，-6bp/14bp 来自搜索返回的出版商摘要/全文摘录，DOI 与期刊元数据经 Crossref 验证；引用时须注明此限制。
- **A股隔夜符号与美股相反**：把美股隔夜动量（kn-0005）照搬到 A股会方向错误。
