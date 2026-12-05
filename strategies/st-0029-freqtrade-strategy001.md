---
id: st-0029
type: strategy
title: "freqtrade Strategy001：EMA20/50 金叉 + Heikin Ashi 过滤的 5 分钟加密策略"
status: candidate
markets: [crypto]
asset_classes: [crypto]
horizon: 分钟级至数小时（5m 信号，ROI 最长 60 分钟档）
frequency: intraday
completeness: partial_rules
tags: [trend-following, heikin-ashi, oss-repo]
sources:
  - title: "freqtrade/freqtrade-strategies 仓库（最后提交 2026-09-08，5694 星；README 自述仅供教育用途）"
    url: https://github.com/freqtrade/freqtrade-strategies
    date: 2026-09-08
  - title: "Strategy001.py L13-L130（commit f3340ce 固定 permalink，规则逐字读取来源；作者 Gerald Lonlas 为任务简报所述，采集报告未单独核验）"
    url: https://github.com/freqtrade/freqtrade-strategies/blob/f3340ce11f5bdf62f598522e64d1f5638eaa13f5/user_data/strategies/Strategy001.py#L13-L130
    date: 2026-09-08
entry_rules: |
  5 分钟 bar；指标 EMA20/EMA50/EMA100 与 Heikin Ashi ha_open/ha_close。
  入场 = EMA20 上穿 EMA50 AND ha_close > EMA20 AND ha_open < ha_close（绿色 HA 蜡烛）；
  入场用限价单。
exit_rules: |
  信号退出 = EMA50 上穿 EMA100 AND ha_close < EMA20 AND ha_open > ha_close（红色 HA 蜡烛）——
  代码口径如此（看涨交叉配红蜡烛，异常，使用前必须测试是否有意为之，见风险）；
  ROI 分档止盈：0 分钟 5% → 20 分钟 4% → 30 分钟 3% → 60 分钟 1%；
  止损 −10%（市价单）；移动止损关闭；信号退出用限价单。
position_sizing: |
  策略文件不含仓位规则，由 freqtrade 配置 stake_amount / max_open_trades 控制（条目未给定具体值，
  故 completeness=partial_rules）；交易对白名单同样在配置层，不在策略文件内。
signal_definition: |
  入场：EMA20 上穿 EMA50 AND ha_close > EMA20 AND ha_open < ha_close；
  退出：EMA50 上穿 EMA100 AND ha_close < EMA20 AND ha_open > ha_close；
  ROI：0min 5% / 20min 4% / 30min 3% / 60min 1%；stoploss −10%；trailing stop 关闭；
  入场/退出限价单，止损市价单。
intended_use: 加密货币 5 分钟趋势策略模板参考：EMA 交叉 + Heikin Ashi 蜡烛颜色过滤，配 ROI 分档止盈与固定止损；作者定位为教育起点与回测模板，不是即用产品。
limitations: |
  candidate 未验证，仅供参考。作者仓库 README 自述"for educational purposes only"，结果高度依赖
  交易对/时间框架/时间窗口，策略"mostly should serve as a starting point"；退出条件为看涨 EMA50/100
  交叉配红色 HA 蜡烛，代码口径异常，使用前必须测试是否有意为之；仓位与交易对白名单不在策略文件内
  （freqtrade 配置控制），故 partial_rules；无 hyperopt 参数、无独立回测证据；5m 加密数据噪声大、
  手续费敏感；除 freqtrade process_only_new_candles 外无前视保护；合约交易须另建模资金费/借币成本
  与退市/幸存者偏差处理。
created: 2026-12-04
updated: 2026-12-04
---

# freqtrade Strategy001：EMA20/50 金叉 + Heikin Ashi 过滤的 5 分钟加密策略

本条目依据 freqtrade/freqtrade-strategies 公开仓库源码（commit `f3340ce11f5bdf62f598522e64d1f5638eaa13f5`，2026-09-08）逐字整理。5 分钟 bar 策略；作者 Gerald Lonlas（任务简报所述，采集报告未单独核验作者署名）。status=candidate（未验证，仅供参考）。

## 规则详述

**指标**：EMA20、EMA50、EMA100；Heikin Ashi `ha_open`、`ha_close`。

**入场**：`EMA20 上穿 EMA50` AND `ha_close > EMA20` AND `ha_open < ha_close`（绿色 HA 蜡烛）。

**退出（信号）**：`EMA50 上穿 EMA100` AND `ha_close < EMA20` AND `ha_open > ha_close`（红色 HA 蜡烛）。

> **代码口径异常**：退出条件用的是**看涨**的 EMA50 上穿 EMA100，却配红色 HA 蜡烛与跌破 EMA20 条件。采集报告明确要求按代码原样记录，并在使用前测试该组合是否有意为之。不得自行"修正"为看跌交叉后当作原策略。

**ROI 分档止盈**：0 分钟 5% → 20 分钟 4% → 30 分钟 3% → 60 分钟 1%。

**止损**：−10%；移动止损（trailing stop）关闭。

**订单类型**：入场/退出限价单；止损市价单。

**仓位**：不在策略文件内，由 freqtrade 的 `stake_amount` / `max_open_trades` 配置控制；交易对白名单同在配置层。因此本条目 completeness=partial_rules（入场/退出/止盈止损阈值齐全，标的池与仓位要素缺省于外部配置）。

代码来源：[Strategy001.py L13-L130](https://github.com/freqtrade/freqtrade-strategies/blob/f3340ce11f5bdf62f598522e64d1f5638eaa13f5/user_data/strategies/Strategy001.py#L13-L130)。

**数据需求**：所选交易对 5m OHLCV、交易所手续费；合约交易另需资金费/借币成本、退市/幸存者偏差处理。

## 适用场景

- 加密货币现货/合约（取决于交易所配置），5 分钟趋势模板；教育/研究起点。
- 适合作为 freqtrade 策略开发骨架：指标声明、入场/退出、ROI、止损、订单类型的完整文件结构。
- 作者 README 定位：结果高度依赖交易对、时间框架与时间窗口，策略只是起点，不是即用产品；实盘前必须自选交易对与窗口独立回测。

## 风险

- **退出逻辑异常**：看涨 EMA50/100 交叉 + 红色 HA 蜡烛的组合可能使退出行为偏离设计意图；未测试前不得实盘。
- **过拟合与数据窥探**：ROI 档位与 −10% 止损为任意设定，无 hyperopt、无样本外验证；作者自述结果对 pairs/timeframe/timerange 高度敏感——换窗口即换结论。
- **执行风险**：5m 高换手，手续费与滑点侵蚀显著；限价单可能不成交（错过入场/退出），止损市价单在薄流动性下 slippage 大。
- **容量**：取决于交易对流动性；小市值币种冲击成本大，策略容量受限。
- **数据风险**：5m 加密数据噪声大、缺 bar/错序常见；除 `process_only_new_candles` 外无前视保护；退市币种造成幸存者偏差。
- **市场风险**：加密 7×24 交易、极端波动与插针行情下 −10% 止损可能大幅滑价成交；合约另有资金费与强平风险。
