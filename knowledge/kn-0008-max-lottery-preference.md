---
id: kn-0008
type: knowledge
title: MAX 彩票偏好因子（Bali-Cakici-Whitelaw 2011）
status: candidate
markets: [us]
asset_classes: [equity]
horizon: 月度横截面排序
frequency: daily
tags: [lottery, max, ivol, cross-sectional, paper]
indicators: [in-0085]
related: [st-0008]
sources:
  - title: "Bali, Cakici & Whitelaw (2011), Maxing out: Stocks as lotteries and the cross-section of expected returns, Journal of Financial Economics 99(2): 427-446"
    url: https://doi.org/10.1016/j.jfineco.2010.08.014
    date: "2011"
  - title: "Bali-Cakici-Whitelaw NBER 工作论文 w14804 摘要页"
    url: https://www.nber.org/papers/w14804
    date: "2011"
  - title: "Bali-Cakici-Whitelaw 作者 PDF（NYU Stern，样本 1962-07–2005-12 与表1十分位均值经 PDF 提取验证）"
    url: https://pages.stern.nyu.edu/~rwhitela/papers/max%20jfe11.pdf
    date: "2011"
  - title: "Gu, Hu & Xiong (2025), Dissecting the lottery-like anomaly: Evidence from China, Accounting & Finance（A股彩票异象集中于隔夜成分，摘要级）"
    url: https://doi.org/10.1111/acfi.13354
    date: "2025"
  - title: "Ran, Huang & Xie (2021), A股特质波动率, E3S Web of Conferences 235: 03025（2001–2019，剔除危机后正相关，'无之谜'）"
    url: https://doi.org/10.1051/e3sconf/202123503025
    date: "2021"
  - title: "Zhang (2024), A股/美股特质波动率, Sustainable Development 14(11): 2649-2663（2015–2022，FM 负但分位数变号）"
    url: https://doi.org/10.12677/sd.2024.1411298
    date: "2024"
  - title: "Qu, Liu & He (2018), A股特质波动率条件符号, Emerging Markets Finance and Trade（负异常收益股负相关、正异常收益股正相关；样本未在摘要）"
    url: https://doi.org/10.1080/1540496X.2018.1468249
    date: "2018"
intended_use: 判断高 MAX（过去一月最大日收益）彩票型股票的未来收益劣势，用于横截面选股过滤与彩票偏好/IVOL 识别争议评估。
limitations: 样本美股 CRSP 1962-07–2005-12（NYSE/AMEX/NASDAQ，NYSE breakpoints）；MAX 与 IVOL 高度横截面相关，论文主张 MAX 吸收 IVOL 但存在"重新包装波动率/偏度"识别争议；摘要未给精确 t 值（表1给十分位均值，t 值未逐一转录）；无发表后衰减检验；A股 IVOL 证据矛盾（Ran 2021 正、Zhang 2024 负且分位变号、Qu 2018 条件符号），A股彩票异象集中于隔夜成分（Gu 2025），朴素 MAX 排序混入制度效应，A股移植未验证；本条 candidate，未验证，仅供参考。
created: 2026-12-04
updated: 2026-12-04
---

# MAX 彩票偏好因子（Bali-Cakici-Whitelaw 2011）

## 主张

过去一月最大日收益（MAX）高的股票未来收益显著更低：低 MAX 减高 MAX 的十分位价差超过 1%/月（原始与风险调整均成立），MAX 是负向横截面预测因子。

## 机制（为什么）

- **彩票偏好与分散化不足**：投资者偏好具有极端正收益（"中彩票"）的股票，并因分散化不足而过度持有，愿意为偏度/极端上涨支付过高价格。
- **高估→低未来收益**：彩票型需求把高 MAX 股票价格推高到基本面之上，未来收益被压缩，形成负向关系。
- **前提条件**：存在彩票型需求与套利限制；MAX 捕捉的是极端日收益而非平均波动。
- **效应（论文 PDF 验证，样本 1962-07–2005-12）**：摘要报告低减高 MAX 价差 **>1%/月**（原始与风险调整）；表1：低 MAX 平均 **1.01%/月**、高 MAX **-0.02%/月**；四因子 alpha **0.05% vs -1.13%**。对规模、B/M、动量、短期反转、流动性、偏度稳健；**纳入 MAX 后 IVOL 的负向关系反转**（论文主张 MAX 吸收 IVOL）。

## 用法

1. 用 [in-0085](../indicators/in-0085-max-lottery-factor.md) 计算 `MAX(i,t)=max_{d∈过去21交易日} R(i,d)`。
2. 判断环节：横截面选股过滤——回避高 MAX 彩票型股票；或作为负向因子纳入多因子组合。
3. 数据：复权日线收盘价算日收益即可，**日线足够**，无需日内或基本面。
4. 与 [st-0008](../strategies/st-0008-ang-low-volatility.md)（低波动）组合：MAX 与 IVOL 高度相关，须控制 IVOL 与偏度后检验 MAX 是否仍有独立预测力，避免重复计入同一波动率效应。

## 失效情形

- **MAX-IVOL 识别争议**：MAX 与特质波动率高度横截面相关。论文主张 MAX 吸收 IVOL（纳入 MAX 后 IVOL 负向关系反转），但这正是争议点——MAX 可能是波动率/偏度的重新包装，而非独立的彩票偏好因子。使用时必须同时控制 IVOL 与偏度。
- **t 值口径**：摘要只给">1%/月"价差，未给精确 t 值；表1给十分位均值与四因子 alpha。不要引用未在抓取文本中出现的 t 值。
- **无衰减证据**：本次采集未验证到 MAX 的发表后衰减研究，不要假设溢价稳定。
- **A股 IVOL 不稳定（复现警示）**：A股特质波动率证据矛盾——Ran et al (2021，2001–2019，237 个月，Carhart 滚动窗口) 剔除金融危机/股灾后得**显著正相关**，称"无 IVOL 之谜"；Zhang (2024，2015–2022) A股 FM 系数 **-0.191768 显著为负**，但分位数回归从 10% 分位 **-0.751185** 升到 90% 分位 **+0.085520**（符号随分位翻转），美股 FM -0.0008 不显著；Qu et al (2018) 负异常收益股中负相关、正异常收益股中正相关（前景理论，样本未在摘要）。**不要把"A股 IVOL 为负"当作稳定主张**。
- **A股彩票异象在隔夜**：Gu-Hu-Xiong (2025) 发现 A股彩票型异象主要由隔夜收益成分驱动（摘要级，无样本/效应量），朴素 MAX 排序可能混入 T+1/涨跌停制度效应；本条 markets=us（按论文样本），A股移植须另行验证。
