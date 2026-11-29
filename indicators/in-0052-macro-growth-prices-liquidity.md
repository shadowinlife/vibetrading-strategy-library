---
id: in-0052
type: indicator
title: 宏观增长、物价与流动性差值系列（datahub GDP/流动性/物价/消费/工业/杠杆率环比族，21 key）
status: candidate
markets: [ashare]
asset_classes: [macro, equity]
horizon: 月度/季度统计（日频尺度点，前向填充推断），中期宏观观察
related: [in-0002, in-0037, in-0071]
formula: |
  GDP（4 key）：real_gdp_yoy=实际gdp季度值同比(%)；normal_gdp_yoy=名义gdp当年累计同比(%)
  （registry 定义：本期累计值÷上年同期累计值−1，非单季同比）；nominal_gdp=名义gdp当年累计值(亿元)；
  m2_divide_gdp=M2/GDP（description 为 null，语义按 name 推断，单位未声明）。
  流动性差值（4 key）：m2_yoy_afres_yoy=M2同比−社融同比；m2_yoy_nominal_gdp_yoy=M2同比−名义gdp当年累计同比；
  m1_minus_ppi=M1同比−PPI同比；m2_yoy_cpi_yoy=M2同比−CPI同比（均为百分点差值）。
  市场估值（1 key）：free_float_market_cap_divide_m2=全部A股自由流通市值/M2(%)（站点俗称"牛市体温计"）。
  物价（3 key）：ppi_yoy=中国ppi同比(%)；cpi_yoy=中国cpi同比(%)；ppi_cpi=PPI同比−CPI同比（剪刀差）。
  消费（4 key）：accumulated_rscg_yoy=社会消费品零售总额累计增长(%)；b3 补录 accumulated_rscg=社会消费品零售总额累计值(亿元)、
  accumulated_rscg_sl=社会消费品零售总额当期值(亿元)、rscg_yoy=社会消费品零售总额同比增长(%)（窗口未实测）。
  流动性差值 b3 补录（1 key）：m1_minus_m2=m1-m2（name 原值；M1同比−M2同比剪刀差推断，与 in-0037 m1_yoy/m2_yoy 自算可核对）。
  物价 b3 补录（1 key）：ppi_ppirm_yoy=中国ppi同比(%)-中国ppirm同比(%)（PPI−PPIRM 剪刀差，上游购进价格相对出厂价）。
  工业生产 b3 补录（1 key）：cement_production_yoy=水泥产量同比增长(%)（实物量指标，地产链交叉印证）。
  宏观杠杆率环比 b3 补录（2 key）：cn_household_lr_mom_change=居民部门宏观杠杆率环比变化、
  cn_general_government_r_mom_change=政府部门宏观杠杆率环比变化（NIFD 口径，原始来源国家资产负债表研究中心；水平值 vip 族见 in-0071）。
data_source: |
  legulegu data-hub 聚合探针端点 POST /api/get-aggregation-data/preview?token=<MD5(当天 YYYY-MM-DD)>，
  须带 X-CSRF-TOKEN 头（取法见 ACCESS.md），body {"requestedDataKeys":[...]}（每批 ≤20 key）；
  响应 xAxis/series/yAxisNames 与 keys 顺序对齐。本族 chartKey（=series_id 原值）共 21 key，显式列表：
  real_gdp_yoy、normal_gdp_yoy、nominal_gdp、m2_divide_gdp、m2_yoy_afres_yoy、m2_yoy_nominal_gdp_yoy、
  m1_minus_ppi、m2_yoy_cpi_yoy、free_float_market_cap_divide_m2、ppi_yoy、cpi_yoy、ppi_cpi、accumulated_rscg_yoy；
  b3 补录显式 8 key（pass2 精审 free_json，窗口未实测，无 window_facts 记录）：m1_minus_m2、ppi_ppirm_yoy、
  accumulated_rscg、accumulated_rscg_sl、rscg_yoy、cement_production_yoy、cn_household_lr_mom_change、
  cn_general_government_r_mom_change
  （不用 m2_*/m1_*/*gdp* 等宽 glob：会误命中 in-0037 的 m2_yoy/m1_yoy 与 us_* 美国系列）。
  频率与窗口以 2026-11-28 preview 审计实测（sheet/window_facts.json）为准，按 key 分组：
  - GDP（日频尺度，246.9 点/年≈交易日尺度）：real_gdp_yoy、normal_gdp_yoy、nominal_gdp、m2_divide_gdp
    各 4421 点 2008-12-31→2026-11-27。GDP 本体为季度/月度统计，推断按日频尺度前向填充，须采样核实。
  - 流动性差值（16.5 点/年，混合/不规则密度，不得断言单一频率）：m2_yoy_afres_yoy、m2_yoy_nominal_gdp_yoy、
    m1_minus_ppi、m2_yoy_cpi_yoy 各 1193 点 1954-07-31→2026-11-30。
    **异常起点**：1954 早于中国 M2/社融统计实际存在年代（回填/占位推断）；
    **异常末端**：2026-11-30 晚于审计日 2026-11-28，为未来月末，前向填充占位推断。
  - 市场估值（日频尺度，251.0 点/年）：free_float_market_cap_divide_m2 1600 点 2020-04-30→2026-09-14。
  - 物价（日频尺度，253.5 点/年）：ppi_yoy、cpi_yoy、ppi_cpi 各 5480 点 2005-01-31→2026-09-15。
    本体月度统计，推断按日频尺度前向填充，须采样核实。
  - 消费（日频尺度，246.5 点/年）：accumulated_rscg_yoy 4833 点 2007-01-31→2026-09-10。月度统计前向填充推断。
  本族无整组停更 key，但末端普遍滞后审计日 2026-11-28（物价 2026-09-15、消费 2026-09-10、市场估值 2026-09-14）。
  **口径断点**：m1_minus_ppi 含 M1，2025-01 M1 修订口径（ACCESS.md），新旧不可直接拼接（cross-ref in-0037）；
  社融统计范围 2023-01 调整（registry description），PPI 定期轮换基期（registry description）。
  原始来源：GDP/CPI/PPI/社零来自国家统计局，M2/社融来自中国人民银行（转引，站点未声明转引路径）。
  ClickHouse 映射：legulegu.series，datahub 系列 series_id=chartKey 原值（如 m2_yoy_afres_yoy、cpi_yoy），
  与产品页端点族的 <endpoint_slug>:<param>:<field> 约定不同（ch-legulegu-sync 管道建设中，仅引用约定）。
computation: |
  1. 按 ACCESS.md 配方取会话 cookie 与 _csrf（GET /stockdata/a-ttm-lyr 取 meta），token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)；
  2. POST preview，requestedDataKeys 按 ≤20 key/批 分批（本族 21 key 分 2 批），限速 ≤1 请求/3 秒；
  3. 解析 xAxis/series，series 与 keys 顺序对齐；restrict=true 表示无权限（本族已审计 free_json）；
  4. 按 GDP/流动性/市场估值/物价/消费分组落库，附 chartKey、窗口起点/末端与频率标签（日频尺度前向填充待核/混合密度）；
  5. 日频尺度组先采样核实是否月度/季度值前向填充，再决定日度分析可用性；流动性组剔除 1954 回填段与未来月末占位点；
  6. m1_minus_ppi 在 2025-01 处打口径断点标记，新旧分段分析，不得拼接；社融差值注意 2023-01 统计范围调整；
  7. 输出附数据日期、末端滞后与口径断点说明。
unit: 同比/累计增长为 %；nominal_gdp 为亿元；差值系列（m2_yoy_afres_yoy/m2_yoy_nominal_gdp_yoy/m1_minus_ppi/m2_yoy_cpi_yoy/ppi_cpi）为百分点；free_float_market_cap_divide_m2 为 %；m2_divide_gdp 为比值（倍或 % 未声明，推断）。
sources:
  - title: 乐咕乐股网：数据中心 data-hub（GDP/流动性/物价/消费/工业/杠杆率环比族 21 key（b2 13 key 实测窗口 + b3 pass2 新 8 key 窗口未实测））
    url: https://www.legulegu.com/stockdata/data-hub
    date: 2026-11-29
  - title: 国家统计局（GDP/CPI/PPI/社零原始来源；转引，站点未声明转引路径）
    url: https://www.stats.gov.cn/
    date: 2026-11-29
  - title: 中国人民银行（M2/社融原始来源；转引，站点未声明转引路径）
    url: http://www.pbc.gov.cn/
    date: 2026-11-29
  - title: 国家资产负债表研究中心 NIFD（b3 补录杠杆率环比 2 key 原始来源，description 明示；转引，站点未声明转引路径）
    url: http://www.nifd.cn/
    date: 2026-11-29
intended_use: 宏观增长（GDP/社零）、物价（CPI/PPI）与流动性差值（M2−社融/M2−名义GDP/M1−PPI/M2−CPI）的中期观察，供股市宏观环境与剩余流动性判断（与 in-0002 巴菲特指标、in-0037 货币社融增速互补）。
limitations: |
  candidate 未验证。preview 窗口因 key 而异（4421/1193/1600/5480/4833 点五组），不是全历史；
  末端滞后：物价 2026-09-15、消费 2026-09-10、市场估值 2026-09-14、GDP 2026-11-27（审计日 2026-11-28）。
  流动性组 16.5 点/年为混合/不规则密度，不得断言单一频率；1954-07-31 起点早于中国 M2/社融统计实际存在年代
  （回填/占位推断），末端 2026-11-30 晚于审计日为未来月末（前向填充占位推断），均须采样核实。
  日频尺度点推断为月度/季度统计前向填充，未采样核实前不得当日度信号。
  m1_minus_ppi 含 2025-01 M1 修订口径断点（新旧不可拼接）；社融 2023-01 统计范围调整；PPI 基期轮换。
  b3 补录（2026-11-29）：8 新 key 窗口未实测，停更/滞后以实测为准；社零累计值/当期值/同比三口径不得混用；
  杠杆率环比 2 key 为 NIFD 口径（原始来源国家资产负债表研究中心），与 in-0071 水平值 vip 族组合须对齐窗口；
  m1_minus_m2 含 2025-01 M1 修订口径断点（同 m1_minus_ppi）。
  m2_divide_gdp description 为 null（语义按 name 推断）；自由流通市值/M2 与 in-0002 巴菲特指标（市值/GDP，
  分母用上年度 GDP）分母不同不可互换；站点"突破15%后快速下跌"为站点描述主张，未在本库验证。
  站点免责声明：数据来自第三方自动采集，不保证准确。
created: 2026-11-29
updated: 2026-11-29
---

# 宏观增长、物价与流动性差值系列（datahub GDP/流动性/物价/消费族）

## 口径说明

- 覆盖（显式列表，机械匹配 registry free_json key）：GDP 4 key（`real_gdp_yoy`、`normal_gdp_yoy`、`nominal_gdp`、`m2_divide_gdp`）+ 流动性差值 4 key（`m2_yoy_afres_yoy`、`m2_yoy_nominal_gdp_yoy`、`m1_minus_ppi`、`m2_yoy_cpi_yoy`）+ 市场估值 1 key（`free_float_market_cap_divide_m2`）+ 物价 3 key（`ppi_yoy`、`cpi_yoy`、`ppi_cpi`）+ 消费 1 key（`accumulated_rscg_yoy`）+ b3 补录 8 key（`m1_minus_m2`、`ppi_ppirm_yoy`、`accumulated_rscg`、`accumulated_rscg_sl`、`rscg_yoy`、`cement_production_yoy`、`cn_household_lr_mom_change`、`cn_general_government_r_mom_change`，窗口未实测），共 **21 key**。不用 `m2_*`/`*gdp*` 宽 glob（会误命中 in-0037 的 `m2_yoy`/`m1_yoy` 与 `us_*` 美国系列）。
- 定义按 registry name/description 原值：normal_gdp_yoy 为**当年累计同比**（本期累计÷上年同期累计−1，非单季同比）；real_gdp_yoy 为实际 GDP 季度值同比；m2_divide_gdp description 为 null（语义按 name 推断）；free_float_market_cap_divide_m2 = 全部A股自由流通市值/M2，站点俗称"牛市体温计"。
- 窗口分组（2026-11-28 preview 审计实测，频率按点数/年推断）：

| 窗口组 | key | points | first→last | 频率推断 |
| --- | --- | --- | --- | --- |
| GDP | real_gdp_yoy、normal_gdp_yoy、nominal_gdp、m2_divide_gdp | 4421 | 2008-12-31→2026-11-27 | 246.9 点/年≈交易日尺度；季度/月度统计按日频尺度前向填充（推断，须采样核实） |
| 流动性差值 | m2_yoy_afres_yoy、m2_yoy_nominal_gdp_yoy、m1_minus_ppi、m2_yoy_cpi_yoy | 1193 | 1954-07-31→2026-11-30 | 16.5 点/年，混合/不规则密度，不得断言单一频率，推断待核 |
| 市场估值 | free_float_market_cap_divide_m2 | 1600 | 2020-04-30→2026-09-14 | 251.0 点/年 → 日频尺度 |
| 物价 | ppi_yoy、cpi_yoy、ppi_cpi | 5480 | 2005-01-31→2026-09-15 | 253.5 点/年；月度统计按日频尺度前向填充（推断，须采样核实） |
| 消费 | accumulated_rscg_yoy | 4833 | 2007-01-31→2026-09-10 | 246.5 点/年；月度统计前向填充（推断） |

- **异常起点/末端（必须写明）**：流动性组 1954-07-31 起点早于中国 M2/社融统计实际存在年代（回填/占位推断）；末端 2026-11-30 晚于审计日 2026-11-28，为未来月末，前向填充占位推断。
- **口径断点**：m1_minus_ppi 含 M1，2025-01 M1 修订口径（ACCESS.md），新旧不可直接拼接（cross-ref in-0037）；社融统计范围 2023-01 调整、PPI 定期轮换基期（registry description 原值提示）。
- 命名陷阱：`normal_gdp_yoy`（名义）与 `real_gdp_yoy`（实际）勿混；`m2_yoy_afres_yoy` 的 afres=社融（aggregate financing to real economy stock，推断）；`ppi_cpi` 是差值不是比值。
- ClickHouse 映射：`legulegu.series`，series_id=chartKey 原值（`m2_yoy_afres_yoy`、`cpi_yoy`…；datahub 约定，与产品页 `<endpoint_slug>:<param>:<field>` 不同，管道建设中仅引用约定）。

## 计算步骤

1. 按 ACCESS.md 配方建立会话（浏览器 UA GET 页面取 cookie，GET /stockdata/a-ttm-lyr 取 _csrf meta），token=MD5(当天日期)。
2. POST `/api/get-aggregation-data/preview`，带 X-CSRF-TOKEN 头，13 key 一批（≤20/批），限速 ≤1 请求/3 秒。
3. 按 keys 顺序对齐 series 与 xAxis；restrict=true 即无权限（本族已审计 free_json）；检查末端日期（物价/消费/市场估值滞后审计日约 2.5 个月）。
4. 按五组分别存储，频率标签随 key 落库（日频尺度前向填充待核/混合密度）。
5. 日频尺度组采样核实是否月度/季度值前向填充；流动性组剔除 1954 回填段与 2026-11-30 未来月末占位点后再分析。
6. m1_minus_ppi 在 2025-01 打口径断点标记，分段分析不拼接；社融差值标注 2023-01 范围调整。
7. 输出附 chartKey、区间、数据日期、末端滞后与口径断点说明。

## 解读注意

- 流动性差值（M2−社融/M2−名义GDP/M1−PPI/M2−CPI）是剩余流动性/活化资金的代理（解读，标注推断）：差值扩大常被解读为资金淤积于金融体系、活化不足；registry description 明示"不能直接等同于银行体系淤积资金""不能单独作为股市看多/看空信号"，须与利率、信贷、融资需求合看。
- M1−PPI 差值含 2025-01 M1 口径断点，跨断点比较无效；PPI−CPI 剪刀差反映上游利润挤压（通用解读标注）：PPI 相对 CPI 走强时上游利润占优、下游成本承压，反之亦然，须结合行业结构与成本传导。
- 自由流通市值/M2 与 in-0002 巴菲特指标（市值/GDP，分母用上年度 GDP）分母不同，不可互换；站点描述"历史上突破15%后市场往往在调整期快速下跌"是站点主张（candidate，未在本库验证），只作线索不作阈值定论。
- cpi_yoy/ppi_yoy 的历史分位只表示读数在自身历史中的位置（registry description 原值），通胀对股市的影响取决于需求/供给冲击与政策环境，不存在固定利多利空方向。
- 日频尺度点若为前向填充，日度"变化"多为填充伪影，不得当日度信号；宏观统计本身滞后发布，末端滞后叠加发布滞后，择时可用性有限。
- 本条目 candidate，引用须标注未验证；preview 窗口不是全历史，长周期分析须另取全量并核实口径。
