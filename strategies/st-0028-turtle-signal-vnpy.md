---
id: st-0028
type: strategy
title: "海龟信号简化版（vnpy TurtleSignal：Donchian 20/10 通道 + ATR(20) 止损与加仓）"
status: candidate
markets: [futures]
asset_classes: [futures]
horizon: 数日至数周（趋势持有，经典日线口径）
frequency: daily
completeness: full_rules
tags: [trend-following, cta, breakout, oss-repo]
related: [st-0027]
sources:
  - title: "vnpy/vnpy_ctastrategy 仓库（VeighNa 官方 CTA 模块，最后提交 2026-10-05）"
    url: https://github.com/vnpy/vnpy_ctastrategy
    date: 2026-10-05
  - title: "turtle_signal_strategy.py L16-L160（commit 7a8768d 固定 permalink，规则逐字读取来源）"
    url: https://github.com/vnpy/vnpy_ctastrategy/blob/7a8768de9784dda35a7b261a7ade1dbfbff50919/vnpy_ctastrategy/strategies/turtle_signal_strategy.py#L16-L160
    date: 2026-10-05
entry_rules: |
  参数 entry_window=20、exit_window=10、atr_window=20、fixed_size=1。仅在空仓时重算 20 bar
  Donchian 通道：上轨=talib.MAX(high,20)、下轨=talib.MIN(low,20)；在上轨挂买入停止单、
  下轨挂卖出停止单；入场后通道不再更新（回到空仓才重算）。
exit_rules: |
  初始止损 entry ± 2×ATR(20)（long_stop = entry − 2×ATR，short_stop = entry + 2×ATR）；
  多头退出：在 max(long_stop, 10 bar 最低价) 挂卖出停止单；空头退出：在 min(short_stop, 10 bar 最高价)
  挂买入停止单；加仓至多 4 个单位：多头在 entry + 0.5/1.0/1.5×ATR 处加仓，空头在 entry − 0.5/1.0/1.5×ATR 处加仓。
position_sizing: |
  fixed_size=1 手/单位，最多 4 单位（4 手）；简化实现不含经典海龟 unit = 1% equity / (N×contract_value)
  的波动率仓位公式，无组合热度/相关性限制。
signal_definition: |
  donchian(n) = (talib.MAX(high,n), talib.MIN(low,n))；atr(n) = talib.ATR(high,low,close,n)；
  入场 = 20 bar 通道突破；初始止损 = 2×ATR(20)；退出 = max(初始止损, 10 bar 反向通道)（多头）/
  min(初始止损, 10 bar 反向通道)（空头）。
intended_use: 期货趋势跟踪 CTA 规则参考：Donchian 通道突破入场、ATR 初始止损与金字塔加仓、反向通道退出；经典日线口径，代码对任意 bar 周期通用（日内使用须独立验证）。
limitations: |
  candidate 未验证，仅供参考。这是简化版海龟：固定 1 手/单位，未实现原版 unit = 1% equity /
  (N×contract_value) 波动率仓位，风险未归一化；无趋势过滤、无相关性/组合热度限制、无滑点模型；
  0.5/1.0/1.5 ATR 加仓间距比经典口径更紧，参数敏感；代码对任意 bar 周期通用，本条目按经典日线频率
  登记，日内使用须独立验证；依赖连续合约构建与交易所费用；采集报告未提供该策略的回测绩效。
created: 2026-12-04
updated: 2026-12-04
---

# 海龟信号简化版（vnpy TurtleSignal：Donchian 20/10 通道 + ATR(20) 止损与加仓）

本条目依据 vnpy/vnpy_ctastrategy 官方 CTA 模块源码（commit `7a8768de9784dda35a7b261a7ade1dbfbff50919`，2026-10-05）逐字整理。status=candidate（未验证，仅供参考）。

## 规则详述

**参数**：`entry_window=20`、`exit_window=10`、`atr_window=20`、`fixed_size=1`。

**1. 入场通道**：仅在**空仓时**重算 20 bar Donchian 高低通道；持仓期间通道冻结，回到空仓才更新。

**2. 入场**：通道上轨挂买入停止单，下轨挂卖出停止单。

**3. 金字塔加仓**：至多 **4 个单位**，加仓价位：

```text
多头：entry_price, entry + 0.5*ATR, entry + 1.0*ATR, entry + 1.5*ATR
空头：entry_price, entry - 0.5*ATR, entry - 1.0*ATR, entry - 1.5*ATR
```

**4. 初始止损**：`entry ± 2*ATR`（`long_stop = entry - 2*ATR`，`short_stop = entry + 2*ATR`）。

**5. 退出**：多头在 `max(long_stop, 10 bar 最低价)` 挂卖出停止单；空头在 `min(short_stop, 10 bar 最高价)` 挂买入停止单。

**6. 仓位**：`fixed_size=1` 手/单位，最多 4 手。

**指标定义**（vnpy 核心 utility.py，commit `c6e231ca`）：`donchian(n) = (talib.MAX(high,n), talib.MIN(low,n))`（[L1100-L1115](https://github.com/vnpy/vnpy/blob/c6e231caf32b7fc97e6459817fff66458cf7e7c4/vnpy/trader/utility.py#L1100-L1115)）；`atr(n) = talib.ATR(high,low,close,n)`（[L854-L865](https://github.com/vnpy/vnpy/blob/c6e231caf32b7fc97e6459817fff66458cf7e7c4/vnpy/trader/utility.py#L854-L865)）。

**与经典海龟的差异**（采集报告明确指出）：本实现是**简化版**——固定 1 手单位，不是原版 `unit = 1% equity / (N*contract_value)` 的波动率仓位；无趋势过滤、无相关性/组合热度限制、无滑点模型；0.5/1.0/1.5 ATR 加仓间距比经典 0.5N 递增口径更紧。

代码来源：[turtle_signal_strategy.py L16-L160](https://github.com/vnpy/vnpy_ctastrategy/blob/7a8768de9784dda35a7b261a7ade1dbfbff50919/vnpy_ctastrategy/strategies/turtle_signal_strategy.py#L16-L160)。

**数据需求**：期货日线 OHLCV 序列、连续合约构建、ATR、交易所费用。

## 适用场景

- 期货趋势跟踪，经典日线口径；适合有持续方向性行情的趋势市。
- 代码对任意 bar 周期通用（分钟/小时亦可运行），但本条目按日线频率登记；日内使用属于未验证外推，须独立回测。
- 作为通道突破 + ATR 风控的规则模板；与日内突破系统（st-0027）互补，持有周期与退出机制不同。

## 风险

- **震荡市鞭打**：通道突破在横盘市反复假突破，初始止损与反向通道退出造成连续小亏。
- **简化仓位风险**：固定 1 手/单位使不同合约价值、不同波动状态下的实际风险漂移；未实现原版波动率归一化仓位，跨品种风险不可比。
- **过拟合与数据窥探**：20/10/20 为经典公开参数，拥挤交易压缩收益；采集报告未提供样本外验证；加仓间距（0.5 ATR）参数敏感，微调即改变收益分布。
- **加仓放大回撤**：金字塔加仓在趋势末端放大仓位，反转时 4 单位同时回撤。
- **执行风险**：停止单触发延迟与滑点（vnpy 本地停止单机制）；涨跌停板可能无法出场。
- **数据风险**：连续合约展期跳空污染 Donchian 通道与 ATR；通道"空仓才更新"的实现细节若被改动，信号语义即变化。
- **容量**：单品种 4 手演示口径，多品种组合与规模放大须重估保证金占用与冲击成本。
