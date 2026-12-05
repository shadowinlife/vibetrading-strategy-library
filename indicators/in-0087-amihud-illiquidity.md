---
id: in-0087
type: indicator
title: ILLIQ（Amihud 非流动性指标）
status: candidate
markets: [us]
asset_classes: [equity]
horizon: 年度再平衡，信号可日度滚动
frequency: daily
completeness: full_rules
tags: [illiquidity, amihud, cross-sectional, decay, paper]
related: [st-0008, kn-0010]
formula: |
  ILLIQ(i,y) = (1 / D(i,y)) · Σ_{d=1..D(i,y)} |R(i,d)| / DVOL(i,d)
  其中 DVOL(i,d) = P(i,d) × V(i,d) 为美元成交额（价格×成交量），
  R(i,d) 为日收益，D(i,y) 为当年有效交易天数。
  常乘以 10^6 便于阅读（缩放选择，非论文定义）。
  IML 组合：3×5 波动率/非流动性排序，做多高 ILLIQ 五分位、做空低 ILLIQ 五分位，
  跨三个波动率三分位取平均（illiquid-minus-liquid）。
data_source: |
  日线收盘价 + 成交量（或直接美元成交额）。日线 OHLCV 足够，无需日内或基本面。
  论文样本：美股 NYSE/AMEX，1964–1997（期I，原始样本）与 1998–2017（期II）；
  原始 Amihud (2002) 样本 1964–1996。
computation: |
  1. 取复权日线收盘价 P 与成交量 V，计算日收益 R(i,d) 与美元成交额 DVOL(i,d)=P×V。
  2. 对每个股票，取过去 12 个月（一年，默认）日度 |R|/DVOL 的均值，得 ILLIQ(i,y)。
     DVOL=0 的日跳过；有效天数 D 为窗口内非零成交额天数。
  3. 可选缩放：ILLIQ × 10^6（仅为可读性，须标注）。
  4. 年度再平衡：先按波动率（SD）分三组，每组内按 ILLIQ 分五分位，共 3×5=15 组合。
  5. IML = 三个高 ILLIQ 五分位组合的平均收益 - 三个低 ILLIQ 五分位组合的平均收益。
  6. 对照论文：期I（1964–1997）IML 均值 0.635%/月 t=4.47；期II（1998–2017）0.430%/月 t=2.14。
  7. 安慰剂对照：同时计算"仅分母"版本 mean(1/DVOL)，检验结果是否由分母驱动（见 limitations）。
  8. 输出 ILLIQ 值、IML 价差、子区间（期I/期II）对照与安慰剂结果。
unit: "|R|/美元成交额（absolute return per dollar volume）；缩放后 ×10^6；IML 价差以 %/月 报告。"
sources:
  - title: "Amihud (2019), Illiquidity and stock returns: A revisit, Critical Finance Review 8(1-2): 203-221"
    url: https://doi.org/10.1561/104.00000073
    date: "2019"
  - title: "Amihud (2019) 出版商 PDF（含 ILLIQ 公式、IML 构造与期I/期II 数字）"
    url: https://cfr.ivo-welch.org/published/papers/amihud2019illiquidity.pdf
    date: "2019"
  - title: "Drienko, Smith & von Reibnitz (2019), 复现/批评, Critical Finance Review 8: 127-171"
    url: https://doi.org/10.1561/104.00000052
    date: "2019"
intended_use: 为 kn-0010（Amihud 非流动性溢价与衰减）提供可计算的非流动性度量与 IML 因子，用于横截面选股与流动性风险警示。
limitations: 发表后衰减显著——Drienko et al (2019) 样本内复现但样本外显著性与单调性 largely 消失，发表后存在变点，分母（美元成交额）驱动结果；Harris & Amato (2019, Critical Finance Review 8:173-202) 近期数据关系更弱、ILLIQ 不优于更简单度量；Amihud (2019) 自身期II IML 更低（0.430% vs 0.635%）；建议做 1/DVOL 安慰剂对照；本指标 candidate，仅供参考。
created: 2026-12-04
updated: 2026-12-04
---

# ILLIQ（Amihud 非流动性指标）

## 口径说明

- **定义**：`ILLIQ(i,y) = (1/D) Σ |R(i,d)| / DVOL(i,d)`，日绝对收益除以当日美元成交额，再对一年取均值。DVOL = 价格 × 成交量。衡量"单位成交额引起的价格冲击"，值越大越不流动。
- **缩放**：常乘 10^6 便于阅读，这是缩放选择而非论文定义，须标注。
- **数据**：日线收盘 + 成交量（或成交额）即可，日线足够。
- **IML 构造**：3×5 波动率/非流动性排序——先按波动率（SD）分三组，每组内按 ILLIQ 分五分位；IML = 高 ILLIQ 五分位（跨三个波动率组）平均收益 - 低 ILLIQ 五分位平均收益。
- **样本**：美股 NYSE/AMEX，期I 1964–1997、期II 1998–2017；原始 2002 样本 1964–1996。
- **缺失**：DVOL=0 日跳过；D 为窗口内有效（非零成交额）天数。

## 计算步骤

1. 复权日线 P、V → 日收益 R、美元成交额 DVOL=P×V。
2. 过去 12 个月（默认一年）`mean(|R|/DVOL)` → ILLIQ；可选 ×10^6。
3. 年度再平衡：按 SD 分三组，组内按 ILLIQ 分五分位（3×5=15 组合）。
4. IML = 三个高 ILLIQ 五分位平均 - 三个低 ILLIQ 五分位平均。
5. 对照论文期I 0.635%/月（t=4.47）、期II 0.430%/月（t=2.14）。
6. 安慰剂：同时算 `mean(1/DVOL)`（仅分母），检验结果是否由分母驱动。
7. 输出 ILLIQ、IML、子区间对照、安慰剂结果。

## 解读注意

- **最强衰减案例**：本批因子中衰减证据最充分。Drienko-Smith-von Reibnitz (2019) 样本内复现，但样本外显著性与单调性 largely 消失，发表后存在变点，且分母（美元成交额）驱动结果。Harris & Amato (2019) 发现近期数据关系更弱，ILLIQ 不优于更简单度量。Amihud (2019) 自身也承认期II 溢价更低（0.430% vs 0.635%，t 从 4.47 降到 2.14）。
- **必做安慰剂**：因为分母驱动争议，使用时应并行计算"仅分母"版本 `mean(1/DVOL)`，若两者结果相近，说明溢价主要来自成交额/规模而非价格冲击分子（见 kn-0010 失效情形）。
- **子区间敏感**：不要只用全样本均值；须分期I/期II（或发表前/后）报告，近期溢价显著更低。
- **与规模/波动共线**：ILLIQ 与小盘、低流动性高度相关，IML 已用波动率三分位控制，但仍须控制规模后检验独立性。
- 本指标 status=candidate，未独立验证，仅供参考；当前数字须由量化工具取数。
