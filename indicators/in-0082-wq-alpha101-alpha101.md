---
id: in-0082
type: indicator
title: "WorldQuant 101 Alpha#101：蜡烛实体占全幅比例（close−open 除以 high−low+0.001）"
status: candidate
markets: [us]
asset_classes: [equity]
horizon: 短周期（论文样本平均持有 0.6–6.4 天）
frequency: daily
completeness: full_rules
tags: [alpha101, price-volume, cross-sectional]
related: [in-0078]
formula: |
  ((close - open) / ((high - low) + .001))
data_source: |
  日度 OHLC（open/high/low/close，论文口径）；本因子不需要成交量与 VWAP。
  论文样本为美股（示例股票池"e.g., 2,000 most liquid U.S. stocks"），需无幸存者偏差的复权日度数据。
  实现参考：yli188/WorldQuant_alpha101_code（pandas）与 STHSF/alpha101（A 股向量化）；公式以论文为准。
computation: |
  步骤：
  1. 取各股日度 open、high、low、close（复权、口径一致）；
  2. 计算蜡烛实体 close − open；
  3. 计算全幅 high − low，加论文原式常数 0.001 防除零；
  4. 实体除以（全幅 + 0.001），输出无量纲比例。
  无窗口算子，逐日独立计算；任一输入缺失时置缺失。
unit: 无量纲比例（约 [−1, 1]；分母含论文原式 +0.001 平滑项）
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
intended_use: WorldQuant 101 价量 alpha 因子定义，供截面选股/多因子组合研究作特征输入或独立信号消费；日内买卖压力的简单度量。
limitations: |
  candidate 未验证，仅供参考。论文样本为美股，markets 仅列 us；A 股有 STHSF/alpha101 向量化实现，
  但适用性未经验证，仅作正文提示；+0.001 为论文原式常数（价格单位），对低价股/不同货币单位的
  平滑力度不同，跨市场移植时须注意；论文平均持有 0.6–6.4 天，高换手、交易成本主导；
  论文定义的是信号而非组合；代码实现不完整（83 个 pandas 方法/77 个 Brain 类）且同仓 alpha001
  有就地改写 close 的已知缺陷，任何实现须对照论文公式复核；论文免责声明：内容不构成投资建议。
combination_hints: 与 qlib Alpha158 的 KMID2 等蜡烛形态特征机制相近（实体/全幅），跨库组合前做相关性检查；与同族 alpha101 因子共线，组合前先正交化或降权。
created: 2026-12-04
updated: 2026-12-04
---

# WorldQuant 101 Alpha#101：蜡烛实体占全幅比例（close−open 除以 high−low+0.001）

公式逐字来自论文附录 A（arXiv:1601.00991，Kakushadze 2016）。status=candidate（未验证，仅供参考）。

## 口径说明

- **精确公式**：`((close - open) / ((high - low) + .001))`。
- **股票池与频率**：论文示例为美股高流动性池，日度价量，截面多空；markets 仅列论文样本市场 us。A 股适用性只是提示（STHSF/alpha101 有 A 股向量化实现），未经验证，不列入 markets。
- **常数口径**：`+0.001` 是**论文原式**的防除零平滑项（价格单位），不是实现自行添加；对低价股或不同货币单位的市场，平滑力度相对更大，跨市场移植须注意。
- **量纲**：无量纲比例，约 [−1, 1]；全幅为 0（一字板）时输出 0/0.001=0。
- **代码 caveat**：yli188 实现不完整（83/101 pandas 方法）且同仓 alpha001 有就地改写 close 缺陷；公式以论文为权威。

## 计算步骤

1. 取各股日度 `open`、`high`、`low`、`close`（复权、口径一致）。
2. 计算蜡烛实体：`close − open`。
3. 计算全幅：`high − low`，加论文原式常数 `0.001`。
4. 输出 `(close − open) / ((high − low) + 0.001)`。
5. 无窗口算子，逐日独立计算；任一输入缺失则置缺失。

## 解读注意

- **经济含义**（采集报告解读）：蜡烛实体/全幅；为正表示买盘压力（收高于开），是简单的日内动量/反转输入。
- **方向性**：正=阳线实体占比，负=阴线实体占比；接近 0 表示十字星或实体极小。单独使用方向含义弱，通常作为组合特征而非独立信号。
- **与相近因子的共线性**：与 qlib Alpha158 的 `KMID2 = ($close-$open)/($high-$low+1e-12)` 机制几乎相同（仅平滑常数不同），跨库组合时高度共线，须检查相关性。
- **一字板/零全幅**：high=low 时输出 0，与"实体为 0 的十字星"不可区分；涨跌停频繁的市场（如 A 股）该退化情形更常见。
- **高换手**：论文样本平均持有 0.6–6.4 天，交易成本主导。
- **信号不是组合**：分位多空、美元中性、日度再平衡是标准实现选择，不是作者规则。
- **论文免责声明**：内容不构成投资、法律、税务或其他建议。
