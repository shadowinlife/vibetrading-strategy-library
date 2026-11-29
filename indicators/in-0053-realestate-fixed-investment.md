---
id: in-0053
type: indicator
title: 房地产与固定资产投资累计增长系列（datahub 房地产/固定资产投资族，9 key）
status: candidate
markets: [ashare]
asset_classes: [macro, equity]
horizon: 月度累计统计（房地产日频尺度前向填充推断；固投月频已停更）
related: [in-0039]
formula: |
  房地产（4 key，累计同比口径）：shang_pin_fang_sell_area_growth=商品房销售面积累计增长率(%)；
  fang_di_chan_new_start_area_growth=房地产新开工面积累计增长率(%)；
  shang_pin_zhu_zhai_new_start_area_growth=商品住宅新开工面积累计增长率(%)；
  shang_pin_zhu_zhai_sell_area_growth=商品住宅销售面积累计增长率(%)。
  固定资产投资（5 key，累计同比口径）：ng_fixed_investment=民间固定资产投资累计增长(%)；
  sec_fixed_investment=第二产业固定资产投资额累计增长(%)；first_fixed_investment=第一产业固定资产投资额累计增长(%)；
  third_fixed_investment=第三产业固定资产投资额累计增长(%)；fixed_investment=固定资产投资额累计增长(%)（总体口径，b3 pass2 精审 free_json，窗口未实测）。
data_source: |
  legulegu data-hub 聚合探针端点 POST /api/get-aggregation-data/preview?token=<MD5(当天 YYYY-MM-DD)>，
  须带 X-CSRF-TOKEN 头（取法见 ACCESS.md），body {"requestedDataKeys":[...]}（每批 ≤20 key）；
  响应 xAxis/series/yAxisNames 与 keys 顺序对齐。本族 chartKey（=series_id 原值）共 9 key，
  glob 机械匹配：*_fixed_investment（4）+ 显式 shang_pin_fang_sell_area_growth、fang_di_chan_new_start_area_growth、
  shang_pin_zhu_zhai_new_start_area_growth、shang_pin_zhu_zhai_sell_area_growth（4）；
  b3 补录显式 fixed_investment（固定资产投资额累计增长%，总体口径，pass2 精审 free_json，窗口未实测，无 window_facts 记录；
  注意 fixed_investment 不匹配 *_fixed_investment glob，须显式列出）。
  频率与窗口以 2026-11-28 preview 审计实测（sheet/window_facts.json）为准，按 key 分组：
  - 房地产（日频尺度，246.9 点/年≈交易日尺度）：shang_pin_fang_sell_area_growth、fang_di_chan_new_start_area_growth、
    shang_pin_zhu_zhai_new_start_area_growth、shang_pin_zhu_zhai_sell_area_growth
    各 4421 点 2008-12-31→2026-11-27。本体为月度累计增长统计，推断按日频尺度前向填充，须采样核实。
  - 固定资产投资（月频，12.1 点/年≈12 月/年）：ng_fixed_investment、sec_fixed_investment、
    first_fixed_investment、third_fixed_investment 各 161 点 2012-03-31→2025-07-31。
    **停更/滞后 2025-07-31**：末端落后审计日 2026-11-28 约 16 个月，停更后不得外推。
  原始来源：国家统计局（registry description 明示固投 4 key"数据来自国家统计局"；房地产系列同属国家统计局口径，
  转引，站点未声明转引路径）。累计同比的基期与"累计"起点（年初至今）按统计局惯例推断，站点未声明。
  ClickHouse 映射：legulegu.series，datahub 系列 series_id=chartKey 原值（如 ng_fixed_investment、shang_pin_fang_sell_area_growth），
  与产品页端点族的 <endpoint_slug>:<param>:<field> 约定不同（ch-legulegu-sync 管道建设中，仅引用约定）。
computation: |
  1. 按 ACCESS.md 配方取会话 cookie 与 _csrf（GET /stockdata/a-ttm-lyr 取 meta），token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)；
  2. POST preview，requestedDataKeys 按 ≤20 key/批 分批（本族 9 key 一批即可），限速 ≤1 请求/3 秒；
  3. 解析 xAxis/series，series 与 keys 顺序对齐；restrict=true 表示无权限（本族已审计 free_json）；
  4. 房地产（日频尺度）与固投（月频）分别落库，附 chartKey、窗口起点/末端与频率标签；
  5. 房地产组先采样核实是否月度累计值前向填充，再决定日度分析可用性；固投组标记停更（last=2025-07-31），不外推；
  6. 如需单月同比，自算累计值差分（窗口与口径注明），不得把累计同比当单月同比使用；
  7. 输出附数据日期、末端滞后与停更说明。
unit: "%（累计增长率/累计同比）"
sources:
  - title: 乐咕乐股网：数据中心 data-hub（房地产/固定资产投资族 9 key（b2 8 key 实测窗口 + b3 pass2 新 fixed_investment 总体固投窗口未实测））
    url: https://www.legulegu.com/stockdata/data-hub
    date: 2026-11-29
  - title: 国家统计局（房地产/固定资产投资原始来源；转引，站点未声明转引路径）
    url: https://www.stats.gov.cn/
    date: 2026-11-29
intended_use: 房地产销售/新开工与分产业固定资产投资（含民间）的累计同比观察，供地产链景气、内生投资动能判断（与 in-0039 发电量/货运量实物量指标互补）。
limitations: |
  candidate 未验证。preview 窗口因组而异（4421/161 点两组），不是全历史；
  房地产组末端 2026-11-27 接近审计日 2026-11-28，但日频尺度点推断为月度累计值前向填充，未采样核实。
  固定资产投资 4 key **停更/滞后 2025-07-31**（落后审计日约 16 个月），停更后不得外推，民间投资动能观察只能到 2025-07。
  累计同比口径（年初至今）按统计局惯例推断，站点未声明；累计同比不是单月同比，混用会误判拐点。
  商品房与商品住宅池不同（住宅⊂商品房）；房地产新开工 description 写"新开工施工面积"，与 name"新开工面积"措辞差异未解释。
  b3 补录（2026-11-29）：fixed_investment（总体固投）窗口未实测，停更/续更以实测为准，不得类比 4 key 停更 2025-07 事实；
  总体与分产业/民间口径有包含关系，加总须防重复计算。
  站点免责声明：数据来自第三方自动采集，不保证准确。
created: 2026-11-29
updated: 2026-11-29
---

# 房地产与固定资产投资累计增长系列（datahub 房地产/固定资产投资族）

## 口径说明

- 覆盖（glob 机械匹配 registry free_json key）：`*_fixed_investment`（4）+ `shang_pin_fang_sell_area_growth`、`fang_di_chan_new_start_area_growth`、`shang_pin_zhu_zhai_new_start_area_growth`、`shang_pin_zhu_zhai_sell_area_growth`（4 显式）+ b3 补录 `fixed_investment`（总体固投累计增长，窗口未实测；不匹配 *_fixed_investment glob，显式列出），共 **9 key**。
- 定义按 registry name/description 原值：房地产 4 key 为销售面积/新开工面积累计增长率（商品房 vs 商品住宅两个池）；固投 4 key 为民间/第一/第二/第三产业固定资产投资额累计增长，明示"数据来自国家统计局"。全部为**累计同比口径**（年初至今累计值对上年同期，按统计局惯例推断，站点未声明）。
- 窗口分组（2026-11-28 preview 审计实测，频率按点数/年推断）：

| 窗口组 | key | points | first→last | 频率推断 |
| --- | --- | --- | --- | --- |
| 房地产 | shang_pin_fang_sell_area_growth、fang_di_chan_new_start_area_growth、shang_pin_zhu_zhai_new_start_area_growth、shang_pin_zhu_zhai_sell_area_growth | 4421 | 2008-12-31→2026-11-27 | 246.9 点/年≈交易日尺度；月度累计统计按日频尺度前向填充（推断，须采样核实） |
| 固定资产投资（**停更**） | ng_fixed_investment、sec_fixed_investment、first_fixed_investment、third_fixed_investment | 161 | 2012-03-31→2025-07-31 | 12.1 点/年≈12 月/年 → 月频；**停更/滞后 2025-07-31** |

- 命名陷阱：`ng_fixed_investment` 的 ng=民间（name 为准，key 名无"民间"字样）；`shang_pin_fang`（商品房）与 `shang_pin_zhu_zhai`（商品住宅）池不同，住宅⊂商品房；`fang_di_chan_new_start_area_growth` description 写"新开工施工面积"，与 name"新开工面积"措辞差异未解释，以 name 为准并待核。
- 固投组末端 2025-07-31 落后审计日约 16 个月，为停更事实，不是普通滞后；停更后不得外推。
- ClickHouse 映射：`legulegu.series`，series_id=chartKey 原值（`ng_fixed_investment`、`shang_pin_fang_sell_area_growth`…；datahub 约定，与产品页 `<endpoint_slug>:<param>:<field>` 不同，管道建设中仅引用约定）。

## 计算步骤

1. 按 ACCESS.md 配方建立会话（浏览器 UA GET 页面取 cookie，GET /stockdata/a-ttm-lyr 取 _csrf meta），token=MD5(当天日期)。
2. POST `/api/get-aggregation-data/preview`，带 X-CSRF-TOKEN 头，8 key 一批（≤20/批），限速 ≤1 请求/3 秒。
3. 按 keys 顺序对齐 series 与 xAxis；restrict=true 即无权限（本族已审计 free_json）；检查末端日期（固投组停更于 2025-07-31）。
4. 房地产与固投分别存储，频率标签随 key 落库（日频尺度前向填充待核/月频停更）。
5. 房地产组采样核实是否月度累计值前向填充；固投组打停更标记，仅用于历史分析。
6. 需要单月同比时自算累计值差分（注明窗口与口径），不得把累计同比当单月同比。
7. 输出附 chartKey、区间、数据日期与停更说明。

## 解读注意

- 销售 vs 新开工的领先滞后关系（通用解读标注）：新开工领先未来供给，销售领先房企回款与投资意愿；销售回暖而新开工仍负=去库存阶段，新开工转正滞后于销售（解读，推断）。
- 民间固定资产投资是内生动能代理（解读）：民间投资累计增长相对整体投资走弱时，提示内生需求不足；该组已停更（2025-07），只能作历史观察，不得外推当期动能。
- 累计同比口径平滑但滞后：年初基数效应会使累计同比在年初剧烈波动，拐点判断须结合单月差分（自算，注明口径）。
- 房地产日频尺度点若为前向填充，日度"变化"多为填充伪影，不得当日度信号；与 in-0039 发电量/货运量等实物量指标交叉印证地产链景气。
- 本条目 candidate，引用须标注未验证；preview 窗口不是全历史，长周期分析须另取全量数据。
