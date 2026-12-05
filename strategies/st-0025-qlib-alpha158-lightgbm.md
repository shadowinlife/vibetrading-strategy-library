---
id: st-0025
type: strategy
title: "qlib Alpha158 + LightGBM 日度 ML 多因子工作流（CSI300 TopkDropout）"
status: candidate
markets: [ashare]
asset_classes: [equity]
horizon: 数日至数周（日度信号，topk=50 滚动换仓）
frequency: daily
completeness: full_rules
tags: [ml, factor-combo, cross-sectional, oss-repo]
related: [st-0002]
sources:
  - title: "microsoft/qlib 仓库（AI 量化投资平台，HEAD 5435523，2026-10-08，50842 星）"
    url: https://github.com/microsoft/qlib
    date: 2026-10-08
  - title: "Alpha158 LightGBM 工作流配置（commit 5435523 固定 permalink：数据切分/模型超参/TopkDropout/回测成本）"
    url: https://github.com/microsoft/qlib/blob/54355232463878d2eebb91fe0ee5fa7fa1f5976c/examples/benchmarks/LightGBM/workflow_config_lightgbm_Alpha158.yaml
    date: 2026-10-08
  - title: "Alpha158 特征定义 loader.py（9 KBAR L92-L110；29 滚动算子 L128-L310）"
    url: https://github.com/microsoft/qlib/blob/54355232463878d2eebb91fe0ee5fa7fa1f5976c/qlib/contrib/data/loader.py
    date: 2026-10-08
  - title: "LABEL0 标签定义 handler.py L148-L158（T+1 买入 → T+2 卖出）"
    url: https://github.com/microsoft/qlib/blob/54355232463878d2eebb91fe0ee5fa7fa1f5976c/qlib/contrib/data/handler.py
    date: 2026-10-08
  - title: "TopkDropoutStrategy 现金等分买入实现 signal_strategy.py L267-L270"
    url: https://github.com/microsoft/qlib/blob/54355232463878d2eebb91fe0ee5fa7fa1f5976c/qlib/contrib/strategy/signal_strategy.py
    date: 2026-10-08
  - title: "benchmarks README（作者报告指标，20 种子均值；作者自述为工作流基准而非生产承诺）"
    url: https://github.com/microsoft/qlib/blob/54355232463878d2eebb91fe0ee5fa7fa1f5976c/examples/benchmarks/README.md
    date: 2026-10-08
entry_rules: |
  每日收盘后对 CSI300 成分股计算 Alpha158 特征（9 KBAR + 4 价格 + 29 滚动算子 × 5 窗口 = 158 维），
  LGBModel 预测 LABEL0（T+1 买入 → T+2 卖出收益）；TopkDropoutStrategy topk=50、n_drop=5：
  维持 50 只持仓，每次再平衡卖出预测分最低的 5 只持仓、买入预测分最高的 5 只非持仓股票；
  新买入名单等分可用现金（value = cash * risk_degree / len(buy)）。
exit_rules: |
  日度 topk-dropout 轮换退出：每日卖出预测分最低的 n_drop=5 只持仓；
  limit_threshold=0.095 涨跌停约束（触板股票按不可成交处理）；deal_price=close 收盘价成交假设；
  无显式止损/止盈规则，退出完全由模型预测分排序驱动。
position_sizing: |
  目标持仓 50 只；新买入名单等分现金（cash * risk_degree / len(buy)），无单票权重上限参数，
  日度轮换下持仓自然近似等权；回测账户 1 亿元，基准 SH000300；
  成本 open_cost=0.0005、close_cost=0.0015、min_cost=5。
signal_definition: |
  LABEL0 = Ref($close, -2) / Ref($close, -1) - 1（刻意 T+1 买 → T+2 卖，因 A 股当日买入不可卖）；
  LGBModel：loss=mse、learning_rate=0.2、max_depth=8、num_leaves=210、lambda_l1=205.6999、
  lambda_l2=580.9768、colsample_bytree=0.8879、subsample=0.8789；
  切分：train 2008-01-01→2014-12-31，valid 2015→2016，test 2017-01-01→2020-08-01。
intended_use: A 股大盘池（CSI300）日度 ML 多因子选股的研究基线与工作流模板，用于搭建可复现的特征→模型→组合→回测流水线，以及作为新模型/新特征的比较基准；不作为收益承诺。
limitations: |
  candidate 未验证，仅供参考。作者 README 自述：资源有限未充分精调模型，结果是工作流基准而非生产承诺；
  超参数看似经过调优，测试窗口仅 2017–2020 一段固定区间；deal_price=close 收盘价执行假设，无实盘滑点模型；
  作者报告的年化 9.01%（20 种子均值）是样本期内基准，不是收益预期；
  数据依赖 qlib cn_data 日度 OHLCV+VWAP、CSI300 成分历史、公司行动与涨跌停标志；
  1 亿元账户、50 只持仓、日度 n_drop=5 轮换的容量与冲击成本未建模。
created: 2026-12-04
updated: 2026-12-04
---

# qlib Alpha158 + LightGBM 日度 ML 多因子工作流（CSI300 TopkDropout）

本条目依据 microsoft/qlib 公开仓库（commit `54355232463878d2eebb91fe0ee5fa7fa1f5976c`，2026-10-08）的配置与源码整理，采集时已克隆仓库并逐字读取。status=candidate（未验证，仅供参考）。

## 规则详述

**数据与股票池**：CSI300 成分股，qlib `cn_data` 日度 OHLCV + VWAP、成分历史、公司行动、涨跌停标志。数据下载：`python scripts/get_data.py qlib_data --target_dir ~/.qlib/qlib_data/cn_data --region cn`。

**特征集 Alpha158 = 9 KBAR + 4 价格 + 29 滚动算子 × 5 窗口 = 158 维**（[loader.py](https://github.com/microsoft/qlib/blob/54355232463878d2eebb91fe0ee5fa7fa1f5976c/qlib/contrib/data/loader.py#L92-L110)）。

9 个 KBAR 特征（当日 K 线形态）：

```text
KMID  = ($close-$open)/$open
KLEN  = ($high-$low)/$open
KMID2 = ($close-$open)/($high-$low+1e-12)
KUP   = ($high-Greater($open,$close))/$open
KUP2  = ($high-Greater($open,$close))/($high-$low+1e-12)
KLOW  = (Less($open,$close)-$low)/$open
KLOW2 = (Less($open,$close)-$low)/($high-$low+1e-12)
KSFT  = (2*$close-$high-$low)/$open
KSFT2 = (2*$close-$high-$low)/($high-$low+1e-12)
```

4 个价格特征（仅窗口 `[0]`）：`OPEN0=$open/$close`、`HIGH0=$high/$close`、`LOW0=$low/$close`、`VWAP0=$vwap/$close`。

29 个滚动算子 × 窗口 d ∈ {5, 10, 20, 30, 60}（[loader.py L128-L310](https://github.com/microsoft/qlib/blob/54355232463878d2eebb91fe0ee5fa7fa1f5976c/qlib/contrib/data/loader.py#L128-L310)）：

| 算子 | 精确表达式 |
|---|---|
| ROC | `Ref($close,d)/$close` |
| MA | `Mean($close,d)/$close` |
| STD | `Std($close,d)/$close` |
| BETA | `Slope($close,d)/$close` |
| RSQR | `Rsquare($close,d)` |
| RESI | `Resi($close,d)/$close` |
| MAX | `Max($high,d)/$close` |
| MIN | `Min($low,d)/$close` |
| QTLU | `Quantile($close,d,0.8)/$close` |
| QTLD | `Quantile($close,d,0.2)/$close` |
| RANK | `Rank($close,d)` |
| RSV | `($close-Min($low,d))/(Max($high,d)-Min($low,d)+1e-12)` |
| IMAX | `IdxMax($high,d)/d` |
| IMIN | `IdxMin($low,d)/d` |
| IMXD | `(IdxMax($high,d)-IdxMin($low,d))/d` |
| CORR | `Corr($close, Log($volume+1), d)` |
| CORD | `Corr($close/Ref($close,1), Log($volume/Ref($volume,1)+1), d)` |
| CNTP | `Mean($close>Ref($close,1), d)` |
| CNTN | `Mean($close<Ref($close,1), d)` |
| CNTD | `CNTP_d - CNTN_d` |
| SUMP | `Sum(Greater($close-Ref($close,1),0),d)/(Sum(Abs($close-Ref($close,1)),d)+1e-12)` |
| SUMN | `Sum(Greater(Ref($close,1)-$close,0),d)/(Sum(Abs($close-Ref($close,1)),d)+1e-12)` |
| SUMD | `SUMP_d - SUMN_d` |
| VMA | `Mean($volume,d)/($volume+1e-12)` |
| VSTD | `Std($volume,d)/($volume+1e-12)` |
| WVMA | `Std(Abs($close/Ref($close,1)-1)*$volume,d)/(Mean(Abs($close/Ref($close,1)-1)*$volume,d)+1e-12)` |
| VSUMP | `Sum(Greater($volume-Ref($volume,1),0),d)/(Sum(Abs($volume-Ref($volume,1)),d)+1e-12)` |
| VSUMN | `1 - VSUMP_d` |
| VSUMD | `VSUMP_d - VSUMN_d` |

**标签**（[handler.py L148-L158](https://github.com/microsoft/qlib/blob/54355232463878d2eebb91fe0ee5fa7fa1f5976c/qlib/contrib/data/handler.py#L148-L158)）：

```text
LABEL0 = Ref($close, -2) / Ref($close, -1) - 1
```

刻意采用 **T+1 买入 → T+2 卖出**而非 T→T+1，因为 A 股当日买入不可卖出（[官方文档说明](https://github.com/microsoft/qlib/blob/54355232463878d2eebb91fe0ee5fa7fa1f5976c/docs/component/data.rst#L488)）。

**切分与模型**：train 2008-01-01→2014-12-31，valid 2015→2016，test 2017-01-01→2020-08-01。`LGBModel`：`loss=mse`、`learning_rate=0.2`、`max_depth=8`、`num_leaves=210`、`lambda_l1=205.6999`、`lambda_l2=580.9768`、`colsample_bytree=0.8879`、`subsample=0.8789`。

**组合构建**：`TopkDropoutStrategy`，`topk=50`、`n_drop=5`——维持 50 只持仓，每次再平衡卖出预测分最差的 5 只、买入最好的 5 只新股票；现金等分到买入名单（`value = cash * risk_degree / len(buy)`，[signal_strategy.py L267-L270](https://github.com/microsoft/qlib/blob/54355232463878d2eebb91fe0ee5fa7fa1f5976c/qlib/contrib/strategy/signal_strategy.py#L267-L270)）。日度信号、日度 top-k/drop-n 再平衡。

**回测配置**：账户 ¥100,000,000；基准 `SH000300`；`limit_threshold=0.095`；`deal_price=close`；`open_cost=0.0005`；`close_cost=0.0015`；`min_cost=5`。

**作者报告基准**（[benchmarks README](https://github.com/microsoft/qlib/blob/54355232463878d2eebb91fe0ee5fa7fa1f5976c/examples/benchmarks/README.md#L20-L45)，LightGBM/Alpha158/CSI300，20 种子均值）：

| IC | Rank IC | 年化收益 | IR | 最大回撤 |
|---|---|---|---|---|
| 0.0448 | 0.0469 | 9.01% | 1.0164 | −10.38% |

这是**研究基线**：作者自述资源有限、未充分精调，结果为工作流基准而非生产承诺；采集分析亦提示超参数看似调优、测试窗口单一。不得把 9.01% 当作收益预期。

## 适用场景

- A 股 CSI300 大盘成分池，流动性好、涨跌停制度明确；日度 ML 多因子选股研究。
- 作为可复现工作流模板（数据下载器、特征 handler、模型配置、回测配置齐全）与新模型/新特征的比较基线。
- 需要完整 qlib 数据管道（cn_data、成分历史、公司行动、涨跌停标志）；小市值池、其他市场或实盘部署前必须独立重验。

## 风险

- **过拟合与数据窥探**：超参数（lambda_l1=205.6999 等高精度数值）看似经过调优；测试仅 2017–2020 一段固定窗口；20 种子均值仍落在同一历史区间。qlib 基准是研究基线，不是 alpha 保证。
- **执行假设**：`deal_price=close` 收盘价成交、无实盘滑点模型；涨跌停仅以 `limit_threshold=0.095` 简化处理；真实成交可得性与价格可能显著偏离回测。
- **容量**：1 亿元账户、50 只持仓、日度 n_drop=5 轮换的冲击成本未建模；规模放大后换手成本侵蚀加剧。
- **数据风险**：成分股历史的幸存者偏差处理、复权口径、VWAP 字段质量都会影响特征与标签；标签依赖未来两日收盘价，数据对齐错误即前视泄漏。
- **模型风险**：MSE 回归对极端收益敏感；同一算子多窗口特征高度共线；市场 regime 切换（如 2015 异常波动）下模型失效。
