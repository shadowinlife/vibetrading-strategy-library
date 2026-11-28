---
id: in-0001
type: indicator
title: 行业 PE/PB/股息率及其历史分位
status: validated
vt_artifact_id: art_859dfc5c8a58
markets: [ashare, hk, us]
asset_classes: [equity]
horizon: 日度计算，中长期解读
related: [kn-0003]
formula: |
  PE_静态 = Σ(成分股总市值) / Σ(成分股年度报告净利润)
  PE_TTM = Σ(成分股总市值) / Σ(成分股滚动四季净利润)
  PB = Σ(成分股总市值) / Σ(成分股最新一期财报净资产)
  股息率 = Σ(成分股近 12 个月现金分红) / Σ(成分股总市值)
  历史分位 = 当前值在过去 N 年日度序列中的百分位排名（0–100%）
data_source: |
  A 股：镜像环境 ClickHouse ashare 库 stk_factor_pro（日度 pe/pb/股息率等因子字段），
  或 VT 财务工具（get_financial_statements / get_fundamentals）取财报自行聚合；
  港美股：yfinance 等免费源（Ticker 财务与市值字段）自行聚合。
  展示口径参考 legulegu 申万行业一览（中证指数计算法，剔除亏损及暂停上市样本）。
  legulegu datahub 现成行业估值系列（2026-11-29 b2 补录，中证行业口径，非申万）：
  POST /api/get-aggregation-data/preview?token=（X-CSRF-TOKEN 头，≤20 key/批），chartKey glob zz_pe_*、zz_dv_*，共 10 key。
  **命名陷阱：zz_dv_* 的 registry name 是市净率(pb)不是股息率**（dv 字面误导，以 name 为准）。
  覆盖：zz_pe_10/zz_dv_10（能源）、zz_pe_06/zz_dv_06（金融地产）、zz_pe_30/zz_dv_30（主要消费）、
  zz_pe_25/zz_dv_25（可选消费）、zz_dv_35（医药卫生，仅 PB）、zz_dv_45（信息技术，仅 PB）；
  zz_pe 为滚动市盈率(pe)。窗口（window_facts.json 实测）：10 key 均 174 点 2011-05-31→2026-10-31，
  11.3 点/年≈月频（月末采样）。行业分类为中证行业（站点 name 明示），与本条目主口径申万行业不同，数值不可直接互换。
  ClickHouse 映射：legulegu.series，datahub 系列 series_id=chartKey 原值（如 zz_pe_10、zz_dv_06；
  与产品页 <endpoint_slug>:<param>:<field> 约定不同；ch-legulegu-sync 管道并行建设中，仅引用约定）。
computation: |
  1. 确定行业分类与成分股（A 股用申万一级/二级/三级；港美股用 GICS 或自定义行业）；
  2. 按日聚合成分股总市值、净利润（年报/TTM）、净资产、近 12 个月现金分红；
  3. 按整体法公式计算行业 PE/PB/股息率，剔除亏损与暂停上市样本（PE 口径）；
  4. 对每个指标取过去 N 年（如 10 年）日度序列，计算当前值的百分位排名；
  5. 输出 行业 × 指标 × 当前值 × 历史分位 表，附数据覆盖区间与成分股数量。
unit: PE/PB 为倍（无量纲）；股息率与历史分位为 %。
thresholds: 历史分位 >80% 视为历史高估区，<20% 视为历史低估区（经验参考，未验证）。
sources:
  - title: 乐咕乐股网：申万行业滚动市盈率、静态市盈率、市净率、股息率及历史百分位一览
    url: https://www.legulegu.com/stockdata/sw-industry-overview
    date: 2026-11-25
  - title: 乐咕乐股网：申万行业市盈率/市净率计算说明（以传媒行业页为例，中证指数计算法）
    url: https://legulegu.com/stockdata/sw-industry-2021?industryCode=801760.SI
    date: 2026-11-25
  - title: 乐咕乐股网：数据中心 data-hub（中证行业 zz_pe_*/zz_dv_* 10 key，2026-11-28 逐 key preview 审计 free_json；zz_dv 实为 PB）
    url: https://www.legulegu.com/stockdata/data-hub
    date: 2026-11-29
intended_use: 行业估值贵贱与历史位置的标准化度量，供 kn-0003（估值分位均值回归）与行业比较/选股过滤使用。
limitations: 已验证（2026-11-26，A 股银行业完整样本，整体法口径可稳定计算且数值可信）：免费源历史深度限制——cninfo 行业 PE 历史仅回溯至 2023-12，分位窗口为约 3 年月度采样（35 点），非条目建议的 10 年日度，分位值对窗口敏感（当前 97.14% 是短窗口读数）；样本仅覆盖 A 股银行业（38 只名称含"银行"的 A 股，与 cninfo"货币金融服务"45 家口径略有差异），港美股行业聚合未做；PE_TTM 历史序列不可得，分位基于静态 PE 序列；整体法受大权重股影响；亏损剔除口径影响可比性；中证法与申万法结果有差异；本样本用 cninfo/腾讯/sina 免费源而非 ClickHouse 主路径。datahub 补录（2026-11-29）：zz_pe_*/zz_dv_* 为中证行业口径（非申万），preview 窗口 174 点 2011-05-31→2026-10-31 非全历史，月频滞后；zz_dv_* 实为 PB（命名陷阱）；医药卫生/信息技术仅 PB 无 PE key；candidate 级补充来源，未独立复验。
evidence:
  - summary: "银行业完整样本（2026-11-26 实时）：整体法 PE_TTM=8.18、PB=0.67、股息率=4.10%（38 只 A 股银行，总市值 18.07 万亿元；PB 用 2026Q3 每股净资产×股本，股息率用近 12 个月已实施除息分红）；量纲与范围合理（银行股典型区间）"
    artifact: evidence/in-0001/results.json
    date: 2026-11-26
  - summary: "官方交叉核对：cninfo 货币金融服务静态 PE=8.07，公式复核 Σ总市值/Σ净利润=126678.74/15694.31=8.0716 一致；当前静态 PE 在 2023-12→2026-11 月度序列（35 点）中分位 97.14%（短窗口读数，如实标注）"
    artifact: evidence/in-0001/bank_pe_history_cninfo.csv
    date: 2026-11-26
created: 2026-11-25
updated: 2026-11-29
---

# 行业 PE/PB/股息率及其历史分位

## 口径说明

- **整体法（加权聚合）**：行业 PE = 成分股总市值之和 / 成分股净利润之和，而非个股 PE 的简单平均。legulegu 展示口径采用中证指数计算法：静态 PE 用年报净利润、TTM PE 用滚动四季净利润，统计时剔除亏损及暂停上市公司；PB 用最新一期财报净资产（仅 PB>0 有效样本）。该方法与申万指数自身计算法不同，数值会有差异（来源：legulegu 计算说明页）。
- **历史分位**：当前值在过去 N 年（常用 10 年）日度序列中的百分位排名。分位把绝对估值转化为相对自身历史的位置，缓解跨行业绝对估值不可比问题。
- **小样本警示**：成分股数 ≤5 的行业，估值易受单一个股影响，不建议参考（legulegu 口径提示）。
- **datahub 现成系列（2026-11-29 b2 补录）**：中证行业 PE/PB（zz_pe_*/zz_dv_*，10 key，月频 174 点 2011-05-31→2026-10-31）可直接取 preview 端点，series_id=chartKey 原值。**zz_dv_* 实为市净率 PB 不是股息率**（name 为准）；中证行业口径与申万不同，医药卫生/信息技术仅 PB。本条目主口径（申万整体法自算）不变，datahub 为补充现成来源。

## 计算步骤

1. 确定行业分类与成分股清单（A 股申万行业；港美股 GICS 或自定义）。
2. 取数：A 股优先镜像环境 ClickHouse `stk_factor_pro`（日度因子）或 VT 财务工具；港美股用 yfinance 等免费源。
3. 按日聚合总市值、净利润（年报/TTM）、净资产、分红，按公式计算整体法 PE/PB/股息率。
4. 对每个指标构建过去 N 年日度序列，计算当前值百分位。
5. 输出表格并附数据覆盖区间、成分股数量、剔除样本说明。

## 解读注意

- 高分位（>80%）提示未来收益承压（见 kn-0003），但不等于立即下跌；低分位可能是价值陷阱。
- 亏损股占比高的行业 PE 失真，改用 PB/股息率或正常化盈利。
- 行业分类修订、成分股大幅变动会使历史分位不可比。
- 分位窗口（5 年/10 年/全历史）选择敏感，报告时必须注明窗口。
- 本指标已于 2026-11-26 完成首轮独立计算复验（A 股银行业完整样本），status=validated；免费源分位窗口深度限制见 limitations。

## 验证记录（2026-11-26）

- **样本**：A 股银行业（腾讯全 A 快照中名称含"银行"的 38 只），整体法口径。
- **数据源**：腾讯全市场实时（总市值 zsz/PE_TTM，亿元）、sina 财务指标（2026Q3 每股净资产）、sina 分红明细（近 12 个月已实施除息）、cninfo 官方行业静态 PE（交叉核对+历史序列）。
- **结果**：PE_TTM=8.18、PB=0.67、股息率=4.10%；cninfo 静态 PE=8.07 与公式 Σ市值/Σ净利润=8.0716 一致；当前静态 PE 处约 3 年月度窗口 97.14% 分位（银行 2024–2026 估值抬升的合理读数）。
- **判定**：validated——可按整体法口径稳定计算、数值可信、与官方口径核对一致；窗口深度与行业覆盖局限见 limitations。证据：[evidence/in-0001/](../evidence/in-0001/)。
