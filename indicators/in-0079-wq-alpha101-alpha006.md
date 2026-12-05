---
id: in-0079
type: indicator
title: "WorldQuant 101 Alpha#6：开盘价与成交量 10 日滚动相关的负值"
status: candidate
markets: [us]
asset_classes: [equity]
horizon: 短周期（论文样本平均持有 0.6–6.4 天）
frequency: daily
completeness: full_rules
tags: [alpha101, price-volume, cross-sectional]
related: [in-0078]
formula: |
  (-1 * correlation(open, volume, 10))
data_source: |
  日度开盘价 open 与成交量 volume（论文口径）；本因子不需要 VWAP。
  论文样本为美股（示例股票池"e.g., 2,000 most liquid U.S. stocks"），需无幸存者偏差的日度数据。
  实现参考：yli188/WorldQuant_alpha101_code（pandas）与 STHSF/alpha101（A 股向量化）；公式以论文为准。
computation: |
  算子语义（论文 §A.2）：correlation(x,y,d)=滚动 d 日 Pearson 相关系数。
  步骤：
  1. 取各股日度 open 与 volume 序列（复权口径下 open 用复权价，volume 用原始股数或一致口径）；
  2. 对每只股票计算过去 10 日窗口的 correlation(open, volume, 10)；
  3. 乘以 −1 输出，范围 [−1, 1]。
  窗口不足 10 日时因子未定义，置缺失。
unit: 无量纲（负相关系数，范围 [−1, 1]）
sources:
  - title: "Kakushadze (2016), 101 Formulaic Alphas, arXiv:1601.00991（论文附录 A 精确公式来源）"
    url: https://arxiv.org/abs/1601.00991
    date: 2016-01-05
  - title: "yli188/WorldQuant_alpha101_code（pandas 实现参考，最后提交 2019-03-07，886 星；实现不完整且有已知缺陷）"
    url: https://github.com/yli188/WorldQuant_alpha101_code
    date: 2019-03-07
  - title: "STHSF/alpha101（A 股向量化实现参考，2019-06-24，190 星；A 股适用性未在本条目验证）"
    url: https://github.com/STHSF/alpha101
    date: 2019-06-24
intended_use: WorldQuant 101 价量 alpha 因子定义，供截面选股/多因子组合研究作特征输入或独立信号消费；量价背离类短周期信号。
limitations: |
  candidate 未验证，仅供参考。论文样本为美股，markets 仅列 us；A 股有 STHSF/alpha101 向量化实现，
  但适用性未经验证，仅作正文提示；论文平均持有 0.6–6.4 天，高换手、交易成本主导；
  论文定义的是信号而非组合，分位多空/美元中性/日度再平衡是常见实现选择而非作者规则；
  代码实现不完整（83 个 pandas 方法/77 个 Brain 类，均非完整 101 可运行面板）且同仓 alpha001
  有就地改写 close 的已知缺陷，任何实现须对照论文公式复核；论文免责声明：内容不构成投资建议。
combination_hints: 与同族 alpha101 因子高度共线，组合前先做相关性检查或正交化；本因子已是 [−1,1] 有界量，跨股可比，但截面使用前仍建议统一 rank 化。
created: 2026-12-04
updated: 2026-12-04
---

# WorldQuant 101 Alpha#6：开盘价与成交量 10 日滚动相关的负值

公式逐字来自论文附录 A（arXiv:1601.00991，Kakushadze 2016）。status=candidate（未验证，仅供参考）。

## 口径说明

- **精确公式**：`(-1 * correlation(open, volume, 10))`。
- **算子语义**：`correlation(x,y,d)` = 滚动 d 日 Pearson 相关系数（论文 §A.2）。
- **股票池与频率**：论文示例为美股高流动性池，日度价量，截面多空；markets 仅列论文样本市场 us。A 股适用性只是提示（STHSF/alpha101 有 A 股向量化实现），未经验证，不列入 markets。
- **数据口径**：open 用复权价、volume 用一致口径（原始股数或复权股数，全池统一）；除权除息日的量价跳变会污染相关系数，须用复权数据。窗口不足 10 日置缺失。
- **代码 caveat**：yli188 实现不完整（83/101 pandas 方法）且同仓 alpha001 有就地改写 close 缺陷；公式以论文为权威。

## 计算步骤

1. 取各股日度开盘价 `open` 与成交量 `volume`（复权、口径全池一致）。
2. 对每只股票计算过去 10 日窗口的滚动相关 `correlation(open, volume, 10)`。
3. 乘以 −1，输出 [−1, 1] 的无量纲因子值。

## 解读注意

- **经济含义**（采集报告解读）：负的开盘价–成交量相关——高开伴随放量被视为看空信号（量价背离）。
- **方向性**：相关为正（价量同向）时因子为负；相关为负（价量背离）时因子为正。符号约定以论文公式为准，不得凭直觉翻转。
- **高换手**：论文样本平均持有 0.6–6.4 天，交易成本主导；10 日窗口对窗口长度敏感，改窗口即改因子。
- **信号不是组合**：分位多空、美元中性、日度再平衡是标准实现选择，不是作者规则。
- **共线性**：与其他量价相关类因子（如 GTJA 191#1 的 rank 化量价相关）机制相近，组合前做相关性检查。
- **论文免责声明**：内容不构成投资、法律、税务或其他建议。
