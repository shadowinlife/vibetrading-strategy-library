---
id: in-0011
type: indicator
title: 十年期国债收益率倒数与A股PE中位数（china-10-year-bond-yield-data）+ datahub 中国国债/LPR/信用利差族
status: candidate
markets: [ashare]
asset_classes: [equity, bond, index]
horizon: 月频序列，中长期股债轮动参考
related: [in-0009, in-0010, kn-0003, in-0072]
formula: |
  reciprocalRate = 100 / debtInterestRate（10年期国债收益率的倒数，视为"合理市盈率"参考线）
  marketPe = A股市盈率中位数（全A口径，推断）
  hs300PeMiddle = 沪深300市盈率中位数（早期行为 0.0 = 缺失）
  验证：100/4.9=20.408163 与样本 reciprocalRate 一致；100/2.873=34.806822 一致
data_source: |
  legulegu 端点 /stockdata/china-10-year-bond-yield-data?token=（china-10-year-bond-yield 页，jQuery 族）。
  频率：月频（实测 263 点，2005-01-31→2026-11-27，月末采样）。
  字段：debtInterestRate（10年期国债收益率，%）/reciprocalRate/marketPe/hs300PeMiddle。
  样本 2005-01-31：debtInterestRate=4.9、reciprocalRate=20.4082、marketPe=27.36、hs300PeMiddle=0.0（缺失）；
  2021-08-30：debtInterestRate=2.873、reciprocalRate=34.8068、marketPe=33.6、hs300PeMiddle=25.52。
  页面 meta（2026-11-27）：A股市盈率中位数 31.77，10年国债收益率 1.597。
  ClickHouse 映射：legulegu.series，无参数端点 param 段为 -（占位，不省略），series_id 如
  china-10-year-bond-yield-data:-:debtInterestRate（ch-legulegu-sync 管道并行建设中，仅引用约定）。
  datahub 中国利率/债券族（2026-11-29 b2 补录 13 key + b3 pass2 新增 9 key，共 22 key）：POST /api/get-aggregation-data/preview?token=
  （X-CSRF-TOKEN 头，≤20 key/批），series_id=chartKey 原值。窗口（window_facts.json 实测）：
  - 中国国债收益率曲线（b2 实测 5 key + b3 pass2 新增 7 key，共 12 key）：
    b2 实测：cn_treasury_yield_m2、cn_treasury_yield_m3、cn_treasury_yield_m6、cn_treasury_yield_y5、cn_treasury_yield_y7
    （2月/3月/6月/5年/7年期），各 4991 点 2006-09-27→2026-09-14（250 点/年≈日频）。
    b3 新增（pass2 精审 free_json，窗口未实测，无 window_facts 记录，以 preview 实测为准）：
    cn_10y_treasury_yield（10年期）、cn30y（30年期）、cn_treasury_yield_m1（1月期）、cn_treasury_yield_m9（9月期）、
    cn_treasury_yield_y1（1年期）、cn_treasury_yield_y2（2年期）、cn_treasury_yield_y3（3年期）。
    10年期本体与产品页 debtInterestRate（月频）为两条路径，数值须交叉核对；期限利差/倒数 vip 子集（cn10y1ydif 等 6 key）见 in-0072。
  - PE 中位数 − 国债倒数差值：a_middle_ttm_pe_minus_1_divide_cn_10y（全a滚动PE中位数−1/10年国债利率）、
    a_middle_lyr_pe_minus_1_divide_cn_10y（全a静态PE中位数−1/10年国债利率），各 8199 点 1972-03-31→2026-11-27
    （150 点/年混合密度，1972 异常起点回填推断）；zzhl_lyr_pe_minus_1_divide_cn_10y（中证红利静态PE中位数−1/10年国债利率），
    7209 点 1996-07-24→2026-11-27（237.6 点/年≈日频）。此三 key 是本条目"PE vs 利率倒数"比较的现成差值序列（站点已算好）。
  - **命名陷阱：shibor_1year/shibor_5year 的 registry name 实为 LPR 贷款市场报价利率（1年期/5年期以上），不是 Shibor**。
    各 6200 点 2001-02-28→2026-10-16（241.9 点/年≈日频尺度；LPR 月度报价，前向填充推断待核；
    2001 起点早于 LPR 形成机制，早期为贷款基准利率回填推断）。原始来源：全国银行间同业拆借中心（LPR 受权公布）。
  - b3 新增实际利率差值（pass2 精审 free_json，窗口未实测）：lpr_minus_cpi_yoy（lpr1年期利率−cpi同比）、
    5_year_lpr_minus_cpi_yoy（lpr5年期利率−cpi同比），百分点差值（推断）；名义 LPR−CPI 同比为站点黑盒计算，
    CPI 口径（同比/月度）未声明，使用前须核实；LPR 口径陷阱同上（shibor_* 实为 LPR）。
  - 信用利差：enterprise_cn_treasury_yield_margin（AA企业债10年期−国债10年期）、
    enterprise_cn_treasury_yield_margin_aaa（AAA企业债10年期−国债10年期），各 1600 点 2020-04-30→2026-09-14（251 点/年≈日频尺度）。
  - y10_bond_etf（十年国债ETF 511260 同比%），8199 点 1972-03-31→2026-11-27（150 点/年混合密度；
    511260 上市远晚于 1972，早期回填/占位推断，须核实）。
computation: |
  1. GET /stockdata/china-10-year-bond-yield-data?token=<MD5(当天 YYYY-MM-DD)>；
  2. 解析月频序列；hs300PeMiddle=0.0 的行按缺失处理，不得当作真实零值；
  3. 比较 marketPe 与 reciprocalRate：低于参考线 = 股市相对低估（站点口径）；
  4. 差值/比值序列自行构建，历史分位注明窗口；
  5. 输出附区间、缺失处理与数据日期。
unit: debtInterestRate 为 %；reciprocalRate/marketPe/hs300PeMiddle 为倍（PE 量纲）。
sources:
  - title: 乐咕乐股网：十年期国债利率倒数与A股PE中位数走势（china-10-year-bond-yield）
    url: https://www.legulegu.com/stockdata/china-10-year-bond-yield
    date: 2026-11-28
  - title: 乐咕乐股网：数据中心 data-hub（中国国债/LPR/信用利差/PE倒数差值/国债ETF 22 key（b2 13 + b3 pass2 新 9，新 key 窗口未实测）；shibor_* 实为 LPR）
    url: https://www.legulegu.com/stockdata/data-hub
    date: 2026-11-29
  - title: 全国银行间同业拆借中心：LPR 贷款市场报价利率（datahub shibor_1year/shibor_5year 的原始来源，转引，站点未声明转引路径）
    url: https://www.chinamoney.com.cn/
    date: 2026-11-29
intended_use: 经典股债轮动参考：以国债收益率倒数为"合理PE"锚，判断 A 股整体相对利率水平的高估/低估。
limitations: |
  candidate 未验证。月频（非日频），短期择时滞后；hs300PeMiddle 早期行恒 0.0（缺失），
  2005 年起始段不可用；marketPe 的全A口径与中位数计算规则未随接口声明（页面文案称 PE 中位数）。
  "利率倒数=合理PE"隐含盈利收益率与国债收益率直接可比的假设，忽略股权风险溢价与盈利增长，
  低利率环境下参考线被动抬升，会把"利率低"误读为"股票便宜"。
  datahub 补录（2026-11-29 b2/b3）：22 key，其中 b2 13 key 为 preview 审计免费窗口非全历史，b3 新增 9 key（曲线 7 + LPR−CPI 2）窗口未实测（无 window_facts 记录），以实测为准；shibor_* 实为 LPR（命名陷阱，以 name 为准）；
  8199 点组 1972 起点、y10_bond_etf 早期段为回填/占位推断须核实；LPR 2019-08 形成机制改革前后口径不同（通用知识标注推断）；
  信用利差仅 AA/AAA 两档，低评级利差不可得；差值序列（PE−倒数）为站点黑盒计算，窗口/口径未声明。
  站点免责声明：第三方自动采集不保证准确。
created: 2026-11-28
updated: 2026-11-29
---

# 十年期国债收益率倒数与A股PE中位数

## 口径说明

- 站点口径（页面说明文字）：利率倒数可视为市场"合理市盈率"参考线；A股PE中位数低于利率倒数时股市相对低估，反之高估；自称"经典的股债轮动量化分析工具"。
- 字段关系已用样本验证：reciprocalRate = 100/debtInterestRate（4.9→20.4082；2.873→34.8068）。
- marketPe 为 A 股 PE 中位数（页面 meta 2026-11-27 读数 31.77）；hs300PeMiddle 为沪深300 PE 中位数，早期行 0.0 是缺失不是零。
- 频率以接口日期序列为准：**月频**（263 点，2005-01-31→2026-11-27）。
- ClickHouse 映射：`legulegu.series`，series_id=`china-10-year-bond-yield-data:-:<field>`（无参数端点 param 段为 -（占位，不省略）；管道建设中，仅引用约定）。
- **datahub 中国利率/债券族（2026-11-29 b2 补录 13 key + b3 pass2 新增 9 key，共 22 key）**：series_id=chartKey 原值。国债收益率曲线 b2 实测 cn_treasury_yield_m2/m3/m6/y5/y7（各 4991 点 2006-09-27→2026-09-14，日频）+ b3 新增 cn_10y_treasury_yield、cn30y、cn_treasury_yield_m1/m9/y1/y2/y3（窗口未实测）；PE中位数−国债倒数差值 a_middle_ttm/lyr_pe_minus_1_divide_cn_10y（各 8199 点 1972→2026-11-27）、zzhl_lyr_pe_minus_1_divide_cn_10y（7209 点 1996→2026-11-27）——本条目比较逻辑的现成差值序列；信用利差 enterprise_cn_treasury_yield_margin/_aaa（AA/AAA企业债10年−国债10年，各 1600 点 2020-04-30→2026-09-14）；y10_bond_etf（十年国债ETF 511260 同比，8199 点 1972→2026-11-27，早期回填推断）；b3 新增实际利率差值 lpr_minus_cpi_yoy/5_year_lpr_minus_cpi_yoy（LPR−CPI 同比，窗口未实测）。期限利差/倒数 vip 子集见 in-0072。
- **命名陷阱（必须写明）**：shibor_1year/shibor_5year 实为 **LPR**（1年期/5年期以上，name 明示），不是 Shibor；各 6200 点 2001-02-28→2026-10-16，月度报价前向填充推断，2001 起点为贷款基准利率回填推断。原始来源全国银行间同业拆借中心。引用时以 name 为准，不得按 key 字面当 Shibor 用。

## 计算步骤

1. 带当天 token 请求端点，解析月频序列。
2. hs300PeMiddle=0.0 按缺失剔除。
3. 计算 marketPe − reciprocalRate（或比值）序列。
4. 自算历史分位，注明窗口。
5. 输出附区间、缺失说明与数据日期。

## 解读注意

- 参考线随利率下行被动抬升：2005 年 20.4 倍 → 2021 年 34.8 倍，同一 PE 在不同利率环境下结论相反——这是机制不是信号。
- 忽略股权风险溢价：盈利收益率与国债收益率直接可比只在"股票=永续债"假设下成立，成长性与风险补偿被抹掉。
- 月频滞后；与日频股债利差（in-0009）/ERP（in-0010）组合时注意频率对齐。
- 站点"低估/高估"措辞是相对参考线的描述，不构成买卖建议；本条目 candidate，引用须标注未验证。
