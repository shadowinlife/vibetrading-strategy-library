---
id: in-0056
type: indicator
title: 申万行业指数收盘价系列（自持可得 ashare.idx_sw_daily，原 datahub sw_close 族 162 key）
status: candidate
markets:
- ashare
asset_classes:
- equity
- industry
- index
horizon: 日频（ashare.idx_sw_daily 实测 2000-01-04→2026-11-27），行业趋势与轮动观察
related:
- in-0043
- in-0057
- in-0058
- in-0069
formula: |
  申万行业指数收盘价直取：close = ashare.idx_sw_daily.close，按 ts_code（如 801150.SI）+ trade_date 取数，指数点。
  复权/编制以官方申万指数口径为准（价格指数）；官方申万宏源指数编制，legulegu 转引的同源。
  参数维度：申万行业指数代码（ashare 689 指数，含一级/二级/三级；原 legulegu 族 162 key 为一级+二级）。
data_source: |
  自持 ClickHouse（宿主 47.98.53.40，库 ashare，ch-ashare-sync 经 Tushare 官方源同步）：
  **ashare.idx_sw_daily**（申万行业指数日线，官方申万宏源指数）：
  列 ts_code(String,如801150.SI), trade_date(Date), name, open, low, high, close, change, pct_change,
  vol, amount, pe(Nullable Float64,滚动TTM), pb, float_mv, total_mv。
  实测规模：2,397,839 行 / 689 指数 / 2000-01-04→2026-11-27；层级：申万一级 59 + 二级 238 + 三级 573（idx_sw_classify）。
  实测样本：801150.SI 医药生物 2026-11-27 close=7183.89 pe=28.89 pb=2.4。
  series_id 映射：legulegu chartKey sw_close_801150.si ↔ ashare idx_sw_daily.ts_code='801150.SI'
  （代码段相同，后缀 .si↔.SI）；行业名以 idx_sw_daily.name / idx_sw_classify 为准。
  覆盖：legulegu 162 key（一级+二级）⊂ ashare 689（含三级）。
  legulegu 降为**方法参考**（指标定义/口径学习来源，非数据源，ADR-0007）：原 datahub sw_close_*.si 共 162 key
  均 vip_blocked 为历史权限事实，不再爬取、不再作为取数路径。
computation: |
  1. 直取：SELECT ts_code, trade_date, name, close FROM ashare.idx_sw_daily
     WHERE ts_code IN (<目标行业指数代码>) AND trade_date BETWEEN <起> AND <止> ORDER BY ts_code, trade_date；
  2. close 为官方发布值（价格指数口径），不做复权换算；收益率用 pct_change 直取或 close 环比自算（声明口径）；
  3. 行业名与层级（一级/二级/三级）以 idx_sw_daily.name / ashare.idx_sw_classify 为准，不按代码段自行假设层级；
  4. 跨行业比较注意指数基期差异（点位绝对值不可直接互比，用收益率/相对强弱）；
  5. 与 in-0043（A股宽基）、in-0069（中证指数）池不同，不重复编制；输出附数据日期与官方价格指数口径说明。
unit: 指数点
sources:
- title: Tushare 申万行业日线行情接口文档（sw_daily，ashare.idx_sw_daily 官方同源；自持 CH 宿主 47.98.53.40 库 ashare 经 ch-ashare-sync 同步，2026-11-29 实测 2,397,839 行/689 指数）
  url: https://tushare.pro/document/2?doc_id=327
  date: '2026-11-29'
- title: 乐咕乐股网：数据中心 data-hub（方法参考：指标定义/口径学习来源，非数据源，ADR-0007；原 sw_close 族 162 key vip_blocked 为历史事实）
  url: https://www.legulegu.com/stockdata/data-hub
  date: '2026-11-29'
intended_use: 观察申万行业指数趋势与相对强弱，供行业轮动、景气价格验证（与 in-0055 估值、in-0058 拥挤度组合）；自持直取，无需外部权限。
limitations: |
  ADR-0007 自持转向：本族由 blocked_by_permission 转 candidate——自持 ashare.idx_sw_daily 已含官方申万指数同源
  close，legulegu 会员墙对申万族形同虚设；legulegu 仅作方法参考，不再爬数据。
  指数基期差异：各行业指数基期/基点不同，点位绝对值跨行业不可直接互比，须用收益率或相对强弱。
  二级小样本：二级/三级行业成分少时指数易受单一个股影响（参照 in-0001 小样本警示）。
  编制/复权以官方申万指数口径为准（价格指数）；行业分类版本修订断点按 idx_sw_classify 对齐。
  与 in-0043（A股宽基指数收盘）、in-0069（中证指数收盘）池不同，不重复编制。
created: '2026-11-29'
updated: '2026-11-29'
---

# 申万行业指数收盘价系列（自持可得 ashare.idx_sw_daily，原 datahub sw_close 族 162 key）

## 口径说明

- ADR-0007 自持转向：外部站点（legulegu）只作指标方法参考，不再爬数据；本族收盘价改由自持 ClickHouse ashare.idx_sw_daily 官方发布值直取，status 由 blocked_by_permission 转 candidate。
- 数据事实（brain 2026-11-29 实测）：ashare.idx_sw_daily 共 2,397,839 行 / 689 指数 / 2000-01-04→2026-11-27；层级：申万一级 59 + 二级 238 + 三级 573（idx_sw_classify）。实测样本：801150.SI 医药生物 2026-11-27 close=7183.89 pe=28.89 pb=2.4。
- 覆盖：legulegu 162 key（一级+二级）⊂ ashare 689（含三级）；原站点二级 131 个（如 801011 林业ⅱ、801014 饲料、801081 半导体、801125 白酒ⅱ、801735 光伏设备、801782 国有大型银行ⅱ 等，name 带"ⅱ"后缀为站点原值）仅作方法参考，自持行业名以 idx_sw_daily.name / idx_sw_classify 为准。
- series_id 映射：legulegu chartKey `sw_close_801150.si` ↔ ashare `idx_sw_daily.ts_code='801150.SI'`（代码段相同，后缀 .si↔.SI）。
- 与现有条目关系：in-0043 覆盖 A 股宽基/风格指数收盘，本族是申万行业指数，参数维度不同，related 互链。

## 计算步骤

1. 直取：`SELECT ts_code, trade_date, name, close FROM ashare.idx_sw_daily WHERE ts_code IN (<目标行业指数代码>) AND trade_date BETWEEN <起> AND <止> ORDER BY ts_code, trade_date`；
2. close 为官方发布值（价格指数口径），不做复权换算；收益率用 pct_change 直取或 close 环比自算（声明口径）；
3. 行业名与层级（一级/二级/三级）以 idx_sw_daily.name / ashare.idx_sw_classify 为准，不按代码段自行假设层级；
4. 跨行业比较注意指数基期差异（点位绝对值不可直接互比，用收益率/相对强弱）；
5. 与 in-0043（A股宽基）、in-0069（中证指数）池不同，不重复编制；输出附数据日期与官方价格指数口径说明。

## 解读注意

- 行业指数相对强弱是轮动线索，但指数点位受编制方法（权重/成分调整）与基期差异影响，跨行业比较用收益率而非点位（通用解读）。
- 二级/三级行业样本少时指数易受单一个股影响（参照 in-0001 小样本警示）。
- 复权/编制以官方申万指数口径为准（价格指数），不再推断站点口径；历史分位须注明所用窗口与分类版本断点。
- 行业分类版本修订处历史不可比，长周期分析先按 idx_sw_classify 对齐版本。
