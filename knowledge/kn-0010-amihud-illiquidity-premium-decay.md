---
id: kn-0010
type: knowledge
title: Amihud 非流动性溢价与衰减（Amihud 2002/2019）
status: candidate
markets: [us]
asset_classes: [equity]
horizon: 年度再平衡，信号可日度滚动
frequency: daily
tags: [illiquidity, amihud, decay, cross-sectional, paper]
indicators: [in-0087]
related: [kn-0008]
sources:
  - title: "Amihud (2019), Illiquidity and stock returns: A revisit, Critical Finance Review 8(1-2): 203-221"
    url: https://doi.org/10.1561/104.00000073
    date: "2019"
  - title: "Amihud (2019) 出版商 PDF（ILLIQ 公式、IML 3×5 构造、期I/期II 数字经 PDF 提取验证）"
    url: https://cfr.ivo-welch.org/published/papers/amihud2019illiquidity.pdf
    date: "2019"
  - title: "Drienko, Smith & von Reibnitz (2019), 复现/批评, Critical Finance Review 8: 127-171（样本外失去显著性与单调性，分母驱动）"
    url: https://doi.org/10.1561/104.00000052
    date: "2019"
intended_use: 判断非流动性（ILLIQ）溢价及其发表后衰减，用于横截面选股、流动性风险警示与因子衰减评估。
limitations: 样本美股 NYSE/AMEX 1964–1997（期I）与 1998–2017（期II），原始 2002 样本 1964–1996；发表后衰减显著（Drienko 2019 样本外失去显著性/单调性、分母驱动；Harris & Amato 2019 近期更弱、不优于简单度量；Amihud 2019 自身期II 更低）；ILLIQ 与规模/波动共线；须做 1/DVOL 安慰剂对照；本条 candidate，未验证，仅供参考。
created: 2026-12-04
updated: 2026-12-04
---

# Amihud 非流动性溢价与衰减（Amihud 2002/2019）

## 主张

非流动性（ILLIQ）高的股票获得更高预期收益（非流动性溢价），但该溢价在原始论文发表后显著衰减——是本批因子中衰减证据最充分的案例。

## 机制（为什么）

- **非流动性溢价**：投资者要求对持有不流动资产的补偿；预期市场非流动性正向预测事前收益，未预期非流动性负向影响当期收益。
- **flight to liquidity**：市场压力期资金涌向流动资产，不流动资产被抛售，溢价与流动性风险时变。
- **规模敏感**：小盘/低流动性股对非流动性冲击更敏感。
- **公式**：`ILLIQ(i,y) = (1/D) Σ_{d} |R(i,d)| / DVOL(i,d)`，`DVOL=P×V`（美元成交额），对一年取均值；常 ×10^6 便于阅读（缩放选择）。IML 为 3×5 波动率/非流动性排序下高 ILLIQ 五分位减低五分位（跨波动率三分位平均）。
- **效应（Amihud 2019 PDF 验证）**：期I（1964–1997）IML 均值 **0.635%/月 t=4.47**；期II（1998–2017）**0.430%/月 t=2.14**。风险调整 alpha 两期均正且显著，但期II 更低。

## 用法

1. 用 [in-0087](../indicators/in-0087-amihud-illiquidity.md) 计算 ILLIQ 与 IML 因子。
2. 判断环节：横截面选股（非流动性溢价）与流动性风险警示；同时作为因子衰减的警示案例。
3. 数据：日线收盘价 + 成交量（或成交额），**日线足够**，无需日内或基本面。
4. 与 [kn-0008](kn-0008-max-lottery-preference.md)（MAX/IVOL）组合：控制规模与波动后检验 ILLIQ 独立性；**必做安慰剂**——并行计算"仅分母"版本 `mean(1/DVOL)`，若结果相近说明溢价主要由成交额/规模驱动而非价格冲击分子。

## 失效情形

- **最强衰减案例**：Drienko, Smith & von Reibnitz (2019, Critical Finance Review 8:127-171) 样本内复现，但**样本外显著性与单调性 largely 消失**，发表后存在变点，且**分母（美元成交额）驱动结果**。Harris & Amato (2019, Critical Finance Review 8:173-202) 用相同方法在近期数据上发现关系**弱得多**，ILLIQ **不优于更简单的度量**。Amihud (2019) 自身也发现期II IML 更低（0.430% vs 0.635%，t 从 4.47 降到 2.14）。
- **分母驱动争议**：因为溢价可能主要来自 1/DVOL（成交额/规模代理）而非 |R| 分子，必须做仅分母安慰剂对照；若两者相近，ILLIQ 的"价格冲击"解释不成立。
- **子区间敏感**：不要只用全样本均值；须分期I/期II（或发表前/后）报告，近期溢价显著更低。
- **共线**：ILLIQ 与小盘、低波动高度相关，IML 已用波动率三分位控制，但仍须控制规模后检验独立性。
- **市场限制**：样本为美股 NYSE/AMEX；A股流动性结构（涨跌停/换手率）不同，移植未验证。
