---
id: kn-0011
type: knowledge
title: A股涨停触及效应（Zeng et al 2024 / Chen et al 2019）
status: candidate
markets: [ashare]
asset_classes: [equity]
horizon: 事件后短期（至第2日）与长期（120日）两期限
frequency: daily
tags: [limit-up, ashare, overreaction, lottery, paper]
indicators: [in-0088]
related: [kn-0006, kn-0008, st-0018]
sources:
  - title: "Chen, Gao, He, Jiang & Xiong (2019), Daily price limits and destructive market behavior, Journal of Econometrics 208(1): 249-264"
    url: https://doi.org/10.1016/j.jeconom.2018.09.014
    date: "2019"
  - title: "Chen et al NBER 工作论文 w24014 摘要页（机制；样本 2012–2015 与事件收益数字经 NBER PDF 提取验证）"
    url: https://www.nber.org/papers/w24014
    date: "2019"
  - title: "Zeng, Wang & Tang (2024), Price limits hitting effect and cross-sectional stock returns: Evidence from China, Finance Research Letters 60: 104803（摘要级：公式/样本/效应量未验证）"
    url: https://doi.org/10.1016/j.frl.2023.104803
    date: "2024"
  - title: "Zeng et al RePEc 摘要页（已抓取，仅方向与异质性；ScienceDirect 直接抓取被阻）"
    url: https://ideas.repec.org/a/eee/finlet/v60y2024ics1544612323011753.html
    date: "2024"
  - title: "Hu (2026), Upper price limit, lottery preference, and cross-section of stock returns: evidence from the Chinese stock market, Applied Economics Letters（摘要级：UPL 频率负向预测，控制 MAX/IVOL/偏度）"
    url: https://doi.org/10.1080/13504851.2026.2613078
    date: "2026"
intended_use: 判断 A股频繁触及涨停股票的未来收益劣势与涨停事件的期限结构（短期延续/长期反转），用于过度反应识别与打板风险评估。
limitations: Zeng et al (2024) 摘要未给精确公式/样本/效应量，全文付费墙且 ScienceDirect 直接抓取被阻，仅方向（频繁涨停→更低未来收益）与异质性（微盘/成长/国企/牛市更强）已验证；Hu (2026) 同样摘要级；Chen et al (2019) 样本/事件数字经 NBER 工作论文 PDF 验证，出版版本可能略有差异；涨停效应含短期延续与长期反转两期限，非稳定横截面因子；账户级机制需非公开数据；in-0088 频率式为操作化非论文原式；本条 candidate，未验证，仅供参考。
created: 2026-12-04
updated: 2026-12-04
---

# A股涨停触及效应（Zeng et al 2024 / Chen et al 2019）

## 主张

A股频繁触及涨停的股票未来收益显著更低（横截面负向，过度反应），且涨停事件后呈"短期延续 + 长期反转"的期限结构——不是简单的"买入涨停并持有"因子。

## 机制（为什么）

- **过度反应/破坏性市场行为**：涨跌停制度可诱发 destructive market behavior——大投资者把价格推到涨停，次日卖出获利；价格过度反应后长期反转。
- **横截面负向（Zeng et al 2024，摘要级）**：频繁触及涨停的股票产生显著更低的未来收益（控制常见因子后仍成立），在**微盘、成长、国企、牛市**中更强；作者归因于行为误定价/过度反应交易。**摘要未给精确公式、样本区间与效应量**，全文付费墙。
- **事件期限结构（Chen et al 2019，NBER PDF 验证）**：深交所全部 A 股 **2012–2015**，**21,005 次涨停收盘**、13,569 次跌停；涨停后价格继续上行，**至第2日累计 +2.59%**，随后 **120 日累计异常收益 -1.21%**；大投资者涨停日买入、次日卖出，其净买入预测更强的长期反转；ST 股 5% 涨停提供因果验证（放大效应）。
- **彩票代理（Hu 2026，摘要级）**：涨停触及（UPL）频率作为 A股特有彩票偏好代理，高 UPL 跑输低 UPL，控制偏度/IVOL/MAX/前景理论价值后仍有预测力，不被 salience/时序排序吸收；公式/样本/效应量未在摘要。
- **前提条件**：涨跌停制度与 T+1 存在；短期延续与长期反转须分期限看待。

## 用法

1. 用 [in-0088](../indicators/in-0088-limit-up-hit-frequency.md) 计算涨停触及频率（基于 Chen et al 已验证事件识别的操作化，默认过去 20 日；**非 Zeng/Hu 论文原式**，须标注）。
2. 判断环节：回避频繁涨停的过度反应股；打板/追涨风险评估——区分事件后短期（至第2日）延续与长期（120日）反转。
3. 数据：日线收盘 + ST 标识 + 涨跌停比例规则即可识别事件，**日线足够**；异质性检验需市值/基本面/产权/行情状态；投资者分组机制需账户级数据（非公开，日线不可验证）。
4. 与 [kn-0006](kn-0006-ashare-overnight-discount-t1.md)（A股隔夜/T+1）、[kn-0008](kn-0008-max-lottery-preference.md)（MAX 彩票）组合：涨停触及与隔夜折价、彩票偏好同属 A股制度/行为异象，须控制 MAX/IVOL 后检验 UPL 独立性。

## 失效情形

- **公式/样本未验证（Zeng/Hu）**：Zeng et al (2024) 与 Hu (2026) 的精确度量、样本、效应量不在摘要，全文付费墙、ScienceDirect 直接抓取被阻。仅方向与异质性为摘要级已验证；**不得把 in-0088 的操作化频率式声称为论文原式**。
- **两期限混淆**：Chen et al 短期延续（+2.59% 至第2日）与长期反转（120日 -1.21%）方向相反；朴素"买入涨停并持有"会把两者混为一谈，持有期选择决定盈亏方向。
- **非稳定横截面因子**：Chen et al 是事件时间研究，不是稳定的横截面打分因子；Zeng 的横截面负向关系需全文验证后才能编码。
- **机制依赖非公开数据**：大投资者涨停日买/次日卖需账户级交易数据，日线只能做事件/频率研究，不能验证投资者分组机制。
- **制度过滤**：涨跌停比例随板块/ST 状态变化（主板10%、ST 5%、创业板/科创板20% 等），T+1 与涨停次日不可成交约束必须纳入回测；出版版本数字可能与 NBER 工作论文略有差异。
