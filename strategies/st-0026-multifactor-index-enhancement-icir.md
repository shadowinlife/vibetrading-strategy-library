---
id: st-0026
type: strategy
title: "多因子指数增强：21 因子中性化 + 对称正交化 + ICIR 加权（HS300 月度分层抽样）"
status: candidate
markets: [ashare]
asset_classes: [equity]
horizon: 月度持有（每月最后交易日再平衡）
frequency: monthly
completeness: full_rules
tags: [factor-combo, cross-sectional, index-enhancement, community]
related: [st-0025, st-0002]
sources:
  - title: "JoinQuant 社区帖：多因子指数增强的思路（原文地区受限仅返回应用壳，标题经 QuantsPlaybook README 核对；日期不可得，以镜像 notebook 最后提交日 2021-09-24 为准）"
    url: https://www.joinquant.com/view/community/detail/8c60c343407d41b09def615c52c8693d
    date: 2021-09-24
  - title: "hugo2046/QuantsPlaybook README L120（原帖标题与链接核对来源，commit 3f83a77）"
    url: https://github.com/hugo2046/QuantsPlaybook/blob/3f83a77f4c7996ed8185b8979a42c4372c1d811f/README.md#L120
    date: 2021-09-24
  - title: "规则验证来源：QuantsPlaybook 镜像 notebook《基于自适应风险控制的指数增强策略》（完整研究代码，最后提交 2021-09-24，仓库 6967 星）"
    url: https://github.com/hugo2046/QuantsPlaybook/blob/3f83a77f4c7996ed8185b8979a42c4372c1d811f/B-因子构建类/多因子指数增强/py/基于自适应风险控制的指数增强策略.ipynb
    date: 2021-09-24
entry_rules: |
  每月最后交易日，在 HS300 成分股内（剔除 ST、上市不足 1 年、选股日停牌/不可交易）计算 21 个因子
  （规模/价值/技术/成长/盈利/流动性/波动七类）；按固定顺序预处理：行业中位数填充 → MAD 缩尾
  （median ± 3×1.4826×MAD）→ z-score → 行业+市值 OLS 中性化取残差（再缩尾/标准化）→
  对称正交化（Löwdin）；按滚动 12 个月 ICIR 加权合成 SCORE；分层抽样版在 34 个申万一级行业 ×
  3 个等市值分组（至多 102 个单元格）内各取 SCORE 最高者买入；备选 SLSQP 线性优化版。
exit_rules: |
  每月最后交易日整体再平衡，卖出不在新名单中的持仓；无月内止损/止盈；
  优化版无可行解时回退迭代权重（作者自述"大部分日期没有计算得到最优解"）。
position_sizing: |
  分层抽样版：每单元格入选股票按该单元格的基准权重加权，归一化至和为 1；
  优化版：最大化 rᵀw，约束风格/行业暴露在基准 ±5% 内、单票主动权重 0–5%、0≤w≤1.5、Σw=1
  （scipy.optimize.minimize，method='SLSQP'）。
signal_definition: |
  IC = 月度截面 Rank IC（Spearman，因子值 vs 下期收益）；
  IR_i = rolling_mean(|IC_i|, 12) / rolling_std(|IC_i|, 12)；w_i = IR_i / ΣIR；SCORE = Σ w_i·f_i；
  权重每月滚动重估。注意：|IC| 丢弃因子方向，使用前须按滚动 IC 均值符号对因子预先定号（见风险）。
intended_use: A 股 HS300 指数增强的月度多因子组合框架参考：因子预处理（缩尾/标准化/中性化/正交化）+ ICIR 动态加权 + 分层抽样或约束优化构建相对基准的超额组合；用于因子组合方法论研究，不是即用产品。
limitations: |
  candidate 未验证，仅供参考。JoinQuant 原帖地区受限（HTTP 200 仅返回"加载中"应用壳，阅读器代理
  返回"当前地区暂不支持访问"），全部规则来自 hugo2046/QuantsPlaybook 镜像 notebook（最后提交
  2021-09-24），原帖正文未直接核对；|IC| 加权丢弃因子方向，未预先定号时合成分可能经济含义错误；
  作者自述优化版大部分日期无可行解、回退迭代权重；源文行业数 34（分层节）与 32（优化节）不一致；
  回测 2014-01-01→2020-09-30 单一窗口、再平衡日收盘价成交、无显式滑点/冲击模型；
  依赖 JoinQuant jqdata/jqfactor 与重型基本面数据（市值/账面权益/TTM 财务/换手/Fama-French 三因子），
  仅价格数据无法复现。
created: 2026-12-04
updated: 2026-12-04
---

# 多因子指数增强：21 因子中性化 + 对称正交化 + ICIR 加权（HS300 月度分层抽样）

本条目规则全部来自 hugo2046/QuantsPlaybook 对 JoinQuant 原帖《多因子指数增强的思路》的完整复现 notebook（commit `3f83a77`，最后提交 2021-09-24）。**验证 caveat：JoinQuant 原帖在中国大陆以外地区被屏蔽（URL 返回应用壳），标题经镜像仓 README 核对，正文未直接读取。** status=candidate（未验证，仅供参考）。

## 规则详述

**股票池与回测窗口**：HS300 成分股；剔除 ST、上市不足 1 年、选股日停牌/不可交易。回测 2014-01-01→2020-09-30；因子历史自 2010 起。

**21 个因子**（镜像 notebook cell 2 源表）：

| 类别 | 因子 | 定义 |
|---|---|---|
| 规模 | `natural_log_of_market_cap` | ln(总市值) |
| 价值 | `book_to_price_ratio` | 账面权益 / 总市值 |
| 价值 | `EPTTM` | TTM 归母净利润 / 总市值 |
| 价值 | `SPTTM` | TTM 营业收入 / 总市值 |
| 技术 | `ROC20` | 20 日价格变化 |
| 技术 | `ROC60` | 60 日价格变化 |
| 成长 | `net_profit_growth_rate` | TTM 净利润 / 上年同期 TTM − 1 |
| 成长 | `operating_revenue_growth_rate` | TTM 营收 / 上年同期 TTM − 1 |
| 成长 | `total_profit_growth_rate` | TTM 利润总额 / 上年同期 TTM − 1 |
| 成长 | `SUE` | (实际季度净利润 − 预期) / std(预期)；带漂移的季节随机游走预期 |
| 成长 | `SUR` | 同 SUE，用营业收入 |
| 盈利 | `roe_ttm` | 季度净利润 ×2 / 平均归母权益 |
| 盈利 | `roa_ttm` | 季度 EBIT ×2 / 平均总资产 |
| 盈利 | `DELTAROE` | 当季 ROE − 去年同季 ROE |
| 盈利 | `DELTAROA` | 当季 ROA − 去年同季 ROA |
| 流动性 | `ILLIQ` | mean(\|20 日收益\| / 成交额) |
| 流动性 | `VOL20` | 20 日平均换手率 |
| 流动性 | `VOL60` | 60 日平均换手率 |
| 波动 | `IVR` | 1 − 20 日 Fama-French 三因子回归 R² |
| 波动 | `ATR1M` | 20 日平均真实波幅 |
| 波动 | `ATR3M` | 60 日平均真实波幅 |

**预处理（精确顺序）**：

1. 剔除行业缺失行；因子 NaN 先填**行业中位数**，再填 0。
2. **MAD 缩尾**：`MAD = median(|f − median(f)|)`；截断到 `median ± 3×1.4826×MAD`（原文描述 3–3.5 倍插值，代码用 `clip`，复现以 clip 为准）。
3. **Z-score**：`(f − mean)/std`。
4. **行业 + 市值中性化**：OLS `f_i = β_MV·ln(MV_i) + Σ β_ind·X_ij + ε`，取残差 ε，再缩尾/z-score。
5. **对称正交化（Löwdin）**：`M = FᵀF`；特征分解 `M = UΛUᵀ`；`S = U·diag(Λ^-1/2)·Uᵀ`；`F ← F·S`（notebook cell 23）。

**因子合成——ICIR 加权**：

- 每月计算各因子对下期收益的截面 **Rank IC**（Spearman）。
- `IR = rolling_mean(|IC|, 12 个月) / rolling_std(|IC|, 12 个月)`。
- `weight_i = IR_i / Σ IR`；合成分 `SCORE = Σ w_i·f_i`；权重每月滚动重估。

**组合构建 A——分层抽样**：34 个申万一级行业 × 3 个等市值分组 = 至多 102 个单元格；每个（行业，规模）单元格内取 SCORE 最高者；每只入选股票按**该单元格的基准权重**加权，归一化至和为 1。

**组合构建 B——线性优化**：最大化 `rᵀw`，约束：风格/行业暴露在基准 **±5%** 内、单票主动权重 **0–5%**、`0 ≤ w ≤ 1.5`、`Σw = 1`；`scipy.optimize.minimize(method='SLSQP')`。作者自述大部分日期无可行解，回退迭代权重。

**数据需求（重型）**：HS300 成分与权重历史、申万一级行业、日度 OHLCV、总市值、账面权益、TTM 净利润/营收/利润总额、归母权益、总资产、换手率、PE/PS、Fama-French 三因子（IVR 用）。本地复现需要基本面数据库，仅价格数据不够。

## 适用场景

- A 股 HS300 大盘池、月度再平衡的指数增强研究；基准相对收益目标，控制行业/风格偏离。
- 因子组合方法论参考：中性化、对称正交化、ICIR 动态加权、分层抽样与约束优化两条组合路径。
- 需要 JoinQuant jqdata/jqfactor 或等价基本面数据源；不适合仅价格数据的轻量环境，也不适合月内高频决策。

## 风险

- **因子方向丢失（重要）**：权重用 **|IC|**，因子方向被丢弃；合成分直接以正权重乘原始因子值。除非每个因子已预先定号（如 ROC20/ROC60 作反转、ILLIQ 方向），合成分可能经济含义错误。使用前必须按滚动 IC 均值符号对因子重新定号。
- **过拟合与数据窥探**：ICIR 权重本身在历史 IC 上滚动拟合；2014–2020 单一样本窗口；21 因子与预处理参数（3×1.4826 MAD、12 个月滚动）为公开约定，报告未提供样本外验证；因子库选择本身存在数据窥探空间。
- **优化路径不可靠**：作者自述优化版"大部分日期没有计算得到最优解"，回退迭代权重——两条组合路径的结果不可混同。
- **源文不一致**：分层节写 34 个行业、优化节写 32 个，复现时须显式选择口径。
- **执行假设**：再平衡日收盘价成交，notebook 无显式滑点/冲击模型；月度整体换仓的换手与冲击成本未建模。
- **容量**：HS300 流动性好，但 102 只组合中规模小组单元格与基准权重约束限制可容纳资金；规模放大后分层抽样的代表性下降。
- **数据风险**：TTM 财务数据滞后与修订（须 point-in-time 口径防前视）、行业分类修订、成分股历史幸存者偏差。
- **验证 caveat**：原帖地区受限，规则经镜像 notebook 验证而非原帖正文；镜像与原帖可能存在版本差异。
