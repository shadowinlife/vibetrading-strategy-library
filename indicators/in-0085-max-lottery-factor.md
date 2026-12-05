---
id: in-0085
type: indicator
title: MAX（过去一月最大日收益，彩票偏好因子）
status: candidate
markets: [us]
asset_classes: [equity]
horizon: 月度横截面排序
frequency: daily
completeness: full_rules
tags: [lottery, max, cross-sectional, paper]
related: [st-0008, kn-0008]
formula: |
  MAX(i,t) = max_{d ∈ 过去一月} R(i,d)
  默认窗口：过去 21 个交易日的日收益最大值（论文主结果用 MAX(1)）。
  扩展：MAX(N)(i,t) = 过去一月最高 N 个日收益的均值（论文亦检验，主结果 N=1）。
  横截面用法：按 MAX 十分位分组，做多低 MAX、做空高 MAX（负向预测因子）。
data_source: |
  日线收盘价（复权一致口径）计算日收益 R(i,d) 即可，无需日内或基本面数据。
  论文样本：美股 CRSP，1962-07 至 2005-12，NYSE/AMEX/NASDAQ，NYSE breakpoints。
  A股移植需另处理涨跌停/ST/上市初期（见 limitations），本指标 markets 仅 us（按论文样本）。
computation: |
  1. 取复权日线收盘价，计算日收益 R(i,d) = P_close(i,d)/P_close(i,d-1) - 1。
  2. 对每个股票 i，在每月末（或滚动每日）取过去 21 个交易日 R 的最大值，得 MAX(i,t)。
  3. 横截面按 MAX 排序，用 NYSE breakpoints 划十分位（美股口径）。
  4. 做多最低 MAX 十分位、做空最高 MAX 十分位，市值加权（论文亦报等权），月度再平衡。
  5. 计算低减高组合的原始收益与风险调整 alpha（论文摘要：价差 >1%/月；
     表1：低 MAX 平均 1.01%/月、高 MAX -0.02%/月；四因子 alpha 0.05% vs -1.13%）。
  6. 稳健性：控制规模、B/M、动量、短期反转、流动性、偏度；并检验纳入 MAX 后 IVOL 关系是否反转。
  7. 输出 MAX 值、十分位归属、组合价差与 alpha，附窗口（默认21日）与 breakpoints 口径。
unit: MAX 为小数日收益（decimal daily return）；组合价差与 alpha 以 %/月 报告。
sources:
  - title: "Bali, Cakici & Whitelaw (2011), Maxing out: Stocks as lotteries and the cross-section of expected returns, Journal of Financial Economics 99(2): 427-446"
    url: https://doi.org/10.1016/j.jfineco.2010.08.014
    date: "2011"
  - title: "Bali-Cakici-Whitelaw NBER 工作论文 w14804 摘要页"
    url: https://www.nber.org/papers/w14804
    date: "2011"
  - title: "Bali-Cakici-Whitelaw 作者 PDF（NYU Stern，含样本区间与表1十分位均值）"
    url: https://pages.stern.nyu.edu/~rwhitela/papers/max%20jfe11.pdf
    date: "2011"
intended_use: 为 kn-0008（MAX 彩票偏好）提供可计算的横截面选股因子，识别并回避高 MAX 彩票型股票。
limitations: MAX 与 IVOL 高度横截面相关，论文主张 MAX 吸收 IVOL，但存在"重新包装的波动率/偏度效应"识别争议，须控制 IVOL 与偏度后检验独立性；摘要未给精确 t 值（表1给十分位均值，t 值在表内未逐一转录）；无发表后衰减检验；A股彩票异象集中于隔夜成分（Gu et al 2025），朴素 MAX 排序可能混入 T+1/涨跌停制度效应，A股移植未验证；本指标 candidate，仅供参考。
created: 2026-12-04
updated: 2026-12-04
---

# MAX（过去一月最大日收益，彩票偏好因子）

## 口径说明

- **定义**：`MAX(i,t) = max_{d∈过去一月} R(i,d)`，即过去一月（默认 21 个交易日）内最大的单日收益。论文主结果用 MAX(1)；亦检验 MAX(N)（最高 N 个日收益均值）。
- **方向**：MAX 是负向预测因子——高 MAX 股票未来收益更低。横截面做多低 MAX、做空高 MAX。
- **数据**：仅需复权日线收盘价算日收益，日线足够，无需日内或基本面。
- **样本与 breakpoints**：美股 CRSP 1962-07–2005-12，NYSE/AMEX/NASDAQ，NYSE breakpoints，十分位排序，市值加权（论文亦报等权）。
- **缺失处理**：上市不足窗口长度的股票跳过；停牌日不计入有效交易日。

## 计算步骤

1. 复权日线收盘价 → 日收益 `R(i,d) = P_close(i,d)/P_close(i,d-1) - 1`。
2. 每月末（或滚动每日）取过去 21 交易日 R 最大值 → `MAX(i,t)`。
3. 横截面按 MAX 排序，NYSE breakpoints 划十分位。
4. 多最低 MAX 组、空最高 MAX 组，市值加权，月度再平衡。
5. 算低减高原始价差与四因子 alpha；对照论文（摘要 >1%/月；表1 低 1.01%、高 -0.02%；alpha 0.05% vs -1.13%）。
6. 稳健性：控制规模/B/M/动量/短期反转/流动性/偏度；检验纳入 MAX 后 IVOL 负向关系是否反转。
7. 输出 MAX、十分位、价差、alpha，附窗口与 breakpoints。

## 解读注意

- **与 IVOL 共线**：MAX 与特质波动率高度相关。论文主张 MAX 吸收 IVOL（纳入 MAX 后 IVOL 负向关系反转），但这正是识别争议点——MAX 可能是波动率/偏度的重新包装。使用时必须同时控制 IVOL 与偏度，检验 MAX 是否仍有独立预测力（见 kn-0008 失效情形）。
- **t 值口径**：摘要只给">1%/月"价差，未给精确 t 值；表1给十分位均值（1.01% vs -0.02%）与四因子 alpha（0.05% vs -1.13%）。不要引用未在抓取文本中出现的 t 值。
- **A股不可照搬**：A股彩票异象集中于隔夜收益成分（Gu-Hu-Xiong 2025），且涨跌停/ST/T+1 会扭曲日收益最大值。本指标 markets=us（按论文样本），A股移植须另行验证并处理制度过滤。
- **无衰减证据**：本次采集未验证到 MAX 的发表后衰减研究；不要假设其溢价稳定。
- 本指标 status=candidate，未独立验证，仅供参考；当前数字须由量化工具取数。
