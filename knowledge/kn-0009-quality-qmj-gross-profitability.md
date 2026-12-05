---
id: kn-0009
type: knowledge
title: 质量因子 QMJ 与毛盈利（Asness-Frazzini-Pedersen 2019 / Novy-Marx 2013）
status: candidate
markets: [us]
asset_classes: [equity]
horizon: 月度/年度再平衡（基本面驱动）
frequency: daily
tags: [quality, profitability, qmj, fundamentals, paper]
indicators: [in-0086]
related: [kn-0003]
sources:
  - title: "Asness, Frazzini & Pedersen (2019), Quality minus junk, Review of Accounting Studies 24(1): 34-112"
    url: https://doi.org/10.1007/s11142-018-9470-2
    date: "2019"
  - title: "Asness-Frazzini-Pedersen Springer 开放获取页（QMJ 公式、样本 1957–2016/1989–2016 与效应经页面/全文验证）"
    url: https://link.springer.com/article/10.1007/s11142-018-9470-2
    date: "2019"
  - title: "Novy-Marx (2013), The other side of value: The gross profitability premium, Journal of Financial Economics 108(1): 1-28"
    url: https://doi.org/10.1016/j.jfineco.2013.01.003
    date: "2013"
  - title: "Novy-Marx NBER 工作论文 w15940 摘要页"
    url: https://www.nber.org/papers/w15940
    date: "2013"
  - title: "Novy-Marx 作者 PDF（Rochester，GP/A 公式、样本 1963-07–2010-12 与表2价差/alpha 经 PDF 验证）"
    url: https://mysimon.rochester.edu/novy-marx/research/OSoV.pdf
    date: "2013"
intended_use: 判断高质量（盈利+成长+安全）与高毛盈利股票的风险调整收益优势，用于质量选股、价值对冲与基本面因子构建。
limitations: 需 Compustat 基本面（REVT/COGS/AT 等）+ 价格/因子收益，纯日线不可算；QMJ 样本美 1957–2016、24 发达市场 1989–2016，GP/A 样本美 1963-07–2010-12（剔除金融 SIC 6）；QMJ 对 HML 负载为负（不是价值），复合与盈利/低beta/低杠杆重叠，结果依赖 z-score 构造；GP/A 纳入金融股原始价差降至 0.25%/月 t=1.82；1970s 中期–1980s 初与 2000s 中期表现差；会计前视偏差须处理；无发表后衰减检验；本条 candidate，未验证，仅供参考。
created: 2026-12-04
updated: 2026-12-04
---

# 质量因子 QMJ 与毛盈利（Asness-Frazzini-Pedersen 2019 / Novy-Marx 2013）

## 主张

高质量（盈利+成长+安全）股票相对低质量（junk）股票获得显著风险调整收益；毛盈利/总资产（GP/A）高的股票未来收益更高——质量/盈利是独立于价值的正向横截面因子。

## 机制（为什么）

- **QMJ（质量减垃圾）**：质量特征本应获得更高定价，但价格未充分反映 → 高质量股获得风险调整收益；存在 flight to quality，分析师目标价与盈利预测有系统性质量相关误差。
  - 公式：`Quality = z(Profitability + Growth + Safety)`；`Profitability = z(z_GPOA+z_ROE+z_ROA+z_CFOA+z_GMAR+z_ACC)`；`Growth` 为 5 年残差每股盈利增长；`Safety = z(z_BAB+z_LEV+z_O+z_Z+z_EVOL)`；`QMJ = 0.5(Small Quality+Big Quality) - 0.5(Small Junk+Big Junk)`。成分含 `GPOA=(REVT-COGS)/AT`、`ACC=-(ΔWC-DP)/AT`、`WC=ACT-LCT-CHE+DLC+TXP`；z 为横截面排名标准化。
  - 效应（Springer 页面/全文验证）：高减低质量十分位价差 **42 与 52bp/月**（随样本），t=2.56 与 2.49；QMJ 四因子 alpha **60bp/月 t=9.95（美）**、**61bp/月 t=8.07（全球）**；23/24 国为正，18/24 显著。样本美 **1957–2016**、24 发达市场 **1989–2016**。
- **GP/A（毛盈利，Novy-Marx 2013）**：盈利企业是"好的成长"——更少困境、更长现金流久期、更低经营杠杆；盈利与 B/M 负相关，因此对冲价值。
  - 公式：`GP/A = (REVT - COGS) / AT`；五分位（NYSE breakpoints）、市值加权、6 月末再平衡，多高/空低。
  - 效应（作者 PDF 验证）：高减低 **0.31%/月 t=2.49**；FF3 alpha **0.52%/月 t=4.49**。样本美 **1963-07–2010-12**，剔除金融（SIC 6）。纳入金融股原始价差降至 0.25%/月 t=1.82（FF3 alpha 反升 0.61%/月 t=5.62，脚注）；大盘股价差 26bp/月 t=1.88。
- **前提条件**：基本面数据 point-in-time 可得；质量/盈利定价未被充分反映。

## 用法

1. 用 [in-0086](../indicators/in-0086-gross-profitability-to-assets.md) 计算单一 GP/A 因子；QMJ 为复合 z-score（盈利+成长+安全），需基本面 + 因子收益自行构建。
2. 判断环节：质量选股与价值对冲——高 GP/A/高质量股可作为价值（低 B/M）的对冲腿（QMJ 对 HML 负载为负）。
3. 数据：日线/月度价格 + Compustat 年度/季度基本面（REVT、COGS、AT、IB、BE、WC 等）；**纯日线不可算**，必须财报。会计数据须 point-in-time 避免前视。
4. 与 [kn-0003](kn-0003-valuation-percentile-mean-reversion.md)（估值分位均值回归）组合：质量/盈利与价值负相关，二者并列可分散单一风格风险；结论冲突时显式呈现。

## 失效情形

- **不是价值因子**：QMJ 对 HML 负载为负，GP/A 与 B/M 负相关；不要把质量当作价值的同义词。
- **复合构造敏感**：QMJ 是盈利/成长/安全的复合 z-score，与盈利、低 beta、低杠杆因子重叠，结果依赖 z-score 与成分构造选择；应保留成分以便检验效应由哪一维驱动。
- **金融股口径**：GP/A 主口径剔除金融股；纳入金融股削弱原始价差（0.25%/月 t=1.82），报告须注明口径。
- **周期回撤**：GP/A 在 1970s 中期–1980s 初、2000s 中期表现差；长期价差为正不代表每个子区间都赚。
- **会计前视偏差**：用未来财报回填历史会虚增 alpha；必须 point-in-time。
- **无衰减证据**：本次采集未验证到 QMJ/GP/A 的发表后衰减研究。
