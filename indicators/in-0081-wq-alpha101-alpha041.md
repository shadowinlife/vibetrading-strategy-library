---
id: in-0081
type: indicator
title: "WorldQuant 101 Alpha#41：高低价几何中点减 VWAP"
status: candidate
markets: [us]
asset_classes: [equity]
horizon: 短周期（论文样本平均持有 0.6–6.4 天）
frequency: daily
completeness: full_rules
tags: [alpha101, price-volume, cross-sectional]
related: [in-0078]
formula: |
  (((high * low)^0.5) - vwap)
data_source: |
  日度最高价 high、最低价 low 与成交量加权均价 vwap（论文口径）。
  论文样本为美股（示例股票池"e.g., 2,000 most liquid U.S. stocks"），需无幸存者偏差的复权日度数据。
  vwap 近似口径：数据源无官方 vwap 字段时，常见实现用 成交额/成交量 近似（实现约定，非论文定义），
  使用时必须注明口径；复权数据下成交额与成交量须同口径复权，否则近似失真。
  实现参考：yli188/WorldQuant_alpha101_code（pandas）与 STHSF/alpha101（A 股向量化）；公式以论文为准。
computation: |
  步骤：
  1. 取各股日度 high、low、vwap（复权、口径一致）；
  2. 计算高低价几何中点 (high × low)^0.5，即 sqrt(high × low)；
  3. 减去当日 vwap，输出价格量纲因子值。
  无窗口算子，逐日独立计算；high/low/vwap 缺失时置缺失。
unit: 价格量纲（与 high/low/vwap 同货币单位）；未做截面标准化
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
intended_use: WorldQuant 101 价量 alpha 因子定义，供截面选股/多因子组合研究作特征输入或独立信号消费；日内反转类价格位置信号。
limitations: |
  candidate 未验证，仅供参考。论文样本为美股，markets 仅列 us；A 股有 STHSF/alpha101 向量化实现，
  但适用性未经验证，仅作正文提示；依赖 vwap 字段，无官方 vwap 时的 成交额/成交量 近似属实现约定
  而非论文口径，须注明；输出带价格量纲，跨股比较前须标准化或 rank 化；论文平均持有 0.6–6.4 天，
  高换手、交易成本主导；论文定义的是信号而非组合；代码实现不完整（83 个 pandas 方法/77 个 Brain 类）
  且同仓 alpha001 有就地改写 close 的已知缺陷，任何实现须对照论文公式复核；论文免责声明：内容不构成投资建议。
combination_hints: 带价格量纲，先截面 rank/标准化再与其他 alpha 加权；与同族价格位置类因子（如 Alpha#101 蜡烛体占比）机制相近，组合前做相关性检查。
created: 2026-12-04
updated: 2026-12-04
---

# WorldQuant 101 Alpha#41：高低价几何中点减 VWAP

公式逐字来自论文附录 A（arXiv:1601.00991，Kakushadze 2016）。status=candidate（未验证，仅供参考）。

## 口径说明

- **精确公式**：`(((high * low)^0.5) - vwap)`，即 sqrt(high×low) − vwap。
- **股票池与频率**：论文示例为美股高流动性池，日度价量，截面多空；markets 仅列论文样本市场 us。A 股适用性只是提示（STHSF/alpha101 有 A 股向量化实现），未经验证，不列入 markets。
- **vwap 口径（重要）**：论文直接使用 `vwap` 字段。数据源无官方 vwap 时，常见实现用 **成交额/成交量** 近似——这是实现约定，不是论文定义，使用时必须注明；复权数据下成交额与成交量须同口径复权，否则近似失真。
- **量纲**：输出为价格量纲，未标准化；高价股与低价股数值不可直接比较。
- **代码 caveat**：yli188 实现不完整（83/101 pandas 方法）且同仓 alpha001 有就地改写 close 缺陷；公式以论文为权威。

## 计算步骤

1. 取各股日度 `high`、`low`、`vwap`（复权、口径一致；vwap 缺失时按注明的近似口径计算或置缺失）。
2. 计算高低价几何中点：`(high × low)^0.5 = sqrt(high × low)`。
3. 减去当日 `vwap`，输出因子值。
4. 无窗口算子，逐日独立计算；任一输入缺失则置缺失。

## 解读注意

- **经济含义**（采集报告解读）：几何中价减 VWAP；价格收在低位/低于 VWAP 时因子为负，倾向做多——日内反转信号。
- **方向性**：因子为负表示几何中点低于成交均价（日内偏弱），按论文解读为做多倾向；为正表示偏强。符号约定以公式为准。
- **量纲陷阱**：输出带价格单位，截面组合前必须 rank 化或标准化（如除以 close 转为相对量纲，属实现选择，须注明）。
- **vwap 近似敏感性**：成交额/成交量近似与官方 vwap（可能含盘中逐笔加权口径）存在差异，跨数据源结果不可直接互换。
- **高换手**：论文样本平均持有 0.6–6.4 天，交易成本主导。
- **信号不是组合**：分位多空、美元中性、日度再平衡是标准实现选择，不是作者规则。
- **论文免责声明**：内容不构成投资、法律、税务或其他建议。
