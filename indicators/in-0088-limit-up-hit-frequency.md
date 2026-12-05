---
id: in-0088
type: indicator
title: 涨停触及频率（A股 Upper-Price-Limit Hit Frequency）
status: candidate
markets: [ashare]
asset_classes: [equity]
horizon: 日度信号，事件后短期/长期两期限
frequency: daily
completeness: partial_rules
tags: [limit-up, ashare, overreaction, lottery, paper]
related: [st-0010, kn-0011]
formula: |
  UPL_freq(i,t) = 过去 N 个交易日中收盘价触及涨停的天数 / N（默认 N=20）。
  涨停判定（Chen et al 2019 已验证事件口径）：
    主板：close(i,t) = round(close(i,t-1) × 1.10, 2)
    ST/*ST：close(i,t) = round(close(i,t-1) × 1.05, 2)
  注：Zeng et al (2024) 与 Hu (2026) 的精确横截面度量公式未在摘要中给出，
  本指标为基于 Chen et al 已验证事件识别的可计算操作化，非论文原式；
  窗口 N 与归一化（频率 vs 计数）为本指标默认选择，须标注。
data_source: |
  日线收盘价（含 ST 标识与适用涨跌停比例规则）即可识别涨停事件，日线足够。
  横截面异质性检验（微盘/成长/国企/牛市）需市值、基本面、产权性质与市场行情状态。
  投资者分组机制（大投资者涨停日买/次日卖）需账户级交易数据，非公开，日线不可验证。
  论文样本：Chen et al 深交所全部 A 股 2012–2015；Zeng et al 样本未在摘要给出。
computation: |
  1. 取复权日线收盘价与 ST 标识，确定每只股票每日适用涨停比例（主板10%、ST/*ST 5%）。
  2. 计算涨停价 limit_up(i,t) = round(close(i,t-1) × (1+比例), 2)；
     若 close(i,t) == limit_up(i,t) 记为涨停触及日（事件指示=1）。
  3. 对每个股票，统计过去 N 个交易日（默认 N=20）涨停触及天数，除以 N 得 UPL_freq。
  4. 过滤：剔除上市不足 60 日、停牌日；涨停日次日不可买入（T+1/打板约束），回测须用可成交价。
  5. 横截面按 UPL_freq 排序，检验高频率组未来收益是否更低（Zeng et al 方向，摘要级）。
  6. 期限区分：事件后短期（至第2日）延续 vs 长期（120日）反转，不可混为单一持有期。
  7. 输出 UPL_freq、涨停事件日、短期/长期事件时间收益，附窗口 N 与"操作化非论文原式"标注。
unit: 频率为 0–1 比例（或计数：天）；事件时间收益以 % 报告。
sources:
  - title: "Chen, Gao, He, Jiang & Xiong (2019), Daily price limits and destructive market behavior, Journal of Econometrics 208(1): 249-264"
    url: https://doi.org/10.1016/j.jeconom.2018.09.014
    date: "2019"
  - title: "Chen et al NBER 工作论文 w24014 摘要页（机制；样本/事件收益数字经 NBER PDF 验证）"
    url: https://www.nber.org/papers/w24014
    date: "2019"
  - title: "Zeng, Wang & Tang (2024), Price limits hitting effect and cross-sectional stock returns: Evidence from China, Finance Research Letters 60: 104803（摘要级，公式/样本/效应量未验证）"
    url: https://doi.org/10.1016/j.frl.2023.104803
    date: "2024"
  - title: "Zeng et al RePEc 摘要页（已抓取，仅方向与异质性）"
    url: https://ideas.repec.org/a/eee/finlet/v60y2024ics1544612323011753.html
    date: "2024"
  - title: "Hu (2026), Upper price limit, lottery preference, and cross-section of stock returns: evidence from the Chinese stock market, Applied Economics Letters（摘要级）"
    url: https://doi.org/10.1080/13504851.2026.2613078
    date: "2026"
intended_use: 为 kn-0011（A股涨停触及效应）提供可计算的涨停触及频率信号，识别频繁涨停的过度反应股并区分短期延续与长期反转。
limitations: Zeng et al (2024) 摘要未给精确公式/样本/效应量，全文付费墙且 ScienceDirect 直接抓取被阻，仅方向（频繁涨停→更低未来收益）与异质性（微盘/成长/国企/牛市更强）已验证；Hu (2026) 同样摘要级；本指标公式为基于 Chen et al 事件识别的操作化，窗口 N 与归一化非论文验证口径，故 completeness=partial_rules；涨停效应含短期延续（+2.59% 至第2日）与长期反转（120日 -1.21%）两期限，朴素"买入涨停持有"会混淆；账户级机制非公开数据不可验证；本指标 candidate，仅供参考。
created: 2026-12-04
updated: 2026-12-04
---

# 涨停触及频率（A股 Upper-Price-Limit Hit Frequency）

## 口径说明

- **事件识别（已验证）**：Chen et al (2019) 以收盘价触及涨停定义事件——主板 `close(t)=round(close(t-1)×1.10,2)`，ST/*ST `×1.05`。这是论文已验证的事件口径。
- **频率度量（操作化）**：`UPL_freq = 过去 N 日涨停触及天数 / N`（默认 N=20）。**Zeng et al (2024) 与 Hu (2026) 的精确横截面因子公式未在摘要给出**，本指标是基于 Chen 事件识别的可计算操作化，不是论文原式；窗口与归一化为本指标默认选择，须标注。因此 completeness=partial_rules。
- **数据**：日线收盘 + ST 标识 + 涨跌停比例规则即可识别事件。异质性检验需市值/基本面/产权/行情状态；投资者分组机制需账户级数据（非公开）。
- **样本**：Chen et al 深交所全部 A 股 2012–2015（21,005 次涨停收盘、13,569 次跌停）；Zeng et al 样本未在摘要给出。
- **过滤**：剔除上市<60日、停牌；涨停日次日不可买入（T+1），回测用可成交价。

## 计算步骤

1. 复权日线收盘 + ST 标识 → 每日适用涨停比例（主板10%、ST 5%）。
2. `limit_up(t)=round(close(t-1)×(1+比例),2)`；`close(t)==limit_up(t)` 记涨停触及=1。
3. 过去 N 日（默认20）涨停天数 / N → UPL_freq。
4. 过滤上市<60日/停牌；涨停次日不可买，回测用可成交价。
5. 横截面按 UPL_freq 排序，检验高频率组未来收益更低（Zeng 方向，摘要级）。
6. 区分事件后短期（至第2日）延续与长期（120日）反转。
7. 输出 UPL_freq、事件日、短期/长期事件收益，附窗口与"操作化非论文原式"标注。

## 解读注意

- **两期限不可混淆**：Chen et al（NBER PDF 验证）涨停后累计至第2日 **+2.59%**（短期延续），随后 120 日累计异常收益 **-1.21%**（长期反转）。Zeng et al 的横截面负向关系对应长期/频率维度。朴素"买入涨停并持有"会把短期延续与长期反转混为一谈（见 kn-0011）。
- **公式未验证须标注**：Zeng/Hu 的精确度量、样本、效应量不在摘要，全文付费墙。本指标频率式是操作化，引用时不得声称是论文原式；效应方向（频繁涨停→更低收益）与异质性（微盘/成长/国企/牛市更强）为摘要级已验证。
- **机制依赖非公开数据**：大投资者涨停日买、次日卖（destructive market behavior）需账户级数据，日线只能做事件/频率研究，不能验证投资者分组机制。
- **制度过滤**：A股涨跌停比例随板块/ST 状态变化（主板10%、ST 5%、创业板/科创板20% 等），本指标默认主板/ST 口径，其他板块须另行设定比例；T+1 与打板不可成交约束必须纳入回测。
- 本指标 status=candidate，未独立验证，仅供参考；当前数字须由量化工具取数。
