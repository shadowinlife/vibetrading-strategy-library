---
id: in-0080
type: indicator
title: "WorldQuant 101 Alpha#23：高价突破 20 日均高时的 2 日高价变化负值（条件信号）"
status: candidate
markets: [us]
asset_classes: [equity]
horizon: 短周期（论文样本平均持有 0.6–6.4 天）
frequency: daily
completeness: full_rules
tags: [alpha101, price-volume, cross-sectional]
related: [in-0078]
formula: |
  (((sum(high, 20) / 20) < high) ? (-1 * delta(high, 2)) : 0)
data_source: |
  日度最高价 high（论文口径）；本因子不需要 VWAP 与成交量。
  论文样本为美股（示例股票池"e.g., 2,000 most liquid U.S. stocks"），需无幸存者偏差的复权日度数据。
  实现参考：yli188/WorldQuant_alpha101_code（pandas）与 STHSF/alpha101（A 股向量化）；公式以论文为准。
computation: |
  算子语义（论文 §A.2）：sum(x,d)=滚动 d 日求和；delay(x,d)=d 天前的值；delta(x,d)=x−delay(x,d)。
  步骤：
  1. 计算 20 日平均高价 sum(high,20)/20；
  2. 条件判断：若当日 high > 20 日平均高价，取 −delta(high,2)（2 日高价变化的负值）；
  3. 否则输出 0；
  4. 窗口不足 20 日时因子未定义，置缺失（与条件不满足的 0 区分）。
unit: 价格量纲（与 high 同货币单位）或 0；未做截面标准化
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
intended_use: WorldQuant 101 价量 alpha 因子定义，供截面选股/多因子组合研究作特征输入或独立信号消费；强势后均值回归类条件信号。
limitations: |
  candidate 未验证，仅供参考。论文样本为美股，markets 仅列 us；A 股有 STHSF/alpha101 向量化实现，
  但适用性未经验证，仅作正文提示；论文平均持有 0.6–6.4 天，高换手、交易成本主导；
  输出带价格量纲且为条件稀疏信号（条件不满足时为 0），跨股/跨市场直接比较前须标准化或 rank 化；
  论文定义的是信号而非组合；代码实现不完整（83 个 pandas 方法/77 个 Brain 类）且同仓 alpha001
  有就地改写 close 的已知缺陷，任何实现须对照论文公式复核；论文免责声明：内容不构成投资建议。
combination_hints: 条件稀疏信号，组合时注意 0 值占比与缺失值的区分；带价格量纲，先截面 rank/标准化再与其他 alpha 加权；与同族因子共线，组合前做相关性检查。
created: 2026-12-04
updated: 2026-12-04
---

# WorldQuant 101 Alpha#23：高价突破 20 日均高时的 2 日高价变化负值（条件信号）

公式逐字来自论文附录 A（arXiv:1601.00991，Kakushadze 2016）。status=candidate（未验证，仅供参考）。

## 口径说明

- **精确公式**：`(((sum(high, 20) / 20) < high) ? (-1 * delta(high, 2)) : 0)`。
- **算子语义**：`sum(x,d)`=滚动 d 日求和；`delay(x,d)`=d 天前的值；`delta(x,d)=x−delay(x,d)`（论文 §A.2）。
- **股票池与频率**：论文示例为美股高流动性池，日度价量，截面多空；markets 仅列论文样本市场 us。A 股适用性只是提示（STHSF/alpha101 有 A 股向量化实现），未经验证，不列入 markets。
- **量纲与稀疏性**：输出为价格量纲（−delta(high,2)）或 0，未标准化；条件不满足时恒 0，属条件稀疏信号。窗口不足 20 日应置缺失，与"条件不满足的 0"严格区分。
- **代码 caveat**：yli188 实现不完整（83/101 pandas 方法）且同仓 alpha001 有就地改写 close 缺陷；公式以论文为权威。

## 计算步骤

1. 计算各股 20 日平均高价：`sum(high, 20) / 20`。
2. 判断条件：当日 `high` 是否高于该 20 日均高。
3. 条件成立：输出 `-1 * delta(high, 2)`，即 −(今日 high − 2 日前 high)。
4. 条件不成立：输出 0。
5. 窗口不足 20 日：置缺失（不是 0）。

## 解读注意

- **经济含义**（采集报告解读）：今日高价站上 20 日均高时，做空 2 日高价变化——强势后的均值回归。
- **方向性**：高价近 2 日继续抬升（delta>0）时因子为负（看空）；高价回落（delta<0）时因子为正。条件不满足时因子为 0，无观点。
- **量纲陷阱**：输出带价格单位，高价股与低价股数值不可直接比较；截面组合前必须 rank 化或标准化。
- **稀疏性**：大量 0 值会稀释加权合成分；组合时统计 0 值占比，必要时只在条件触发子集内排名。
- **高换手**：论文样本平均持有 0.6–6.4 天，交易成本主导；2 日 delta 对窗口敏感。
- **信号不是组合**：分位多空、美元中性、日度再平衡是标准实现选择，不是作者规则。
- **论文免责声明**：内容不构成投资、法律、税务或其他建议。
