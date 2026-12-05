# 持有策略列表（生成文件，勿手编）

生成日期：2026-12-05 ｜ 来源：index.json（128 条）｜ 生成器：scripts/gen_strategy_list.py

状态分布：blocked_by_permission 19；candidate 85；rejected 2；research_only 14；validated 8

引用纪律：candidate/research_only 必须标注「未验证，仅供参考」；validated 以条目 evidence 为准；rejected 不得作决策依据；blocked 说明缺口。详见 schema.md 与 skills/strategy-library/SKILL.md。

## 策略（st-）（29 条）

| id | 标题 | 状态 | 市场 | 频率 | 完善度 | 标签 | 文件 |
|---|---|---|---|---|---|---|---|
| st-0001 | 双均线趋势跟随（20/60 日均线） | validated | us, hk, crypto | daily | full_rules | trend-following, moving-average | strategies/st-0001-dual-ma-trend.md |
| st-0002 | 截面动量（12-1 月） | research_only | us, hk | monthly | full_rules | momentum, cross-sectional | strategies/st-0002-cross-sectional-momentum.md |
| st-0003 | Faber 10 月均线 GTAA 五资产择时（文献操作化） | validated | us | monthly | full_rules | trend-following, gtaa, asset-allocation | strategies/st-0003-faber-10month-sma-gtaa.md |
| st-0004 | 时间序列动量 12-1（Moskowitz-Ooi-Pedersen 2012，ETF 仅多头操作化） | research_only | us | monthly | full_rules | momentum, time-series, asset-allocation | strategies/st-0004-tsmom-12month.md |
| st-0005 | Antonacci 双动量 GEM（美股/非美股/债券，文献操作化） | research_only | us | monthly | full_rules | momentum, dual-momentum, asset-allocation | strategies/st-0005-dual-momentum-gem.md |
| st-0006 | Connors RSI(2) 均值回归（200 日均线过滤，文献操作化） | research_only | us | daily | full_rules | mean-reversion, rsi | strategies/st-0006-connors-rsi2-mean-reversion.md |
| st-0007 | 短期反转 1 月（Jegadeesh 1990，S&P500 仅多头操作化） | research_only | us | monthly | full_rules | reversal, cross-sectional | strategies/st-0007-jegadeesh-short-term-reversal.md |
| st-0008 | 低波动异象截面选股（Ang et al. 2006，总波动率代理操作化） | rejected | us | monthly | full_rules | low-volatility, cross-sectional | strategies/st-0008-ang-low-volatility.md |
| st-0009 | ATR 与已实现波动率联合扩张降仓（escape-top volatility_atr_expansion 操作化） | research_only | us, hk, crypto | daily | full_rules | volatility, risk-management, escape-top | strategies/st-0009-atr-expansion-derisk.md |
| st-0010 | 沪市两融背离触发减仓的 A 股择时（escape-top margin_divergence 免费源操作化） | research_only | ashare | daily | full_rules | margin-divergence, sentiment, escape-top | strategies/st-0010-margin-divergence-ashare-timing.md |
| st-0011 | 配对交易比值 Z-score 均值回归（VT pair-trading 技能操作化） | rejected | us, crypto | daily | full_rules | pair-trading, mean-reversion, market-neutral | strategies/st-0011-pair-trading-zscore.md |
| st-0012 | 历史波动率百分位低波建仓（VT volatility 技能仅多头操作化） | research_only | us, crypto | daily | full_rules | volatility, regime | strategies/st-0012-hv-percentile-regime.md |
| st-0013 | 月份效应日历择时（VT seasonal 技能仅多头操作化） | research_only | us | monthly | full_rules | seasonal, calendar | strategies/st-0013-seasonal-month-effect.md |
| st-0014 | 四资产 ETF 风险平价组合（VT asset-allocation risk_parity 操作化） | validated | us | quarterly | full_rules | risk-parity, asset-allocation | strategies/st-0014-risk-parity-etf.md |
| st-0015 | 首板次日低开低吸（wywy1995 首板低开策略，日线可高保真复现） | research_only | ashare | daily | full_rules | limit-up, first-board, low-open, t-plus-1, community | strategies/st-0015-first-board-low-open.md |
| st-0016 | 一进二集合竞价打板（48523/48663/48680 谱系，竞价量敏感、日线只能降级近似） | candidate | ashare | intraday | full_rules | limit-up, first-board, one-to-two, call-auction, t-plus-1, community | strategies/st-0016-one-to-two-auction.md |
| st-0017 | 首板高开/低开/弱转强混合打板（天山灵兔三子模型，MA5 止损、无强制尾盘清仓） | candidate | ashare | intraday | full_rules | limit-up, first-board, weak-to-strong, call-auction, t-plus-1, community | strategies/st-0017-first-board-mixed.md |
| st-0018 | 连板龙头轮动（最高板+VOL5 升序，独立回测 −86.96%/92.24% 回撤的反面教材） | candidate | ashare | intraday | full_rules | limit-up, dragon-head, highest-board, rotation, t-plus-1, community | strategies/st-0018-highest-board-dragon.md |
| st-0019 | 龙头首阴反包（深圳柱哥1979 七大铁律+首阴形态，阈值细但执行主观、无代码） | candidate | ashare | intraday | partial_rules | limit-up, dragon-head, first-yin, reversal, t-plus-1, community | strategies/st-0019-dragon-head-first-yin.md |
| st-0020 | MA250 指数年线择时（3日确认状态机，A 股） | research_only | ashare | daily | full_rules | annual-line, timing, trend-following, regime-filter | strategies/st-0020-ma250-index-annual-line-timing.md |
| st-0021 | 小市值轮动原版：399101 最小流通市值 5 只日度轮动（无风控） | validated | ashare | daily | full_rules | small-cap, rotation, shell-value, capacity-limited, t-plus-1, community | strategies/st-0021-smallcap-399101-top5-daily.md |
| st-0022 | 小市值周度轮动改进：399101 最小 4 只 + 1/4 月空仓 + 7% 熔断（JunQuant v3.4） | candidate | ashare | weekly | full_rules | small-cap, rotation, seasonal, circuit-breaker, capacity-limited, t-plus-1 | strategies/st-0022-smallcap-weekly-top4-janapr.md |
| st-0023 | 小市值多因子复合：流通市值≤17.5亿 + 行业中性 size/ROE/EP/BP 打分日度轮动 60 只 | candidate | ashare | daily | full_rules | small-cap, factor-combo, industry-neutral, quality, value | strategies/st-0023-smallcap-multifactor-composite.md |
| st-0024 | 小市值+动量月度复合：rank(流通市值) − momentum_5 打分取前 50（方向待确认） | candidate | ashare | monthly | partial_rules | small-cap, momentum, factor-combo | strategies/st-0024-smallcap-momentum-monthly.md |
| st-0025 | qlib Alpha158 + LightGBM 日度 ML 多因子工作流（CSI300 TopkDropout） | candidate | ashare | daily | full_rules | ml, factor-combo, cross-sectional, oss-repo | strategies/st-0025-qlib-alpha158-lightgbm.md |
| st-0026 | 多因子指数增强：21 因子中性化 + 对称正交化 + ICIR 加权（HS300 月度分层抽样） | candidate | ashare | monthly | full_rules | factor-combo, cross-sectional, index-enhancement, community | strategies/st-0026-multifactor-index-enhancement-icir.md |
| st-0027 | Dual Thrust 日内突破 CTA（vnpy 实现，k1=0.4 / k2=0.6，14:55 强平） | candidate | futures | intraday | full_rules | breakout, cta, oss-repo | strategies/st-0027-dual-thrust-cta.md |
| st-0028 | 海龟信号简化版（vnpy TurtleSignal：Donchian 20/10 通道 + ATR(20) 止损与加仓） | candidate | futures | daily | full_rules | trend-following, cta, breakout, oss-repo | strategies/st-0028-turtle-signal-vnpy.md |
| st-0029 | freqtrade Strategy001：EMA20/50 金叉 + Heikin Ashi 过滤的 5 分钟加密策略 | candidate | crypto | intraday | partial_rules | trend-following, heikin-ashi, oss-repo | strategies/st-0029-freqtrade-strategy001.md |

## 先验知识（kn-）（11 条）

| id | 标题 | 状态 | 市场 | 频率 | 完善度 | 标签 | 文件 |
|---|---|---|---|---|---|---|---|
| kn-0001 | 市场拥挤/过热与顶部风险（A 股） | research_only | ashare | - | - | crowding, overheating, top-risk | knowledge/kn-0001-market-crowding-top-risk.md |
| kn-0002 | 巴菲特指标（股市总市值/GDP）与长期估值 | validated | us, ashare, hk | - | - | valuation, buffett-indicator | knowledge/kn-0002-buffett-indicator.md |
| kn-0003 | 估值分位与未来收益（均值回归） | research_only | ashare, us, hk | - | - | valuation, mean-reversion, percentile | knowledge/kn-0003-valuation-percentile-mean-reversion.md |
| kn-0004 | 小市值因子的 regime 依赖与失效史（A 股） | candidate | ashare | - | - | small-cap, shell-value, regime, crowding, delisting | knowledge/kn-0004-smallcap-regime-failure-history.md |
| kn-0005 | 隔夜与日内收益的拔河（Lou-Polk-Skouras 2019） | candidate | us | daily | - | overnight, intraday, clientele, reversal, paper | knowledge/kn-0005-overnight-intraday-tug-of-war.md |
| kn-0006 | A股隔夜收益折价与 T+1 制度 | candidate | ashare | daily | - | overnight, t-plus-1, ashare, institutional, paper | knowledge/kn-0006-ashare-overnight-discount-t1.md |
| kn-0007 | 市场日内动量（首半小时预测末半小时，Gao-Han-Li-Zhou 2018） | candidate | us | intraday | - | intraday, momentum, timing, paper | knowledge/kn-0007-market-intraday-momentum.md |
| kn-0008 | MAX 彩票偏好因子（Bali-Cakici-Whitelaw 2011） | candidate | us | daily | - | lottery, max, ivol, cross-sectional, paper | knowledge/kn-0008-max-lottery-preference.md |
| kn-0009 | 质量因子 QMJ 与毛盈利（Asness-Frazzini-Pedersen 2019 / Novy-Marx 2013） | candidate | us | daily | - | quality, profitability, qmj, fundamentals, paper | knowledge/kn-0009-quality-qmj-gross-profitability.md |
| kn-0010 | Amihud 非流动性溢价与衰减（Amihud 2002/2019） | candidate | us | daily | - | illiquidity, amihud, decay, cross-sectional, paper | knowledge/kn-0010-amihud-illiquidity-premium-decay.md |
| kn-0011 | A股涨停触及效应（Zeng et al 2024 / Chen et al 2019） | candidate | ashare | daily | - | limit-up, ashare, overreaction, lottery, paper | knowledge/kn-0011-ashare-limit-up-hitting-effect.md |

## 指标（in-）（88 条）

| id | 标题 | 状态 | 市场 | 频率 | 完善度 | 标签 | 文件 |
|---|---|---|---|---|---|---|---|
| in-0001 | 行业 PE/PB/股息率及其历史分位 | validated | ashare, hk, us | - | - | - | indicators/in-0001-industry-valuation-percentile.md |
| in-0002 | 股市总市值/GDP（巴菲特指标） | validated | us, ashare, hk | - | - | - | indicators/in-0002-market-cap-to-gdp.md |
| in-0003 | 成交集中度与两融余额背离（A 股） | research_only | ashare | - | - | - | indicators/in-0003-turnover-concentration-margin-divergence.md |
| in-0004 | 港美股活跃股票成交/市值集中度统计 | validated | hk, us | - | - | - | indicators/in-0004-hk-us-activity-concentration.md |
| in-0005 | 指数市盈率系列（index-basic-pe，静态/TTM × 整体法/等权/中位数，indexCode 参数化） | candidate | ashare | - | - | - | indicators/in-0005-index-basic-pe.md |
| in-0006 | 指数市净率系列（index-basic-pb，整体法/等权/中位数，indexCode 参数化） | candidate | ashare | - | - | - | indicators/in-0006-index-basic-pb.md |
| in-0007 | 全A等权/中位数市盈率系列（market-ttm-lyr，marketId 参数化） | candidate | ashare | - | - | - | indicators/in-0007-market-ttm-lyr.md |
| in-0008 | 全A等权/中位数市净率系列（market-index-pb，marketId 参数化） | candidate | ashare | - | - | - | indicators/in-0008-market-index-pb.md |
| in-0009 | 股债利差系列（equity-bond-spread，code 参数化，仅沪深300实测有数据） | candidate | ashare | - | - | - | indicators/in-0009-equity-bond-spread.md |
| in-0010 | 股债风险溢价系列（hs300-tcjr-risk-premium 页端点 + datahub 风险溢价族 16 key，多指数多口径） | candidate | ashare | - | - | - | indicators/in-0010-hs300-tcjr-risk-premium.md |
| in-0011 | 十年期国债收益率倒数与A股PE中位数（china-10-year-bond-yield-data）+ datahub 中国国债/LPR/信用利差族 | candidate | ashare | - | - | - | indicators/in-0011-china-10-year-bond-yield-reciprocal.md |
| in-0012 | 恒生系列指数市盈率与股息率（hs，indexCode 参数化，月频） | candidate | hk | - | - | - | indicators/in-0012-hs-hang-seng-valuation.md |
| in-0013 | 恒生系列估值快照（hsi-overview，最新PE/股息率与分页 segments） | candidate | hk | - | - | - | indicators/in-0013-hsi-overview-snapshot.md |
| in-0014 | 两融余额与资金变动（margin-trading-data，分交易所，日频） | candidate | ashare | - | - | - | indicators/in-0014-margin-trading.md |
| in-0015 | 两融担保比例（margin-guarantee-ratio，含站点分位带与信号字段） | candidate | ashare | - | - | - | indicators/in-0015-margin-guarantee-ratio.md |
| in-0016 | 沪深港通资金流向（hu-shen-gang-tong-data，北向成交额/南向净流入） | candidate | ashare, hk | - | - | - | indicators/in-0016-hu-shen-gang-tong.md |
| in-0017 | 赚钱效应日内趋势（market-activity-trend-data，涨跌家数/涨跌停/涨跌幅分布） | candidate | ashare | - | - | - | indicators/in-0017-market-activity-trend.md |
| in-0018 | 换手率分布统计（market-turn-over-ratio-statistics-data，低换手个股家数，日频） | candidate | ashare | - | - | - | indicators/in-0018-turnover-ratio-statistics.md |
| in-0019 | 市场换手率（market-turnover-rate，1/7/30日累计，日频） | candidate | ashare | - | - | - | indicators/in-0019-market-turnover-rate.md |
| in-0020 | 破净股统计（below-net-asset-statistics-data，marketId 参数化，日频） | candidate | ashare | - | - | - | indicators/in-0020-below-net-asset-statistics.md |
| in-0021 | CNN恐惧贪婪指数（cnn-fear-and-greed，转引，日频） | candidate | us | - | - | - | indicators/in-0021-cnn-fear-and-greed.md |
| in-0022 | 金银比（gold-silver-ratio，国际金银价格比，日频长历史） | candidate | us | - | - | - | indicators/in-0022-gold-silver-ratio.md |
| in-0023 | 半导体周期（semi-cycle，出货量3月均线与SMH相关同比） | candidate | us | - | - | - | indicators/in-0023-semi-cycle.md |
| in-0024 | 市值存款比（market-cap-deposit-ratio，A股总市值/存款余额，含站点回归通道） | candidate | ashare | - | - | - | indicators/in-0024-market-cap-deposit-ratio.md |
| in-0025 | 券商金股组合月度回归（broker-recommend-regression-month，月份索引端点） | candidate | ashare | - | - | - | indicators/in-0025-broker-recommend-monthly.md |
| in-0026 | 中观景气度指标（middle-indicators，申万二/三级净利润同比增长率中位数 + datahub 全A营收/利润中位数） | candidate | ashare | - | - | - | indicators/in-0026-middle-indicators.md |
| in-0027 | 股票型基金仓位系列（datahub fund_stock 族，总体+29行业，周频估计为主） | candidate | ashare | - | - | - | indicators/in-0027-fund-stock-position.md |
| in-0028 | 平衡混合型基金仓位系列（datahub fund_pingheng 族，总体+29行业，周频估计为主） | candidate | ashare | - | - | - | indicators/in-0028-fund-pingheng-position.md |
| in-0029 | 灵活配置型基金仓位系列（datahub fund_linghuo 族，总体+29行业，周频估计为主） | candidate | ashare | - | - | - | indicators/in-0029-fund-linghuo-position.md |
| in-0030 | 工业企业利润总额累计增长行业系列（datahub industry_profit 族，45 key，35 key 停更 2025-05） | candidate | ashare | - | - | - | indicators/in-0030-industry-profit.md |
| in-0031 | 工业企业亏损总额累计增长行业系列（datahub industry_loss 族，45 key，30 key 停更 2025-05） | candidate | ashare | - | - | - | indicators/in-0031-industry-loss.md |
| in-0032 | 工业企业产成品存货累计增长行业系列（datahub industry_stock 族，45 key，25 key 停更 2025-05） | candidate | ashare | - | - | - | indicators/in-0032-industry-stock.md |
| in-0033 | 工业企业主要经济指标与总量同比（datahub gyqy_main_target 族 11 key+总量 3 key+工业增加值 2 key，部分停更 2023-05） | candidate | ashare | - | - | - | indicators/in-0033-industrial-main-targets.md |
| in-0034 | 美国货币与金融条件系列（datahub 联邦基金利率上下限/M1/M2同比/货币基础/NFCI/圣路易斯联储压力指数/投资级OAS/30年抵押贷款利率，12 key） | candidate | us | - | - | - | indicators/in-0034-us-money-financial-conditions.md |
| in-0035 | 美国就业、生产与零售系列（datahub 非农/职位空缺/失业率/耐用品订单/库存销售比/零售/GDP/萨姆法则/重卡/鸡蛋价格，22 key + 1 pending_audit） | candidate | us | - | - | - | indicators/in-0035-us-employment-production-retail.md |
| in-0036 | 美国物价、信心与能源系列（datahub CPI/PPI/通胀率/密歇根信心/WTI/原油ETF波动率，12 key + 1 pending_audit） | candidate | us | - | - | - | indicators/in-0036-us-prices-sentiment-energy.md |
| in-0037 | 中国货币供应与社融增速系列（datahub M1/M2/社融/人民币贷款及分项，8 key） | candidate | ashare | - | - | - | indicators/in-0037-china-money-afre.md |
| in-0038 | 中国中长期贷款与住户存款系列（datahub 企业/住户中长期贷款、企业活期存款、住户存款/沪深300市值比，9 key） | candidate | ashare | - | - | - | indicators/in-0038-china-credit-household-deposits.md |
| in-0039 | 发电量与货运量景气系列（datahub 显式 10 key，同比/累计增长 + CCFI 运价指数） | candidate | ashare | - | - | - | indicators/in-0039-china-power-freight.md |
| in-0040 | 城镇调查失业率与工作时间系列（datahub urban_unemployment_* 族，7 key） | candidate | ashare | - | - | - | indicators/in-0040-china-urban-unemployment.md |
| in-0041 | 进出口总值系列（datahub 显式 14 key，当期/累计/同比/累计增长/差额，全族停更 2025-07） | candidate | ashare | - | - | - | indicators/in-0041-china-trade.md |
| in-0042 | 官方 PMI 系列（datahub pmi_* 族，制造业 + 综合产出 + 11 分项，共 13 key） | candidate | ashare | - | - | - | indicators/in-0042-china-official-pmi.md |
| in-0043 | A股/恒生指数收盘系列（datahub 显式 14 key，宽基/风格指数 + 等权平均股价 + 恒指月线） | candidate | ashare, hk | - | - | - | indicators/in-0043-ashare-index-close.md |
| in-0044 | 国际金银价格水平与本地溢价系列（datahub xau/xag/LBMA/本地溢价族，6 key，日频尺度） | candidate | us | - | - | - | indicators/in-0044-gold-silver-price-premium.md |
| in-0045 | COMEX 黄金期货持仓结构与黄金 ETF 波动率指数（datahub 净多头/持仓量/CBOE 波动率族，5 key） | candidate | us | - | - | - | indicators/in-0045-comex-gold-positions-vol.md |
| in-0046 | 美债收益率曲线与中美利差系列（datahub treasury yield 族，13 key，含命名陷阱与重复利差对） | candidate | ashare, us | - | - | - | indicators/in-0046-us-treasury-yields-spreads.md |
| in-0047 | 中国人口结构与出生死亡统计系列（datahub cn_pop_* 族，10 个 free key，5 key 停更 2007） | candidate | ashare | - | - | - | indicators/in-0047-china-population.md |
| in-0048 | 指数成交额占比拥挤度与大小盘风格系列（datahub 拥挤度/市场风格/风格轮动族，20 key） | candidate | ashare | - | - | - | indicators/in-0048-congestion-size-style.md |
| in-0049 | 市场宽度、涨跌停情绪与投资者数系列（datahub 技术指标统计/情绪/中国结算族，22 key） | candidate | ashare | - | - | - | indicators/in-0049-breadth-sentiment-accounts.md |
| in-0050 | 交易所/市场板块平均估值系列（datahub 平均PE/PB/股息率族，17 key） | candidate | ashare | - | - | - | indicators/in-0050-exchange-average-valuation.md |
| in-0051 | 交易所平均市盈率历史百分位系列（datahub market_daily_info_pe_quantile_* 族，6 key） | candidate | ashare | - | - | - | indicators/in-0051-exchange-pe-quantile.md |
| in-0052 | 宏观增长、物价与流动性差值系列（datahub GDP/流动性/物价/消费/工业/杠杆率环比族，21 key） | candidate | ashare | - | - | - | indicators/in-0052-macro-growth-prices-liquidity.md |
| in-0053 | 房地产与固定资产投资累计增长系列（datahub 房地产/固定资产投资族，9 key） | candidate | ashare | - | - | - | indicators/in-0053-realestate-fixed-investment.md |
| in-0054 | 商品期货与宏观汇率系列（datahub 铜银期货/EIA 库存水平与同比/美元指数/人民币中间价/美元智利比索，9 key） | candidate | ashare, us | - | - | - | indicators/in-0054-commodity-fx.md |
| in-0055 | 申万行业滚动PE/PB系列（自持可得 ashare.idx_sw_daily，原 datahub sw_pe/sw_pb 族 62 key） | candidate | ashare | - | - | - | indicators/in-0055-sw-industry-pe-pb.md |
| in-0056 | 申万行业指数收盘价系列（自持可得 ashare.idx_sw_daily，原 datahub sw_close 族 162 key） | candidate | ashare | - | - | - | indicators/in-0056-sw-industry-close.md |
| in-0057 | 申万行业20日均线统计系列（自持可得 ashare 自算：宽度占比/指数MA20，原 datahub sw_ma20 族 31 key） | candidate | ashare | - | - | - | indicators/in-0057-sw-industry-ma20.md |
| in-0058 | 申万行业拥挤度系列（自持可得 ashare 自算：成交金额占比/等权换手率分位，原 datahub 62 key） | candidate | ashare | - | - | - | indicators/in-0058-sw-industry-congestion.md |
| in-0059 | 公募基金申万行业持有比例系列（datahub fund_sw 行业族 165 key，会员权限受限） | blocked_by_permission | ashare | - | - | - | indicators/in-0059-fund-sw-industry-holdings.md |
| in-0060 | 公募基金分类型重仓股仓位系列（datahub fund_sw top10 仓位 4 key，会员权限受限） | blocked_by_permission | ashare | - | - | - | indicators/in-0060-fund-top10-position.md |
| in-0061 | 南华期货指数系列（datahub nh_qh_index 族 56 key，转引南华期货，会员权限受限） | blocked_by_permission | ashare | - | - | - | indicators/in-0061-nanhua-futures-index.md |
| in-0062 | 中证行业PE/PB系列会员受限子集（datahub zz_pe/zz_dv 字母码+40/60 共 42 key） | blocked_by_permission | ashare | - | - | - | indicators/in-0062-zz-industry-valuation-vip.md |
| in-0063 | 景气度：营业总收入同比增长中位数系列（datahub mid_tr 申万行业+指数 34 key，会员权限受限） | blocked_by_permission | ashare | - | - | - | indicators/in-0063-prosperity-revenue-median-vip.md |
| in-0064 | 景气度：归母净利润同比增长中位数系列（datahub mid_profit 申万行业+指数 34 key，会员权限受限） | blocked_by_permission | ashare | - | - | - | indicators/in-0064-prosperity-profit-median-vip.md |
| in-0065 | 美股主要指数收盘系列（datahub 标普/纳指/道指/罗素 7 key，转引，会员权限受限） | blocked_by_permission | us | - | - | - | indicators/in-0065-us-index-close-vip.md |
| in-0066 | 美股估值与股债吸引力系列（datahub PE/席勒PE/股息率-美债利差/10y倒数 10 key，会员权限受限） | blocked_by_permission | us | - | - | - | indicators/in-0066-us-valuation-bond-attractiveness-vip.md |
| in-0067 | 美股波动率与情绪系列（datahub VIX/VXN/VXD/CNN恐慌贪心/标普-纳指净值差 5 key，会员权限受限） | blocked_by_permission | us | - | - | - | indicators/in-0067-us-vix-sentiment-vip.md |
| in-0068 | 美股半导体/必需消费ETF系列（datahub SMH/XLP/SMH÷XLP同比 3 key，会员权限受限） | blocked_by_permission | us | - | - | - | indicators/in-0068-us-etf-smh-xlp-vip.md |
| in-0069 | 中证红利/行业主题指数收盘系列（datahub zz_index 族 13 key，会员权限受限） | blocked_by_permission | ashare | - | - | - | indicators/in-0069-zz-index-close-vip.md |
| in-0070 | 创新高/新低家数统计60/120日系列（datahub high_low 族 12 key，会员权限受限） | blocked_by_permission | ashare | - | - | - | indicators/in-0070-high-low-60-120-vip.md |
| in-0071 | 中国宏观杠杆率系列（datahub NIFD 部门杠杆率 8 key，转引国家资产负债表研究中心，会员权限受限） | blocked_by_permission | ashare | - | - | - | indicators/in-0071-nifd-macro-leverage-vip.md |
| in-0072 | 中国国债期限利差与利率倒数系列会员受限子集（datahub 6 key） | blocked_by_permission | ashare | - | - | - | indicators/in-0072-cn-bond-spreads-reciprocal-vip.md |
| in-0073 | 风格轮动因子系列会员受限子集（datahub 上证50均线差/红利低波比值/纳指罗素比值 6 key） | blocked_by_permission | ashare, us | - | - | - | indicators/in-0073-style-rotation-vip.md |
| in-0074 | 全部A股连涨比例系列（datahub 贪心指标 rise2/3/4/5daysrate 4 key，会员权限受限） | blocked_by_permission | ashare | - | - | - | indicators/in-0074-rise-days-rate-vip.md |
| in-0075 | 港股收盘价/PE/PB系列（datahub hk_daily 族 3 key，池口径未声明，会员权限受限） | blocked_by_permission | hk | - | - | - | indicators/in-0075-hk-daily-close-pe-pb-vip.md |
| in-0076 | 科创板平均市净率（datahub kcb_pb 1 key，会员权限受限） | blocked_by_permission | ashare | - | - | - | indicators/in-0076-kcb-average-pb-vip.md |
| in-0077 | Coinbase比特币价格（datahub coinbasebitcoin 1 key，类别误置，会员权限受限） | blocked_by_permission | crypto | - | - | - | indicators/in-0077-coinbase-btc-price-vip.md |
| in-0078 | WorldQuant 101 Alpha#1：收益/波动条件切换的 SignedPower 5 日 ts_argmax 截面 rank 因子 | candidate | us | daily | full_rules | alpha101, price-volume, cross-sectional | indicators/in-0078-wq-alpha101-alpha001.md |
| in-0079 | WorldQuant 101 Alpha#6：开盘价与成交量 10 日滚动相关的负值 | candidate | us | daily | full_rules | alpha101, price-volume, cross-sectional | indicators/in-0079-wq-alpha101-alpha006.md |
| in-0080 | WorldQuant 101 Alpha#23：高价突破 20 日均高时的 2 日高价变化负值（条件信号） | candidate | us | daily | full_rules | alpha101, price-volume, cross-sectional | indicators/in-0080-wq-alpha101-alpha023.md |
| in-0081 | WorldQuant 101 Alpha#41：高低价几何中点减 VWAP | candidate | us | daily | full_rules | alpha101, price-volume, cross-sectional | indicators/in-0081-wq-alpha101-alpha041.md |
| in-0082 | WorldQuant 101 Alpha#101：蜡烛实体占全幅比例（close−open 除以 high−low+0.001） | candidate | us | daily | full_rules | alpha101, price-volume, cross-sectional | indicators/in-0082-wq-alpha101-alpha101.md |
| in-0083 | 隔夜与日内收益分解（Overnight / Intraday Return Decomposition） | candidate | us, ashare | daily | full_rules | overnight, intraday, decomposition, paper | indicators/in-0083-overnight-intraday-decomposition.md |
| in-0084 | 市场日内动量信号（首半小时收益预测末半小时收益） | candidate | us | intraday | full_rules | intraday, momentum, timing, paper | indicators/in-0084-intraday-momentum-signal.md |
| in-0085 | MAX（过去一月最大日收益，彩票偏好因子） | candidate | us | daily | full_rules | lottery, max, cross-sectional, paper | indicators/in-0085-max-lottery-factor.md |
| in-0086 | GP/A（毛盈利/总资产，Gross Profitability-to-Assets） | candidate | us | daily | full_rules | quality, profitability, fundamentals, paper | indicators/in-0086-gross-profitability-to-assets.md |
| in-0087 | ILLIQ（Amihud 非流动性指标） | candidate | us | daily | full_rules | illiquidity, amihud, cross-sectional, decay, paper | indicators/in-0087-amihud-illiquidity.md |
| in-0088 | 涨停触及频率（A股 Upper-Price-Limit Hit Frequency） | candidate | ashare | daily | partial_rules | limit-up, ashare, overreaction, lottery, paper | indicators/in-0088-limit-up-hit-frequency.md |
