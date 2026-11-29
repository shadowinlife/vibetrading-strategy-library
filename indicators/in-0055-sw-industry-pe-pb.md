---
id: in-0055
type: indicator
title: 申万行业滚动PE/PB系列（自持可得 ashare.idx_sw_daily，原 datahub sw_pe/sw_pb 族 62 key）
status: candidate
markets:
- ashare
asset_classes:
- equity
- industry
horizon: 日频（ashare.idx_sw_daily 实测 2000-01-04→2026-11-27），中长期行业估值观察
related:
- in-0001
- in-0005
- in-0006
- in-0056
- in-0058
formula: |
  官方申万行业指数 PE（滚动TTM）/PB 直取：PE = ashare.idx_sw_daily.pe，PB = ashare.idx_sw_daily.pb，
  按 ts_code（如 801150.SI）+ trade_date 取数，无需自行计算（官方现成发布值）。
  口径说明：整体法（行业成分股总市值/成分股盈利或净资产）为申万官方指数发布口径的通行理解，
  以官方指数发布口径为准，不再推断站点口径；pe 为滚动 TTM。
  参数维度：申万行业指数代码（ashare 689 指数，含一级/二级/三级；原 legulegu 族仅一级 31 行业 PE/PB 共 62 key）。
data_source: |
  自持 ClickHouse（宿主 47.98.53.40，库 ashare，ch-ashare-sync 经 Tushare 官方源同步）：
  **ashare.idx_sw_daily**（申万行业指数日线，官方申万宏源指数，legulegu 转引的同源）：
  列 ts_code(String,如801150.SI), trade_date(Date), name, open, low, high, close, change, pct_change,
  vol, amount, pe(Nullable Float64,滚动TTM), pb, float_mv, total_mv。
  实测规模：2,397,839 行 / 689 指数 / 2000-01-04→2026-11-27；层级：申万一级 59 + 二级 238 + 三级 573（idx_sw_classify）。
  实测样本：801150.SI 医药生物 2026-11-27 close=7183.89 pe=28.89 pb=2.4。
  series_id 映射：legulegu chartKey sw_pe_801150.si / sw_pb_801150.si ↔ ashare idx_sw_daily.ts_code='801150.SI'
  （代码段相同，后缀 .si↔.SI）；行业名以 idx_sw_daily.name / idx_sw_classify 为准。
  覆盖：ashare 689 指数 ⊇ legulegu 62 key（一级 31 PE/PB），ashare 覆盖更广（含二/三级）。
  legulegu 降为**方法参考**（指标定义/口径学习来源，非数据源，ADR-0007）：原 datahub sw_pe_*.si（31）+ sw_pb_*.si（31）
  共 62 key 均 vip_blocked 为历史权限事实，不再爬取、不再作为取数路径。
computation: |
  1. 直取：SELECT ts_code, trade_date, name, pe, pb FROM ashare.idx_sw_daily
     WHERE ts_code IN (<目标行业指数代码，如 '801150.SI'>) AND trade_date BETWEEN <起> AND <止> ORDER BY ts_code, trade_date；
  2. pe/pb 为官方发布值，不做二次计算；pe 为 Nullable，NULL（亏损行业等）如实保留并标注，不得填 0 或剔除后静默；
  3. 行业名与层级以 idx_sw_daily.name / ashare.idx_sw_classify 为准；一级 59 个指数代码多于现行 31 个一级行业，
     含历史分类版本（推断），跨版本比较前按 idx_sw_classify 核对版本归属并打断点标记；
  4. 二/三级指数的 pe/pb 可用性逐指数实测（Nullable），不得假设全 689 指数均有估值列；
  5. 与 in-0001 自算申万整体法、in-0062 中证行业系列交叉核对口径后再比较；输出附数据日期与官方口径说明。
unit: 倍（PE/PB，无量纲）
sources:
- title: Tushare 申万行业日线行情接口文档（sw_daily，ashare.idx_sw_daily 官方同源；自持 CH 宿主 47.98.53.40 库 ashare 经 ch-ashare-sync 同步，2026-11-29 实测 2,397,839 行/689 指数）
  url: https://tushare.pro/document/2?doc_id=327
  date: '2026-11-29'
- title: 乐咕乐股网：数据中心 data-hub（方法参考：指标定义/口径学习来源，非数据源，ADR-0007；原 sw_pe/sw_pb 族 62 key vip_blocked 为历史事实）
  url: https://www.legulegu.com/stockdata/data-hub
  date: '2026-11-29'
intended_use: 观察申万行业估值水平与跨行业比较，配合 in-0001 历史分位框架判断行业高估/低估与估值均值回归机会；自持直取，无需外部权限。
limitations: |
  ADR-0007 自持转向：本族由 blocked_by_permission 转 candidate——自持 ashare.idx_sw_daily 已含官方申万指数同源
  pe/pb，legulegu 会员墙对申万族形同虚设；legulegu 仅作方法参考，不再爬数据。
  pe 为 Nullable Float64：亏损行业可能 NULL，读数缺失须如实标注，不得臆造。
  行业分类版本修订断点：一级 59 个指数代码含历史分类版本（推断），版本修订使历史不可比，跨版本须按 idx_sw_classify 对齐。
  与中证分类（in-0062）行业边界不同，跨分类比较前先对齐行业定义；与 in-0001 自算整体法口径亦须核对后再比较。
  官方指数发布口径（整体法细节/亏损剔除）以官方为准，本条目不再推断站点口径；二/三级 pe/pb 可用性须逐指数实测。
created: '2026-11-29'
updated: '2026-11-29'
---

# 申万行业滚动PE/PB系列（自持可得 ashare.idx_sw_daily，原 datahub sw_pe/sw_pb 族 62 key）

## 口径说明

- ADR-0007 自持转向：外部站点（legulegu）只作指标方法参考，不再爬数据；本族 PE/PB 改由自持 ClickHouse ashare.idx_sw_daily 官方发布值直取，status 由 blocked_by_permission 转 candidate。
- 数据事实（brain 2026-11-29 实测）：ashare.idx_sw_daily 共 2,397,839 行 / 689 指数 / 2000-01-04→2026-11-27；层级：申万一级 59 + 二级 238 + 三级 573（idx_sw_classify）。实测样本：801150.SI 医药生物 2026-11-27 close=7183.89 pe=28.89 pb=2.4。
- 覆盖：ashare 689 指数 ⊇ legulegu 62 key（一级 31 PE/PB），ashare 覆盖更广（含二/三级）；二/三级 pe/pb 可用性逐指数实测。
- series_id 映射：legulegu chartKey `sw_pe_801150.si`/`sw_pb_801150.si` ↔ ashare `idx_sw_daily.ts_code='801150.SI'`（代码段相同，后缀 .si↔.SI）；行业名以 idx_sw_daily.name / idx_sw_classify 为准。
- 原 legulegu 一级 31 行业参数表（801010 农林牧渔、801030 基础化工、801040 钢铁、801050 有色金属、801080 电子、801110 家用电器、801120 食品饮料、801130 纺织服饰、801140 轻工制造、801150 医药生物、801160 公用事业、801170 交通运输、801180 房地产、801200 商贸零售、801210 社会服务、801230 综合、801710 建筑材料、801720 建筑装饰、801730 电力设备、801740 国防军工、801750 计算机、801760 传媒、801770 通信、801780 银行、801790 非银金融、801880 汽车、801890 机械设备、801950 煤炭、801960 石油石化、801970 环保、801980 美容护理）保留为方法参考；自持取数以 idx_sw_classify 现行分类为准。
- 与现有条目关系：in-0001 主口径为申万整体法自算+中证行业免费子集；本族是官方申万指数现成 PE/PB 直取，related 互链不重复定义。in-0056 行业收盘价、in-0058 行业拥挤度同参数表。

## 计算步骤

1. 直取：`SELECT ts_code, trade_date, name, pe, pb FROM ashare.idx_sw_daily WHERE ts_code IN (<目标行业指数代码>) AND trade_date BETWEEN <起> AND <止> ORDER BY ts_code, trade_date`；
2. pe/pb 为官方发布值（pe 滚动 TTM），不做二次计算；pe 为 Nullable，NULL（亏损行业等）如实保留并标注，不得填 0 或静默剔除；
3. 行业名与层级以 idx_sw_daily.name / ashare.idx_sw_classify 为准；一级 59 个指数代码多于现行 31 个一级行业，含历史分类版本（推断），跨版本比较前核对版本归属并打断点标记；
4. 二/三级指数的 pe/pb 可用性逐指数实测，不得假设全 689 指数均有估值列；
5. 与 in-0001 自算申万整体法、in-0062 中证行业系列交叉核对口径后再比较；输出附数据日期与官方口径说明。

## 解读注意

- 行业 PE 高低须结合盈利周期：亏损面大的行业 PE 失真（pe 可能 NULL），改用 PB（idx_sw_daily.pb）或正常化盈利（通用解读）。
- 申万分类与中证分类（in-0062）行业边界不同，跨分类比较前先对齐行业定义。
- 整体法口径以官方指数发布为准，不再推断站点口径；与 in-0001 自算值比较前先核对口径差异。
- 历史分位须注明所用窗口与分类版本断点；行业分类版本修订处历史不可比，长周期分析先按 idx_sw_classify 对齐版本。
