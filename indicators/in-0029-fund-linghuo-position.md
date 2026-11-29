---
id: in-0029
type: indicator
title: 灵活配置型基金仓位系列（datahub fund_linghuo 族，总体+29行业，周频估计为主）
status: candidate
markets: [ashare]
asset_classes: [equity, fund]
horizon: 周频估计（部分 key 返回日频尺度点），中期机构仓位观察
related: [in-0027, in-0059, in-0060]
formula: |
  fund_linghuo = 灵活配置型基金整体仓位(%)；fund_ling_huo_NN = 指定行业灵活配置型基金仓位(%)（NN=01..29）。
  仓位通用定义 = 基金持有股票市值 / 基金资产净值 × 100%（站点估算方法未随接口声明，按通用定义推断）。
data_source: |
  legulegu data-hub 聚合探针端点 POST /api/get-aggregation-data/preview?token=<MD5(当天 YYYY-MM-DD)>，
  须带 X-CSRF-TOKEN 头（取法见 ACCESS.md），body {"requestedDataKeys":[...]}（每批 ≤20 key）；
  响应 xAxis/series/yAxisNames 与 keys 顺序对齐。本族 chartKey（=series_id 原值）：
  fund_linghuo（总体）与 fund_ling_huo_01..fund_ling_huo_29（29 行业），共 30 key，
  glob：fund_linghuo、fund_ling_huo_*（总体 key 无下划线，两种拼写须两个 pattern）。
  频率与窗口以 window_facts.json（2026-11-28 preview 审计实测）为准，按 key 分组：
  - 周频（点数/年≈51.5≈52 周/年）：fund_ling_huo_01/02/03/04/08/09/10/11/12/13/14/22/23/24/25 各 448 点 2017-12-04→2026-08-14；
    fund_ling_huo_05/06/07/26/27/28/29 各 443 点 2018-01-05→2026-08-14。
  - 日频尺度（点数/年≈251.0）：fund_linghuo 总体与 fund_ling_huo_18 各 1600 点 2020-04-30→2026-09-14。
  - 日频尺度（点数/年≈260.7）：fund_ling_huo_15/16/17/19/20/21 各 1925 点 2019-04-30→2026-09-17。
  基金仓位本体为周频估计（ACCESS.md：fund-position 页 ~447 点周频），日频尺度点推断为周频估计值的前向填充，须采样核实。
  行业名按 registry name 原值（交通运输/传媒/农林牧渔/医药/商贸零售/国防军工/基础化工/家电/建材/建筑/房地产/有色金属/
  机械/汽车/煤炭/电力及公用事业/电力设备/电子元器件/石油石化/纺织服装/综合/计算机/轻工制造/通信/钢铁/银行/
  非银行金融/食品饮料/餐饮旅游），行业分类标准（申万/中信等）未随接口声明。
  ClickHouse 映射：legulegu.series，datahub 系列 series_id=chartKey 原值（如 fund_linghuo、fund_ling_huo_01），
  与产品页端点族的 <endpoint_slug>:<param>:<field> 约定不同（ch-legulegu-sync 管道并行建设中，仅引用约定）。
computation: |
  1. 按 ACCESS.md 配方取会话 cookie 与 _csrf（GET /stockdata/a-ttm-lyr 取 meta），token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)；
  2. POST preview，requestedDataKeys 按 ≤20 key/批 分批（本族 30 key 分 2 批），限速 ≤1 请求/3 秒；
  3. 解析 xAxis/series，series 与 keys 顺序对齐；restrict=true 表示无权限（本族已审计 free_json）；
  4. 行业仓位与总体仓位分别落库，附 chartKey、窗口起点/末端与频率标签（周频/日频尺度前向填充待核）；
  5. 行业加减仓行为自算（环比/滚动分位，窗口注明）；输出附数据日期与末端滞后说明。
unit: "%（仓位占基金资产净值比例）"
sources:
  - title: 乐咕乐股网：数据中心 data-hub（fund_linghuo 族 30 key，2026-11-28 逐 key preview 权限审计 free_json）
    url: https://www.legulegu.com/stockdata/data-hub
    date: 2026-11-29
  - title: 乐咕乐股网：基金仓位页（fund-position，ACCESS.md 记周频 ~447 点、最新滞后）
    url: https://www.legulegu.com/stockdata/fund-position
    date: 2026-11-29
intended_use: 公募灵活配置型基金总体与行业仓位的估计值观察，供机构仓位高低与行业加减仓判断（与 in-0027 股票型基金仓位互补）。
limitations: |
  candidate 未验证。仓位是站点估计值（估算模型/样本基金范围未声明），不是基金公司披露的精确仓位；
  行业分类标准未声明，跨源行业仓位不可直接比较。preview 窗口因 key 而异（448/443/1600/1925 点四组），
  是审计免费窗口不是全历史；末端滞后（总体 2026-09-14、行业 2026-08-14 或 2026-09-17，均落后审计日 2026-11-28）。
  日频尺度点是否为周频前向填充未采样核实；周频估计对短期择时滞后。
  灵活配置型基金仓位区间约束宽于股票型，仓位读数含义与股票型不同，跨类型比较须注明。
  站点免责声明：数据来自第三方自动采集，不保证准确。
created: 2026-11-29
updated: 2026-11-29
---

# 灵活配置型基金仓位系列（datahub fund_linghuo 族）

## 口径说明

- 参数化族（glob 机械匹配 registry key）：`fund_linghuo`（总体）+ `fund_ling_huo_*`（29 行业），共 **30 key**（均 free_json）。总体 key 拼写 fund_linghuo 无下划线，不匹配 fund_ling_huo_*，须两个 pattern 并列。
- 行业编号对照（registry name 原值）：01 交通运输、02 传媒、03 农林牧渔、04 医药、05 商贸零售、06 国防军工、07 基础化工、08 家电、09 建材、10 建筑、11 房地产、12 有色金属、13 机械、14 汽车、15 煤炭、16 电力及公用事业、17 电力设备、18 电子元器件、19 石油石化、20 纺织服装、21 综合、22 计算机、23 轻工制造、24 通信、25 钢铁、26 银行、27 非银行金融、28 食品饮料、29 餐饮旅游。
- 窗口分组（window_facts.json 实测，频率按点数/年推断）：

| 窗口组 | key | points | first→last | 频率推断 |
| --- | --- | --- | --- | --- |
| 周频 A | fund_ling_huo_01/02/03/04/08/09/10/11/12/13/14/22/23/24/25 | 448 | 2017-12-04→2026-08-14 | 51.5 点/年≈52 周/年 → 周频 |
| 周频 B | fund_ling_huo_05/06/07/26/27/28/29 | 443 | 2018-01-05→2026-08-14 | 51.5 点/年 → 周频 |
| 日频尺度 A | fund_linghuo、fund_ling_huo_18 | 1600 | 2020-04-30→2026-09-14 | 251.0 点/年≈交易日尺度；仓位本体周频估计，推断前向填充，待核 |
| 日频尺度 B | fund_ling_huo_15/16/17/19/20/21 | 1925 | 2019-04-30→2026-09-17 | 260.7 点/年，同上推断 |

- 仓位定义按通用口径推断（股票市值/净值），站点估算方法未声明；registry description 与 name 一致（fund_ling_huo_01 描述"灵活配置型基金行业仓位(%)"），行业归属以 name 为准。
- ClickHouse 映射：`legulegu.series`，series_id=chartKey 原值（`fund_linghuo`、`fund_ling_huo_01`…；datahub 约定，管道建设中仅引用约定）。

## 计算步骤

1. 按 ACCESS.md 配方建立会话（浏览器 UA GET 页面取 cookie + _csrf meta），token=MD5(当天日期)。
2. POST `/api/get-aggregation-data/preview`，带 X-CSRF-TOKEN 头，30 key 分 2 批（≤20/批），限速 ≤1 请求/3 秒。
3. 按 keys 顺序对齐 series 与 xAxis；检查末端日期（本族滞后审计日约 2–3 个月）。
4. 总体与行业仓位分别存储，频率标签随 key 落库；日频尺度点先采样核实是否前向填充再用于日度分析。
5. 行业仓位环比/滚动分位自算（窗口注明），输出附 chartKey、区间与数据日期。

## 解读注意

- 仓位是估计值不是披露值：绝对水平误差未知，方向性变化（加仓/减仓）比绝对读数更可用。
- 灵活配置型基金股票仓位区间约束宽（可大幅择时），其总体仓位变化本身含择时信息；与 in-0027（股票型基金，仓位下限高）比较时，水平差异部分来自契约约束而非观点差异。
- 周频估计滞后于行情；日频尺度点若为前向填充，日度"变化"多为填充伪影，不得当日度信号。
- 不同 key 窗口起点不同（2017/2018/2019/2020），跨行业比较须先对齐区间；本族与 in-0028 同编号行业的窗口分组不同（如 15 煤炭在本族为日频尺度、在平衡混合型为周频），跨族比较须按各自窗口对齐。
- 本条目 candidate，引用须标注未验证；preview 窗口不是全历史，长周期分位须另取全量数据。
