---
id: in-0078
type: indicator
title: "WorldQuant 101 Alpha#1：收益/波动条件切换的 SignedPower 5 日 ts_argmax 截面 rank 因子"
status: candidate
markets: [us]
asset_classes: [equity]
horizon: 短周期（论文样本平均持有 0.6–6.4 天）
frequency: daily
completeness: full_rules
tags: [alpha101, price-volume, cross-sectional]
related: [st-0007]
formula: |
  (rank(Ts_ArgMax(SignedPower(((returns < 0) ? stddev(returns, 20) : close), 2.), 5)) - 0.5)
data_source: |
  日度 OHLCV 与日度收盘对收盘收益 returns（论文口径）；本因子不需要 VWAP。
  论文样本为美股（示例股票池"e.g., 2,000 most liquid U.S. stocks"），需无幸存者偏差的日度数据。
  实现参考：yli188/WorldQuant_alpha101_code（pandas，83 个 alphaNNN 方法）与
  STHSF/alpha101（A 股向量化实现）；公式以论文为准，代码仅作实现参考。
computation: |
  算子语义（论文 §A.2）：rank(x)=截面排名；delay(x,d)=d 天前的值；delta(x,d)=x−delay(x,d)；
  stddev(x,d)=滚动 d 日标准差；ts_argmax(x,d)=滚动 d 日最大值所在日序号；returns=日度收盘对收盘收益。
  步骤：
  1. 计算各股日度 returns；
  2. 逐股逐日构造条件序列 x：若 returns<0 取 stddev(returns,20)，否则取 close；
  3. SignedPower(x,2)：保号幂（符号不变、绝对值平方，sign(x)·|x|²，论文算子约定）；
  4. ts_argmax(·,5)：取过去 5 日窗口内最大值所在日序号；
  5. 对结果做截面 rank，再减 0.5，输出约在 [−0.5, 0.5]。
unit: 无量纲（截面 rank 减 0.5，范围约 [−0.5, 0.5]）
sources:
  - title: "Kakushadze (2016), 101 Formulaic Alphas, arXiv:1601.00991（论文附录 A 精确公式来源；arXiv 2016-01-05，PDF dated 2015-12-09）"
    url: https://arxiv.org/abs/1601.00991
    date: 2016-01-05
  - title: "yli188/WorldQuant_alpha101_code（pandas 实现参考，最后提交 2019-03-07，886 星；实现不完整且有已知缺陷）"
    url: https://github.com/yli188/WorldQuant_alpha101_code
    date: 2019-03-07
  - title: "alpha001 实现缺陷位置 L285-L289（inner=self.close 后就地改写，覆盖 close 序列；公式以论文为准，勿信代码）"
    url: https://github.com/yli188/WorldQuant_alpha101_code/blob/3bb9918dd7b62039f41a585a9e37bfd67ce3719f/101Alpha_code_1.py#L285-L289
    date: 2019-03-07
  - title: "STHSF/alpha101（A 股向量化实现参考，2019-06-24，190 星；A 股适用性未在本条目验证）"
    url: https://github.com/STHSF/alpha101
    date: 2019-06-24
intended_use: WorldQuant 101 价量 alpha 因子定义，供截面选股/多因子组合研究作特征输入或独立 rank 信号消费；短周期反转/波动条件信号。
limitations: |
  candidate 未验证，仅供参考。论文样本为美股，markets 仅列 us；A 股有 STHSF/alpha101 向量化实现，
  但适用性未经验证，仅作正文提示；论文平均持有 0.6–6.4 天，高换手、交易成本主导；
  论文定义的是信号而非组合，分位多空/美元中性/日度再平衡是常见实现选择而非作者规则；
  代码实现不完整（101Alpha_code_1.py 83 个 pandas 方法、101Alpha_code_2.py 77 个 Brain 类，
  均非完整 101 可运行面板，无数据管道与回测），且 alpha001 存在就地改写 close 的已知缺陷，
  必须按论文公式重新推导；论文免责声明：内容不构成投资、法律、税务或其他建议。
combination_hints: 与同族 alpha101 因子高度共线，组合前先做相关性检查或正交化；组合构建（分位多空、美元中性、日度再平衡）属使用者自定，须自行验证成本后收益。
created: 2026-12-04
updated: 2026-12-04
---

# WorldQuant 101 Alpha#1：收益/波动条件切换的 SignedPower 5 日 ts_argmax 截面 rank 因子

公式逐字来自论文附录 A（arXiv:1601.00991，Kakushadze 2016），采集时从论文原文复制而非记忆重构。status=candidate（未验证，仅供参考）。

## 口径说明

- **精确公式**：`(rank(Ts_ArgMax(SignedPower(((returns < 0) ? stddev(returns, 20) : close), 2.), 5)) - 0.5)`。
- **算子语义**（论文 §A.2）：`rank(x)`=截面排名；`delay(x,d)`=d 天前的值；`delta(x,d)=x−delay(x,d)`；`correlation(x,y,d)`=滚动 d 日相关；`ts_min/ts_max(x,d)`=滚动 d 日最小/最大；`ts_argmax(x,d)`=滚动 d 日最大值所在日序号；`stddev(x,d)`=滚动 d 日标准差；`returns`=日度收盘对收盘收益。
- **股票池与频率**：论文示例为美股高流动性池（"e.g., 2,000 most liquid U.S. stocks"），日度价量，截面多空。本条目 markets 仅列论文样本市场 us；A 股适用性只是提示（STHSF/alpha101 提供 A 股向量化实现），未经验证，不列入 markets。
- **代码 caveat（重要）**：yli188/WorldQuant_alpha101_code 的 `alpha001` 先 `inner = self.close` 再 `inner[self.returns < 0] = ...` **就地改写**，把 close 序列本身覆盖掉（[L285-L289](https://github.com/yli188/WorldQuant_alpha101_code/blob/3bb9918dd7b62039f41a585a9e37bfd67ce3719f/101Alpha_code_1.py#L285-L289)）。这是代码缺陷，不是公式语义；本条目以论文公式为权威，实现时必须避免别名就地修改。
- **复权与缺失**：使用无幸存者偏差的复权日度数据；returns 由复权收盘价计算；窗口不足（上市初期）时因子未定义，应置缺失而非填 0。

## 计算步骤

1. 计算各股日度收益 `returns`（收盘对收盘，复权）。
2. 逐股逐日构造条件序列：`returns < 0` 时取 `stddev(returns, 20)`（20 日收益波动），否则取 `close`。
3. 对条件序列做 `SignedPower(·, 2)`：保号幂，符号不变、绝对值平方（sign(x)·|x|²）。
4. 对平方序列取 `ts_argmax(·, 5)`：过去 5 日窗口内最大值所在的日序号。
5. 对日序号做截面 `rank`，再减 0.5，得到约 [−0.5, 0.5] 的无量纲因子值。

## 解读注意

- **经济含义**（采集报告解读）：昨日收益为负时用 20 日收益波动、否则用价格，平方后找 5 日最大值所在日并排名——短周期反转/波动信号。
- **高换手**：论文样本平均持有 0.6–6.4 天，交易成本主导收益；无成本信号研究不等于可交易 alpha。
- **信号不是组合**：论文只定义信号；每日截面排名后做多顶部分位/做空底部分位、美元中性、日度再平衡是标准实现选择，权重与再平衡细节属使用者设计，不是作者规则。
- **共线性**：与同族 alpha101 价量因子高度相关，组合前做相关性检查或正交化。
- **论文免责声明**：内容"are not intended as an investment, legal, tax or any other such advice"。
- **代码不可盲信**：pandas 实现仅 83/101 且含 alpha001 就地改写缺陷；Brain 实现 77/101；任何实现都须对照论文公式逐项复核。
