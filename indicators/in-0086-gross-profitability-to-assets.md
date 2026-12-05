---
id: in-0086
type: indicator
title: GP/A（毛盈利/总资产，Gross Profitability-to-Assets）
status: candidate
markets: [us]
asset_classes: [equity]
horizon: 年度再平衡（6月末），信号随财报更新
frequency: daily
completeness: full_rules
tags: [quality, profitability, fundamentals, paper]
related: [kn-0003, kn-0009]
formula: |
  GP/A(i,t) = (REVT(i,t) - COGS(i,t)) / AT(i,t)
  其中 REVT = 总收入（Compustat 年度），COGS = 销货成本，AT = 总资产。
  横截面用法：按 GP/A 五分位分组（NYSE breakpoints），市值加权，
  做多高 GP/A、做空低 GP/A；论文于每年 6 月末再平衡。
data_source: |
  年度/季度 Compustat 基本面字段：REVT（总收入）、COGS（销货成本）、AT（总资产）。
  配合月度/日度价格做组合收益。纯日线 OHLCV 不足以计算本指标，必须财报数据。
  论文样本：美股 CRSP/Compustat，1963-07 至 2010-12，剔除金融企业（SIC 6）。
  会计数据须 point-in-time（按实际可得时点），避免前视偏差。
computation: |
  1. 取最新可得年报（point-in-time，按公告/可得时点而非报告期末对齐），读 REVT、COGS、AT。
  2. 计算 GP/A = (REVT - COGS) / AT；AT<=0 或缺失的样本剔除。
  3. 剔除金融企业（SIC 6）——论文主口径；纳入金融股会削弱原始价差（见 limitations）。
  4. 横截面按 GP/A 排序，NYSE breakpoints 划五分位，市值加权。
  5. 每年 6 月末再平衡（论文口径）；做多最高 GP/A 五分位、做空最低。
  6. 计算高减低原始价差与 Fama-French 三因子 alpha
     （论文：价差 0.31%/月 t=2.49；FF3 alpha 0.52%/月 t=4.49）。
  7. 输出 GP/A 值、五分位归属、价差与 alpha，附财报时点与再平衡日期。
unit: GP/A 为比率（ratio，无量纲）；组合价差与 alpha 以 %/月 报告。
sources:
  - title: "Novy-Marx (2013), The other side of value: The gross profitability premium, Journal of Financial Economics 108(1): 1-28"
    url: https://doi.org/10.1016/j.jfineco.2013.01.003
    date: "2013"
  - title: "Novy-Marx NBER 工作论文 w15940 摘要页"
    url: https://www.nber.org/papers/w15940
    date: "2013"
  - title: "Novy-Marx 作者 PDF（Rochester，含 GP/A 公式、样本与表2价差/alpha）"
    url: https://mysimon.rochester.edu/novy-marx/research/OSoV.pdf
    date: "2013"
intended_use: 为 kn-0009（质量因子 QMJ 与毛盈利）提供单一可计算的质量/盈利因子，用于质量选股与价值对冲。
limitations: 需 Compustat 基本面，纯日线不可算；主口径剔除金融股（SIC 6），纳入金融股原始价差降至 0.25%/月 t=1.82（FF3 alpha 反升至 0.61%/月 t=5.62，论文脚注）；会计数据时点/前视偏差须严格处理；1970s 中期–1980s 初与 2000s 中期表现差；大盘股价差仅 26bp/月 t=1.88；无发表后衰减检验；本指标 candidate，仅供参考。
created: 2026-12-04
updated: 2026-12-04
---

# GP/A（毛盈利/总资产，Gross Profitability-to-Assets）

## 口径说明

- **定义**：`GP/A = (REVT - COGS) / AT`，毛盈利（总收入减销货成本）除以总资产。Novy-Marx (2013) 的"价值的另一面"。
- **数据硬约束**：必须年度/季度 Compustat 基本面（REVT、COGS、AT）。日线价格只能做组合收益，不能单独算出 GP/A。本指标虽 frequency=daily（信号每日可得），但基本面按年/季更新，论文 6 月末年度再平衡。
- **样本与剔除**：美股 1963-07–2010-12，CRSP/Compustat，剔除金融企业（SIC 6）。纳入金融股会改变结果（见解读注意）。
- **point-in-time**：会计数据须按实际可得时点对齐，避免用未来财报回填历史造成前视偏差。
- **缺失处理**：AT<=0 或 REVT/COGS 缺失的样本剔除。

## 计算步骤

1. 取最新可得年报（point-in-time），读 REVT、COGS、AT。
2. `GP/A = (REVT - COGS) / AT`。
3. 剔除金融股（SIC 6，论文主口径）。
4. 横截面按 GP/A 排序，NYSE breakpoints 五分位，市值加权。
5. 每年 6 月末再平衡；多最高 GP/A 组、空最低组。
6. 算高减低原始价差与 FF3 alpha（论文 0.31%/月 t=2.49；alpha 0.52%/月 t=4.49）。
7. 输出 GP/A、五分位、价差、alpha，附财报时点与再平衡日。

## 解读注意

- **不是价值因子**：GP/A 与 B/M 负相关，盈利企业是"好的成长"，可对冲价值（见 kn-0009 机制）。QMJ 复合质量对 HML 负载为负，同理不是价值。
- **金融股口径敏感**：主口径剔除金融股。纳入金融股原始价差降至 0.25%/月（t=1.82），但 FF3 alpha 升至 0.61%/月（t=5.62，论文脚注）。报告时须注明是否含金融股。
- **周期回撤**：1970s 中期–1980s 初、2000s 中期盈利因子表现差；长期价差为正不代表每个子区间都赚。大盘股价差仅 26bp/月（t=1.88），规模敏感。
- **前视偏差**：会计数据时点处理不当会虚增 alpha；必须 point-in-time。
- **与 QMJ 的关系**：GP/A 是 QMJ 盈利成分（GPOA）的核心单一公式；QMJ 还含成长与安全复合 z-score（见 kn-0009），本指标只覆盖 GP/A 单一因子。
- 本指标 status=candidate，未独立验证，仅供参考；当前数字须由量化工具取数。
