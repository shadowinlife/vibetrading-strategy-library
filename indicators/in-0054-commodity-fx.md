---
id: in-0054
type: indicator
title: 商品期货与宏观汇率系列（datahub 铜银期货/EIA 库存水平与同比/美元指数/人民币中间价/美元智利比索，9 key）
status: candidate
markets: [ashare, us]
asset_classes: [commodity, fx, macro]
horizon: 日频尺度（EIA 库存周频发布），宏观需求与汇率观察
related: [in-0022, in-0044, in-0061]
formula: |
  copper_price_future = COMEX 铜期货价格（name 原值"comex铜期货价格(hg=f)"，HG=F 合约标识）；
  silver_price_future = COMEX 白银期货价格。
  weekly_us_ending_stock_yoy = EIA 美国每周原油库存（不包括 SPR 战略石油储备）同比（%，name 明示）。
  b3 补录（2026-11-29，3 key，窗口未实测）：weekly_us_ending_stock = EIA 美国每周原油库存（不包括 SPR）水平值；
  weekly_us_cushing_ending_stock = EIA 库欣区美国每周原油库存（不包括 SPR）水平值；
  weekly_us_cushing_ending_stock_yoy = EIA 库欣区美国每周原油库存（不包括 SPR）同比(%)（name 明示）。
  us_dollar_index = 美元指数（description：ICE 交易，美元对 6 货币加权几何平均：欧元 57.6%、日圆 13.6%、英镑 11.9%、
  加币 9.1%、瑞典克朗 4.2%、瑞士法郎 3.6%；期货或现货具体口径未声明，推断）。
  rmb_dollar_exhange_rate = 美元人民币汇率中间价（**key 拼写 exhange 为站点原值照抄，缺 c**；中间价为政策信号，非市场成交价）。
  usd_to_clp_currency_exchange = 美元/智利比索汇率（报价源未声明；报价方向待核，见口径说明）。
data_source: |
  legulegu data-hub 聚合探针端点 POST /api/get-aggregation-data/preview?token=<MD5(当天 YYYY-MM-DD)>，
  须带 X-CSRF-TOKEN 头（取法见 ACCESS.md），body {"requestedDataKeys":[...]}（每批 ≤20 key）；
  响应 xAxis/series/yAxisNames 与 keys 顺序对齐。本族 chartKey（=series_id 原值）共 9 key：
  copper_price_future、silver_price_future、weekly_us_ending_stock_yoy、us_dollar_index、rmb_dollar_exhange_rate、
  usd_to_clp_currency_exchange；
  b3 补录 3 key（pass2 精审 free_json，窗口未实测，无 window_facts 记录）：weekly_us_ending_stock、
  weekly_us_cushing_ending_stock、weekly_us_cushing_ending_stock_yoy（EIA 库存水平与库欣区口径，周频发布前向填充推断待核）。
  频率与窗口以 window_facts.json（2026-11-28 preview 审计实测）为准，按 key 分组：
  - 日频尺度（261.7 点/年）：copper_price_future、silver_price_future、weekly_us_ending_stock_yoy
    各 1841 点 2018-08-31→2025-09-12。**停更/滞后 2025-09**（显著：末端 2025-09-12，距审计日 2026-11-28 已 14 个月余），
    不得当作当前行情/库存使用。
  - 日频尺度（267.6 点/年≈交易日）：us_dollar_index、rmb_dollar_exhange_rate、usd_to_clp_currency_exchange
    各 3241 点 2014-10-17→2026-11-27。
  EIA 原油库存为周频发布（name 明示"每周"），窗口却为日频尺度 → 推断为周频值的前向填充，须采样核实。
  美元指数 description 明示 ICE 与 6 货币权重，但期货/现货具体口径未声明（推断）；美元人民币中间价由中国外汇交易中心
  受权公布（通用知识标注推断）；USD/CLP 外汇市场报价源未声明。
  markets 标签说明：族内含人民币中间价（ashare 相关）与国际商品/美元指标（us），schema 闭集内取 [ashare, us]。
  ClickHouse 映射：legulegu.series，datahub 系列 series_id=chartKey 原值（如 copper_price_future、rmb_dollar_exhange_rate 原样拼写），
  与产品页端点族的 <endpoint_slug>:<param>:<field> 约定不同（ch-legulegu-sync 管道并行建设中，仅引用约定）。
computation: |
  1. 按 ACCESS.md 配方取会话 cookie 与 _csrf（GET /stockdata/a-ttm-lyr 取 meta），token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)；
  2. POST preview，requestedDataKeys 按 ≤20 key/批 分批（本族 9 key 一批即可），限速 ≤1 请求/3 秒；
  3. 解析 xAxis/series，series 与 keys 顺序对齐；restrict=true 表示无权限（本族 6 key 已审计 free_json）；
  4. 按 key 落库，附 chartKey、窗口起点/末端与频率标签；key 拼写原样保留（rmb_dollar_exhange_rate 不改拼写）；
  5. 停更/滞后组（铜/银期货、EIA 库存同比，末端 2025-09-12）打滞后标记，当前分析禁用；
  6. EIA 库存同比采样核实周频前向填充（相邻点重复模式），核实前按周频使用；
  7. USD/CLP 报价方向核实（description 称比索升值"表现为汇率上升"，与 USD/CLP 通常报价方向相反，见口径说明）；
  8. 输出附数据日期、停更说明与口径待核声明。
unit: "铜期货推断为美元/磅（COMEX HG 惯例，通用知识标注推断）、白银期货推断为美元/盎司（站点未声明）；EIA 库存同比 %（name 明示）；美元指数为指数点（推断）；人民币中间价推断为人民币元/美元；USD/CLP 推断为智利比索/美元（报价方向待核）"
sources:
  - title: 乐咕乐股网：数据中心 data-hub（商品期货/汇率/EIA 库存族 9 key（b2 6 key 实测窗口 + b3 pass2 新 EIA 库存水平/库欣区 3 key 窗口未实测）；美元指数期货/现货口径未声明、USD/CLP 报价源未声明，均标注推断）
    url: https://www.legulegu.com/stockdata/data-hub
    date: 2026-11-29
  - title: COMEX/CME 芝商所（铜期货 HG=F、白银期货，名称明示 comex；转引，站点未声明转引路径）
    url: https://www.cmegroup.com/
    date: 2026-11-29
  - title: EIA 美国能源信息署（美国每周原油库存不含 SPR，名称明示 eia；转引，站点未声明转引路径）
    url: https://www.eia.gov/
    date: 2026-11-29
  - title: 中国外汇交易中心（美元人民币中间价受权公布，通用知识标注推断；转引，站点未声明转引路径）
    url: https://www.chinamoney.com.cn/
    date: 2026-11-29
intended_use: 工业需求代理（铜价）、贵金属期货、美国原油库存同比与美元指数/人民币中间价/美元智利比索的宏观观察，供全球需求、美元流动性与人民币政策方向判断；与 in-0022 金银比、in-0044 金银价格水平互补。
limitations: |
  candidate 未验证。**铜/银期货与 EIA 库存同比 3 key 停更/滞后 2025-09-12**（距审计日 2026-11-28 已 14 个月余），
  不得用于当前行情/库存分析；汇率 3 key 更新至 2026-11-27。
  preview 窗口因组而异（1841/3241 点两组），不是全历史。EIA 库存周频发布，日频尺度点推断为前向填充，未采样核实。
  人民币中间价是政策信号不是市场成交价，与即期市场价不可互换。USD/CLP 报价方向存疑（description 与通常报价惯例相反），
  核实前不得用于方向性判断。铜/银期货单位未声明（美元/磅、美元/盎司为惯例推断）；美元指数期货/现货口径未声明。
  key 拼写 rmb_dollar_exhange_rate 为站点原值（缺 c），引用须照抄。
  b3 补录（2026-11-29）：EIA 库存水平/库欣区 3 key 窗口未实测，停更/滞后以实测为准，不得类比 weekly_us_ending_stock_yoy 停更 2025-09 事实；
  库欣区库存为交割地口径，与全美库存不可互换；水平值单位（千桶/百万桶）站点未声明（EIA 惯例千桶推断）。
  markets 闭集限制下取 [ashare, us]（含人民币中间价）。站点免责声明：数据来自第三方自动采集，不保证准确。
created: 2026-11-29
updated: 2026-11-29
---

# 商品期货与宏观汇率系列（datahub 铜银期货/EIA 库存同比/美元指数/人民币中间价/美元智利比索）

## 口径说明

- 显式 key 清单（机械匹配 registry free_json，共 **9 key**）：`copper_price_future`、`silver_price_future`、`weekly_us_ending_stock_yoy`、`us_dollar_index`、`rmb_dollar_exhange_rate`、`usd_to_clp_currency_exchange`、`weekly_us_ending_stock`、`weekly_us_cushing_ending_stock`、`weekly_us_cushing_ending_stock_yoy`（后 3 key b3 补录，窗口未实测）。
- name 对照（registry 原值）：copper_price_future=comex铜期货价格(hg=f)、silver_price_future=comex 白银期货、weekly_us_ending_stock_yoy=eia 美国每周原油库存（不包括spr) 同比(%)、us_dollar_index=美元指数、rmb_dollar_exhange_rate=美元人民币汇率中间价、usd_to_clp_currency_exchange=美元/智利比索汇率。
- 窗口分组（window_facts.json 实测，频率按点数/年推断）：

| 窗口组 | key | points | first→last | 点/年 | 频率推断 |
| --- | --- | --- | --- | --- | --- |
| 日频尺度 A（**停更/滞后 2025-09**） | copper_price_future、silver_price_future、weekly_us_ending_stock_yoy | 1841 | 2018-08-31→2025-09-12 | 261.7 | ≈交易日尺度；EIA 库存本体周频发布，前向填充推断待核 |
| 日频尺度 B | us_dollar_index、rmb_dollar_exhange_rate、usd_to_clp_currency_exchange | 3241 | 2014-10-17→2026-11-27 | 267.6 | ≈交易日尺度 → 日频 |

- 命名与口径陷阱：
  - **key 拼写原值**：`rmb_dollar_exhange_rate` 的 exhange 缺 c，为站点原值，落库/引用照抄，不得"纠正"拼写（会断 series_id 映射）。
  - **USD/CLP 报价方向存疑**：description 称铜价上涨→比索升值→"表现为汇率上升"；按 USD/CLP 通常报价（比索/美元），比索升值应表现为汇率下降。description 与通常报价方向相反，站点未声明报价方向，核实前不得用于方向性判断（通常报价惯例为通用知识标注推断）。
  - 美元指数 description 明示 ICE 与 6 货币权重（欧元 57.6%、日圆 13.6%、英镑 11.9%、加币 9.1%、瑞典克朗 4.2%、瑞士法郎 3.6%，加权几何平均），但期货/现货具体口径未声明（推断）。
  - 人民币中间价由中国外汇交易中心受权公布（通用知识标注推断），是每日政策引导价，**不是市场成交价**。
  - EIA 库存同比不含 SPR（name/description 明示），与含 SPR 的总库存口径不可互换；周频发布（name 明示"每周"）但窗口日频尺度 → 前向填充推断待核。
  - 铜/银期货单位未声明（COMEX 铜惯例美元/磅、银美元/盎司，通用知识标注推断）。
- 与 in-0022/in-0044 的关系：in-0022 金银比、in-0044 金银价格水平与本地溢价、本条目铜银期货与宏观汇率，互补不重复；本条目白银期货与 in-0044 伦敦银现/现货白银口径不同（期货 vs 现货/定盘价），数值不宜相互验证。
- ClickHouse 映射：`legulegu.series`，series_id=chartKey 原值（`copper_price_future`、`rmb_dollar_exhange_rate` 原样拼写…；datahub 约定，与产品页 `<endpoint_slug>:<param>:<field>` 约定不同，管道建设中仅引用约定）。

## 计算步骤

1. 按 ACCESS.md 配方建立会话（浏览器 UA GET 页面取 cookie，GET /stockdata/a-ttm-lyr 取 _csrf meta），token=MD5(当天日期，Asia/Shanghai)。
2. POST `/api/get-aggregation-data/preview`，带 X-CSRF-TOKEN 头，6 key 一批（≤20/批），限速 ≤1 请求/3 秒。
3. 按 keys 顺序对齐 series 与 xAxis；restrict=true 即无权限（本族已审计 free_json）；检查末端日期（A 组停更/滞后 2025-09-12，B 组至 2026-11-27）。
4. 按 key 落库并附窗口/频率标签；key 拼写原样保留（rmb_dollar_exhange_rate）；A 组打滞后标记，当前分析禁用。
5. EIA 库存同比采样核实周频前向填充，核实前按周频使用（每周取一个代表点，注明取法）。
6. USD/CLP 报价方向核实后再做方向性分析；铜价与 USD/CLP 联动分析须先对齐窗口（A 组止 2025-09-12，B 组仍在更新）。
7. 输出附 chartKey、区间、数据日期、停更与口径待核声明。

## 解读注意

- 铜价是工业需求代理（"铜博士"，通用解读标注）：铜价走强提示全球工业需求偏强，但供给扰动（矿山/罢工）与金融属性会污染需求信号。
- 智利比索与铜价正相关（description 原值：铜出口约占智利总出口 40%）；但 USD/CLP 报价方向存疑（见口径说明），核实前"汇率上升=比索升值"的站点说法不可直接采用。
- **人民币中间价是政策信号不是市场成交价**：中间价变动体现央行引导意图，与即期市场价（CNY/CNH）的偏离本身才是信息；拿中间价当成交汇率回测会失真。
- 美元指数反映全球资金出入美国的趋势（description 原值解读）；与铜价/新兴市场货币通常负相关（通用解读标注），相关性不稳定须滚动验证。
- EIA 原油库存同比（不含 SPR）衡量美国原油市场供应与库存水平（description 原值）；周频发布对日度择时滞后，前向填充的日度"变化"多为伪影。
- **停更/滞后纪律**：铜/银期货与 EIA 库存同比末端 2025-09-12，距审计日 14 个月余，任何"当前铜价/库存"引用都是误用；与更新中的汇率序列联动分析须截断到共同窗口。
- 本条目 candidate，引用须标注未验证；preview 窗口不是全历史，长周期分位须另取全量数据。
