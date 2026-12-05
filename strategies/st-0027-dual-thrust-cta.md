---
id: st-0027
type: strategy
title: "Dual Thrust 日内突破 CTA（vnpy 实现，k1=0.4 / k2=0.6，14:55 强平）"
status: candidate
markets: [futures]
asset_classes: [futures]
horizon: 日内（14:55 后强制平仓，不隔夜）
frequency: intraday
completeness: full_rules
tags: [breakout, cta, oss-repo]
sources:
  - title: "vnpy/vnpy_ctastrategy 仓库（VeighNa 官方 CTA 模块，最后提交 2026-10-05，234 星；vnpy 核心 46.6k 星）"
    url: https://github.com/vnpy/vnpy_ctastrategy
    date: 2026-10-05
  - title: "dual_thrust_strategy.py L16-L140（commit 7a8768d 固定 permalink，规则逐字读取来源）"
    url: https://github.com/vnpy/vnpy_ctastrategy/blob/7a8768de9784dda35a7b261a7ade1dbfbff50919/vnpy_ctastrategy/strategies/dual_thrust_strategy.py#L16-L140
    date: 2026-10-05
entry_rules: |
  参数 k1=0.4、k2=0.6、fixed_size=1。新交易日第一根分钟 bar 用前一日高低价计算区间：
  day_range = prev_day_high − prev_day_low；long_entry = today_open + k1×day_range；
  short_entry = today_open − k2×day_range。14:55 之前空仓时：若 bar.close > day_open 且当日
  未做过多头入场，在 long_entry 挂买入停止单；否则若当日未做过空头入场，在 short_entry 挂卖出停止单。
exit_rules: |
  持多仓时在 short_entry 挂卖出停止单（止损退出并反手做空）；持空仓时在 long_entry 挂买入停止单
  （平空并反手做多）；14:55 及以后强制平掉全部持仓（多头按 close×0.99、空头按 close×1.01 委托），
  不隔夜。
position_sizing: |
  fixed_size=1 手固定仓位；无波动率目标、无加仓（pyramiding）、无组合级风险控制。
signal_definition: |
  day_range = prev_day_high − prev_day_low；long_entry = today_open + 0.4×day_range；
  short_entry = today_open − 0.6×day_range；多头优先触发条件 bar.close > day_open；
  当日多头/空头各至多入场一次（代码以已入场标志控制）。
intended_use: 中国期货分钟级日内突破 CTA 规则参考：以前日区间构造非对称多空触发线，捕捉日内趋势启动，收盘前强平规避隔夜跳空；用于日内突破系统的规则模板与参数敏感性研究。
limitations: |
  candidate 未验证，仅供参考。区间口径为 vnpy 代码的前日高低点差（prev_day_high − prev_day_low），
  与经典文献常见的 max(HH−LC, HC−LL) 四价极值区间变体不同，本条目以已验证代码为准；
  固定 1 手非风险平价；vnpy 文档明确警告本地停止单存在触发延迟与滑点；无趋势/震荡日过滤，
  突破系统在震荡市磨损；14:55 强平既是风控也是设计约束（放弃尾盘行情）；
  运行依赖 vnpy 引擎与网关/数据源、连续合约展期处理与交易所费用；采集报告未提供该策略的回测绩效。
created: 2026-12-04
updated: 2026-12-04
---

# Dual Thrust 日内突破 CTA（vnpy 实现，k1=0.4 / k2=0.6，14:55 强平）

本条目依据 vnpy/vnpy_ctastrategy 官方 CTA 模块源码（commit `7a8768de9784dda35a7b261a7ade1dbfbff50919`，2026-10-05）逐字整理。status=candidate（未验证，仅供参考）。

## 规则详述

**参数**：`k1=0.4`、`k2=0.6`、`fixed_size=1`。

**1. 日区间**——新交易日第一根 bar，用**前一日**高低价：

```text
day_range   = prev_day_high - prev_day_low
long_entry  = today_open + k1 * day_range
short_entry = today_open - k2 * day_range
```

注意口径：vnpy 实现用前日高低点差，未采用经典 Dual Thrust 文献常见的 `max(HH−LC, HC−LL)` 四价极值区间（该变体未在本次核验的代码中出现）；如需经典口径须自行改码并重新验证。

**2. 入场（空仓时，14:55 之前）**：

- 若 `bar.close > day_open` 且当日未做过多头入场 → 在 `long_entry` 挂买入停止单；
- 否则若当日未做过空头入场 → 在 `short_entry` 挂卖出停止单。

**3. 持多仓**：在 `short_entry` 挂卖出停止单（退出），同时该停止单触发后反手做空。

**4. 持空仓**：在 `long_entry` 挂买入停止单（平空），同时反手做多。

**5. 时间退出**：14:55 及以后，按 `close×0.99`（多头）/ `close×1.01`（空头）委托强制平仓，不隔夜。

**6. 仓位**：固定 1 手（`fixed_size`），无波动率目标、无加仓、无组合级风控。

代码来源：[dual_thrust_strategy.py L16-L140](https://github.com/vnpy/vnpy_ctastrategy/blob/7a8768de9784dda35a7b261a7ade1dbfbff50919/vnpy_ctastrategy/strategies/dual_thrust_strategy.py#L16-L140)；引擎文档：[vnpy CTA 策略模块](https://www.vnpy.com/docs/cn/community/app/cta_strategy.html)。

**数据需求**：期货合约 1 分钟 OHLCV、前日高低价、连续合约展期处理、交易所费用/滑点。

## 适用场景

- 中国商品/金融期货，分钟 bar 日内交易；适合日内趋势启动明显、波动充足的品种。
- 作为日内突破系统的规则模板：非对称多空触发线（k1≠k2）+ 反手 + 定时强平。
- 需要 vnpy 引擎与网关/数据源才能运行；隔夜跳空风险被 14:55 强平规则规避，但也因此放弃尾盘与隔夜行情。

## 风险

- **震荡市磨损**：无趋势/震荡日过滤，突破系统在横盘日反复假突破止损。
- **执行风险**：vnpy 文档明确警告本地停止单有**触发延迟与滑点**；14:55 强平委托价让步（×0.99/×1.01）在快速行情中仍可能不成交；涨跌停板可能无法出场。
- **过拟合与数据窥探**：k1/k2 参数敏感，采集报告未提供样本外验证或参数敏感性分析；固定参数直接移植到其他品种/周期属于未验证外推。
- **仓位风险**：固定 1 手使不同合约价值、不同波动状态下的实际风险漂移；无组合级风控，多品种并行时风险叠加。
- **数据风险**：连续合约展期跳空污染前日高低价与当日开盘价；分钟数据缺失/错序影响触发判断。
- **容量**：单手演示口径，放大规模须重估冲击成本与停止单成交可得性。
