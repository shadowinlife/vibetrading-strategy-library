---
id: in-0037
type: indicator
title: 中国货币供应与社融增速系列（datahub M1/M2/社融/人民币贷款及分项，8 key）
status: candidate
markets: [ashare]
asset_classes: [macro, money, credit]
horizon: 月频统计为主（政府债券/贷款核销返回日频尺度点），中期信用周期与流动性观察
related: [in-0011]
formula: |
  按 registry name 定义各序列（均为同比增速 %）：
  m1_yoy = 中国m1同比(%)（**2025-01 修订口径断点：新旧不可直接拼接**，ACCESS.md；m1_yoy 序列跨 2025-01 不可比）；
  m2_yoy = 中国m2同比(%)；
  afre_yoy = 社会融资规模增速(%)（社融存量同比，description 明示；2023-01 起部分机构纳入金融统计范围，
  历史比较应注意央行可比口径说明）；
  rmb_loan_yoy = 人民币贷款增速(%)（社融分项）；
  foreign_loan_yoy = 外币贷款（折合人民币）增速(%)（社融分项）；
  nfocb_yoy = 企业债券增速(%)（社融分项，key 缩写 nfocb 与 name 对照）；
  gb_yoy = 政府债券增速(%)（社融分项，key 缩写 gb 与 name 对照）；
  lwf_yoy = 贷款核销增速(%)（社融分项，key 缩写 lwf 与 name 对照）。
data_source: |
  legulegu data-hub 聚合探针端点 POST /api/get-aggregation-data/preview?token=<MD5(当天 YYYY-MM-DD)>，
  须带 X-CSRF-TOKEN 头（取法见 ACCESS.md），body {"requestedDataKeys":[...]}（每批 ≤20 key）；
  响应 xAxis/series/yAxisNames 与 keys 顺序对齐。本族 chartKey（=series_id 原值）共 8 key，显式列表：
  m1_yoy、m2_yoy、afre_yoy、rmb_loan_yoy、foreign_loan_yoy、nfocb_yoy、gb_yoy、lwf_yoy
  （m2_yoy* 会误匹配 m2_yoy_afres_yoy/m2_yoy_cpi_yoy/m2_yoy_nominal_gdp_yoy，故不用 glob）。
  频率与窗口以 2026-11-28 preview 审计实测（window_facts.json，与数据表一致）为准，按 key 分组：
  - 130 点组：m1_yoy、m2_yoy、afre_yoy，2016-01-31→2026-10-31，12.1 点/年 → 月频（≈12 月/年）。
    末端 2026-10-31 滞后审计日约 1 个月（10 月数据）。
  - 286 点组：rmb_loan_yoy，2003-01-31→2026-10-31，12.0 点/年 → 月频。末端滞后审计日约 1 个月。
  - 115 点组：foreign_loan_yoy、nfocb_yoy，2016-01-31→2025-07-31，12.1 点/年 → 月频。停更/滞后 2025-07。
  - 1805 点组：gb_yoy、lwf_yoy，2019-01-31→2026-09-09，237.3 点/年 → 日频尺度（≈250 交易日/年）；
    社融分项月度统计按日频尺度前向填充（推断，须采样核实）。末端 2026-09-09 滞后审计日约 2.5 个月。
  口径断点：M1 2025-01 修订口径（ACCESS.md：新旧不可直接拼接），m1_yoy 跨 2025-01 不可比；
  社融 2023-01 起部分机构纳入金融统计范围（description 明示），历史比较注意央行可比口径说明。
  ClickHouse 映射：legulegu.series，datahub 系列 series_id=chartKey 原值（如 m1_yoy、afre_yoy），
  与产品页端点族的 <endpoint_slug>:<param>:<field> 约定不同（ch-legulegu-sync 管道建设中，仅引用约定）。
computation: |
  1. 按 ACCESS.md 配方取会话 cookie 与 _csrf（GET /stockdata/a-ttm-lyr 取 meta），token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)；
  2. POST preview，requestedDataKeys 按 ≤20 key/批 分批（本族 8 key 一批），限速 ≤1 请求/3 秒；
  3. 解析 xAxis/series，series 与 keys 顺序对齐；restrict=true 表示无权限（本族已审计 free_json）；
  4. 各序列按 chartKey 落库，附窗口起点/末端与频率标签（月频/日频尺度前向填充待核/停更）；
  5. m1_yoy 跨 2025-01 分段处理，不得直接拼接新旧口径；社融跨 2023-01 比较须注明口径调整；
  6. 日频尺度点（gb_yoy/lwf_yoy）先采样核实是否月度前向填充再用于日度分析；
  7. M1-M2 剪刀差自算用 m1_yoy−m2_yoy（注意 M1 断点），输出附数据日期与末端滞后/停更说明。
unit: "%（同比增速）"
sources:
  - title: 乐咕乐股网：数据中心 data-hub（中国货币社融 8 key，2026-11-28 逐 key preview 权限审计 free_json）
    url: https://www.legulegu.com/stockdata/data-hub
    date: 2026-11-29
  - title: 中国人民银行（社融/信贷/货币供应原始发布机构；转引，站点未声明转引路径）
    url: http://www.pbc.gov.cn/
    date: 2026-11-29
intended_use: 中国货币供应（M1/M2）与社融存量及分项增速观察，供信用周期、流动性与经济动能判断；M1-M2 剪刀差辅助资金活化观察（与 in-0011 中国国债收益率倒数互补）。
limitations: |
  candidate 未验证。preview 窗口非全历史（130/286/115/1805 点四组），不是全量数据。
  M1 2025-01 修订口径断点：m1_yoy 跨 2025-01 不可比，新旧不可直接拼接（ACCESS.md）；
  社融 2023-01 起部分机构纳入金融统计范围，历史比较注意央行可比口径说明。
  末端滞后/停更：外币贷款/企业债券 2025-07-31（停更/滞后 2025-07）；政府债券/贷款核销 2026-09-09（滞后约 2.5 个月）；
  M1/M2/社融/人民币贷款 2026-10-31（滞后约 1 个月）。日频尺度点（gb_yoy/lwf_yoy）是否月度前向填充未采样核实。
  站点免责声明：数据来自第三方自动采集，不保证准确。
created: 2026-11-29
updated: 2026-11-29
---

# 中国货币供应与社融增速系列（datahub 8 key）

## 口径说明

- 覆盖（显式列表机械匹配 registry free_json key）：m1_yoy、m2_yoy、afre_yoy、rmb_loan_yoy、foreign_loan_yoy、nfocb_yoy、gb_yoy、lwf_yoy，共 **8 key**（m2_yoy* 会误匹配 m2_yoy_afres_yoy/m2_yoy_cpi_yoy/m2_yoy_nominal_gdp_yoy，故不用 glob）。
- key 缩写与 name 对照：afre=社会融资规模、rmb_loan=人民币贷款、foreign_loan=外币贷款（折合人民币）、nfocb=企业债券、gb=政府债券、lwf=贷款核销（均为社融分项，description 明示）。
- 窗口分组（2026-11-28 preview 审计实测，频率按点数/年推断）：

| 窗口组 | key | points | first→last | 点/年 | 频率推断 |
| --- | --- | --- | --- | --- | --- |
| 130 点 | m1_yoy、m2_yoy、afre_yoy | 130 | 2016-01-31→2026-10-31 | 12.1 | 月频（≈12 月/年）；末端滞后审计日约 1 个月 |
| 286 点 | rmb_loan_yoy | 286 | 2003-01-31→2026-10-31 | 12.0 | 月频；末端滞后审计日约 1 个月 |
| 115 点 | foreign_loan_yoy、nfocb_yoy | 115 | 2016-01-31→2025-07-31 | 12.1 | 月频；停更/滞后 2025-07 |
| 1805 点 | gb_yoy、lwf_yoy | 1805 | 2019-01-31→2026-09-09 | 237.3 | 日频尺度；社融分项月度统计前向填充（推断，须采样核实）；末端滞后约 2.5 个月 |

- 口径断点：**M1 2025-01 修订口径（ACCESS.md：新旧不可直接拼接），m1_yoy 序列跨 2025-01 不可比**；社融 2023-01 起部分机构纳入金融统计范围（description 明示），历史比较注意央行可比口径说明。
- ClickHouse 映射：`legulegu.series`，series_id=chartKey 原值（`m1_yoy`、`afre_yoy`…；datahub 约定，与产品页 `<endpoint_slug>:<param>:<field>` 不同，管道建设中仅引用约定）。

## 计算步骤

1. 按 ACCESS.md 配方建立会话（浏览器 UA GET 页面取 cookie，GET /stockdata/a-ttm-lyr 取 _csrf meta），token=MD5(当天日期，Asia/Shanghai)。
2. POST `/api/get-aggregation-data/preview`，带 X-CSRF-TOKEN 头，8 key 一批（≤20/批），限速 ≤1 请求/3 秒。
3. 按 keys 顺序对齐 series 与 xAxis；restrict=true 表示无权限（本族已审计 free_json）；检查末端日期（停更/滞后）。
4. 各序列按 chartKey 落库，频率标签随 key 落库；日频尺度点（gb_yoy/lwf_yoy）先采样核实是否月度前向填充再用于日度分析。
5. m1_yoy 跨 2025-01 分段处理，不得直接拼接新旧口径；社融跨 2023-01 比较须注明口径调整；M1-M2 剪刀差自算用 m1_yoy−m2_yoy（注意 M1 断点）；输出附 chartKey、区间与数据日期。

## 解读注意

- 方向性：M1 上行=资金活化/经济动能（description 明示先行指标）；M2=广义货币派生速度；社融存量同比=信用扩张；M1-M2 剪刀差走阔=资金活化。政府债券增速受财政发行节奏驱动（非私人信用）；贷款核销增速上升可能反映银行不良处置而非新信用（推断）。
- 滞后性：外币贷款/企业债券停更/滞后 2025-07，不得外推；政府债券/贷款核销滞后约 2.5 个月；M1/M2/社融/人民币贷款滞后约 1 个月（月度统计发布节奏）。
- 口径陷阱：**M1 2025-01 断点前后不可比，跨断点分位/趋势须分段**；社融 2023-01 口径调整；不同 key 窗口起点不同（2003/2016/2019），跨分项比较须先对齐区间。
- 误用：日频尺度点若为月度前向填充，日度"变化"多为填充伪影，不得当日度信号；停更段不得外推；政府债券/贷款核销不得当私人信用需求读数。
- 本条目 candidate，引用须标注未验证；preview 窗口不是全历史，长周期分位须另取全量数据。
