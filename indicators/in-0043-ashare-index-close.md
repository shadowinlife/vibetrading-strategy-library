---
id: in-0043
type: indicator
title: A股/恒生指数收盘系列（datahub 显式 14 key，宽基/风格指数 + 等权平均股价 + 恒指月线）
status: candidate
markets: [ashare, hk]
asset_classes: [equity, index]
horizon: 日频，估值/动量计算的基底序列
related: [in-0005, in-0007, in-0013, in-0056, in-0069]
formula: |
  指数收盘价序列（指数点）：hs300 沪深300 / index_sszz 上证指数 / index_sz50 上证50 / index_szcz 深证成指 /
  chuang_ye_close 创业板指 / index_kc50 科创50 / index_zz500 中证500 / index_zz1000 中证1000 /
  index_gz2000 国证2000 / index_gzcz 国证成长 / index_szhl 上证红利 / index_gqhl 国企红利。
  avg_close = 等权平均股价收盘价（registry description 原值）。
  index_hsi = 恒生指数收盘价(月线)（name 明示月线；b3 pass2 精审 free_json，窗口未实测；港股，markets 含 hk）。
  收盘价为交易所行情衍生（站点采集），指数编制与收盘口径站点未声明。
data_source: |
  legulegu data-hub 聚合探针端点 POST /api/get-aggregation-data/preview?token=<MD5(当天 YYYY-MM-DD)>，
  须带 X-CSRF-TOKEN 头（取法见 ACCESS.md），body {"requestedDataKeys":[...]}（每批 ≤20 key）；
  响应 xAxis/series/yAxisNames 与 keys 顺序对齐。本族为显式 key 列表（无 glob），共 14 key：
  hs300、index_sszz、avg_close、index_gz2000、index_zz500、chuang_ye_close、index_zz1000、index_szcz、
  index_kc50、index_sz50、index_gzcz、index_szhl、index_gqhl；
  b3 补录 index_hsi（恒生指数收盘价(月线)，pass2 精审 free_json，窗口未实测，无 window_facts 记录；
  name 明示月线，与 A 股日频组频率不同，不得当日频序列使用）。
  频率与窗口以 2026-11-28 preview 审计实测为准，按 key 分组：
  - 日频 A（10 key）：hs300、index_sszz、avg_close、index_gz2000、index_zz500、chuang_ye_close、
    index_zz1000、index_szcz、index_kc50、index_sz50 各 1572 点 2020-06-30→2026-11-27
    （245.3 点/年≈交易日尺度 → 日频）。
  - 日频 B（3 key）：index_gzcz（国证成长）、index_szhl（上证红利）、index_gqhl（国企红利）
    各 2559 点 2017-02-28→2026-11-27（262.6 点/年 → 日频）。
  末端 2026-11-27 为审计日 2026-11-28（周六）前最近交易日，无停更。
  preview 窗口 2020/2017 起，不是指数全历史。指数收盘为交易所行情衍生（站点采集），
  原始行情来自沪深交易所（通用知识标注），站点未声明转引路径。
  ClickHouse 映射：legulegu.series，datahub 系列 series_id=chartKey 原值（如 hs300、avg_close），
  与产品页端点族的 <endpoint_slug>:<param>:<field> 约定不同（ch-legulegu-sync 管道建设中，仅引用约定）。
computation: |
  1. 按 ACCESS.md 配方取会话 cookie 与 _csrf（csrf 取 /stockdata/a-ttm-lyr 页 meta），
     token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)；
  2. POST preview，带 X-CSRF-TOKEN 头，requestedDataKeys 按 ≤20 key/批 分批（本族 14 key 单批），限速 ≤1 请求/3 秒；
  3. 解析 xAxis/series，series 与 keys 顺序对齐；restrict=true 表示无权限（本族已审计 free_json）；
  4. 按 key 落库，附 chartKey、窗口起点/末端与日频标签；两组窗口起点不同（2020/2017），跨指数比较先对齐区间；
  5. 收盘价序列作为估值/动量计算基底：与 in-0005/in-0007 估值条目组合时按交易日期对齐，
     收益率/动量自算（窗口注明）；
  6. 输出附数据日期与末端说明（2026-11-27）。
unit: "指数点（指数收盘系列）；元/股（avg_close 等权平均股价，按 name 推断，站点未声明单位）"
sources:
  - title: 乐咕乐股网：数据中心 data-hub（指数收盘族 14 key（b2 13 key 实测窗口 + b3 pass2 新 index_hsi 恒指月线窗口未实测））
    url: https://www.legulegu.com/stockdata/data-hub
    date: 2026-11-29
intended_use: A 股宽基/风格指数与等权平均股价的日频收盘基底序列，供估值分位、动量与风格比较计算（与 in-0005 指数 PE、in-0007 全A等权/中位 PE 组合）。
limitations: |
  candidate 未验证。preview 窗口因 key 而异（1572/2559 点两组，2020-06-30/2017-02-28 起），
  不是全历史（仅为指数历史的一段 preview 窗口），长周期分位须另取全量数据；
  末端 2026-11-27（审计日前最近交易日），无停更。
  指数编制与收盘口径站点未声明；红利指数收盘为价格指数不含分红再投资（通用知识标注推断，站点未声明），
  与全收益口径比较会低估红利风格回报。avg_close 为等权平均股价（description 原值），
  不是指数点位，受低价股与除权影响（通用知识标注推断），单位站点未声明。
  b3 补录（2026-11-29）：index_hsi（恒生指数月线收盘）窗口未实测，月频（name 明示），与 A 股日频组频率不同；
  港股指数编制/复权口径未声明，与 in-0013 恒指概览路径不同，数值须交叉核对。
  站点免责声明：数据来自第三方自动采集，不保证准确。
created: 2026-11-29
updated: 2026-11-29
---

# A 股指数收盘系列（datahub 显式 13 key）

## 口径说明

- 显式 key 列表（无 glob，机械对照 registry free_json），共 **14 key**（b3 补录 index_hsi 恒生指数月线，窗口未实测）。
- 指数名对照（registry name/description 原值）：

| key | 名称 | description 代码/口径 |
| --- | --- | --- |
| hs300 | 沪深300 | 沪深300(000300.sh)收盘价 |
| index_sszz | 上证指数 | 上证指数(000001.sh)收盘价 |
| index_sz50 | 上证50 | 上证50(000016.sh)收盘价 |
| index_szcz | 深证成指 | 深证成指(399001.sz)收盘价 |
| chuang_ye_close | 创业板 | 创业板指数(399006)收盘价 |
| index_kc50 | 科创50 | 科创50(000688.sh)收盘价 |
| index_zz500 | 中证500 | 中证500(000905.sh)收盘价 |
| index_zz1000 | 中证1000 | 中证1000(000852.sh)收盘价 |
| index_gz2000 | 国证2000 | 国证2000(399303.sz)收盘价 |
| index_gzcz | 国证成长 | 国证成长(399370.sz)收盘价 |
| index_szhl | 上证红利 | 上证红利(000015.sh)收盘价 |
| index_gqhl | 国企红利 | 国企红利(000824.sh)收盘价 |
| avg_close | 平均股价 | 等权平均股价收盘价 |
| index_hsi | 恒生指数 | 恒生指数收盘价(月线)（b3 补录，窗口未实测） |

- 窗口分组（2026-11-28 preview 审计实测，频率按点数/年推断）：

| 窗口组 | key | points | first→last | 频率推断 |
| --- | --- | --- | --- | --- |
| 日频 A | hs300、index_sszz、avg_close、index_gz2000、index_zz500、chuang_ye_close、index_zz1000、index_szcz、index_kc50、index_sz50 | 1572 | 2020-06-30→2026-11-27 | 245.3 点/年≈交易日尺度 → 日频 |
| 日频 B | index_gzcz、index_szhl、index_gqhl | 2559 | 2017-02-28→2026-11-27 | 262.6 点/年 → 日频 |

- avg_close 是等权平均股价收盘价（registry description 原值），不是指数点位：全体 A 股等权平均价格水平，
  受低价股与除权影响（通用知识标注推断），单位站点未声明（按 name 推断为元/股）。
- 命名陷阱：key 风格不统一（hs300/chuang_ye_close 无 index_ 前缀，avg_close 非指数），一律按显式列表取数，
  不得用 index_* glob 概括（会漏 hs300、chuang_ye_close、avg_close）。
- 收盘价为交易所行情衍生（站点采集），指数编制与收盘口径站点未声明；红利指数（上证红利/国企红利）收盘为
  价格指数不含分红再投资（通用知识标注推断，站点未声明）。
- preview 窗口 2020/2017 起不是指数全历史；末端 2026-11-27 为审计日 2026-11-28（周六）前最近交易日，无停更。
- ClickHouse 映射：`legulegu.series`，series_id=chartKey 原值（`hs300`、`avg_close`…；
  datahub 约定，与产品页端点族约定不同，ch-legulegu-sync 管道建设中仅引用约定）。

## 计算步骤

1. 按 ACCESS.md 配方建立会话（浏览器 UA GET 页面取 cookie，csrf 取 /stockdata/a-ttm-lyr 页 `_csrf` meta），token=MD5(当天日期)。
2. POST `/api/get-aggregation-data/preview`，带 X-CSRF-TOKEN 头，13 key 单批（≤20/批），限速 ≤1 请求/3 秒。
3. 按 keys 顺序对齐 series 与 xAxis；restrict=true 表示无权限（本族已审计 free_json）；检查末端日期（2026-11-27）。
4. 按 key 存储，日频标签与窗口起点随 key 落库；两组起点不同（2020-06-30/2017-02-28），跨指数比较先对齐区间。
5. 作为估值/动量基底：与 in-0005（指数 PE）/in-0007（全A等权/中位 PE）按交易日期对齐后组合；
   日收益率 = close(t)/close(t-1) - 1，动量/滚动分位自算并注明窗口。
6. 输出附 chartKey、区间与数据日期；长周期（超出 preview 窗口）计算须另取全量数据。

## 解读注意

- 本族是基底序列不是信号：收盘点位本身无方向含义，估值分位须配 in-0005/in-0007 的 PE 序列，动量须自算并注明窗口。
- 两组窗口起点不同（2020/2017）：国证成长/上证红利/国企红利有 2017 起序列，其余 2020-06 起；
  跨指数长周期比较先对齐区间，preview 窗口不是指数全历史。
- 红利指数收盘为价格指数口径（通用知识标注推断，站点未声明），与含分红的全收益口径比较会系统性低估红利风格回报。
- avg_close 等权平均股价受低价股与除权影响（通用知识标注推断），其"涨跌"不等于市场市值加权涨跌，勿与上证指数混读。
- 大小盘风格比较（hs300 vs index_zz1000/index_gz2000）用相对强弱自算；单看某一指数收盘不构成买卖依据。
- 本条目 candidate，引用须标注未验证。
