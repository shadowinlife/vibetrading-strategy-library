---
id: in-0058
type: indicator
title: 申万行业拥挤度系列（自持可得 ashare 自算：成交金额占比/等权换手率分位，原 datahub 62 key）
status: candidate
markets:
- ashare
asset_classes:
- equity
- industry
horizon: 日频（ashare 自算，分位滚动窗口自定义如 250 日须声明），行业抱团/拥挤观察
related:
- in-0048
- in-0018
- in-0019
- in-0059
formula: |
  自持计算两种拥挤度口径（均为**自算**，滚动窗口自定义须声明）：
  (a) 成交金额占比分位 = 行业 ashare.idx_sw_daily.amount ÷ 全市场（或申万一级合计）amount，
      得逐日占比序列，再取滚动历史分位（窗口自定义，如 250 日，须声明）。
  (b) 等权换手率分位 = 行业成分股等权平均换手率（个股换手率 = ashare.stk_daily.vol ÷ 流通股本 ashare.stk_share_float，
      单位须先对齐）的逐日序列，再取滚动历史分位（窗口自定义，须声明）；
      当日成分按 ashare.idx_sw_member_all 的 in_date/out_date point-in-time 取。
  参数维度：申万行业（原 legulegu 族为一级 31 行业，sw_amount_*.si 31 + sw_turnover_*.si 31 共 62 key）。
data_source: |
  自持 ClickHouse（宿主 47.98.53.40，库 ashare，ch-ashare-sync 经 Tushare 官方源同步）：
  **ashare.idx_sw_daily**（申万行业指数日线，官方申万宏源指数）：ts_code(String,如801150.SI), trade_date(Date),
  name, open, low, high, close, change, pct_change, vol, amount, pe(Nullable Float64,滚动TTM), pb, float_mv, total_mv；
  实测 2,397,839 行 / 689 指数 / 2000-01-04→2026-11-27（一级 59 + 二级 238 + 三级 573，idx_sw_classify）。
  **ashare.idx_sw_member_all**（申万成分股，point-in-time）：l1_code, l1_name, l2_code, l2_name, l3_code, l3_name,
  ts_code, name, in_date, out_date, is_new；实测 5919 行。
  **ashare.stk_daily**（个股日线）：ts_code, trade_date, open, high, low, close, pre_close, change, pct_chg, vol, amount。
  **ashare.stk_share_float**（流通股本）：个股换手率 = stk_daily.vol ÷ 流通股本（单位须先对齐，以 Tushare 口径为准）；
  注意 idx_dailybasic 虽有 turnover_rate 但仅 15 宽基指数，不能用于行业个股换手。
  amount 单位以 Tushare 为准（千元）。
  实测示例（brain 已算）：最新日申万一级成交额占比 电子26.71%/通信7.88%/机械设备7.72%。
  series_id 映射：legulegu chartKey sw_amount_801150.si / sw_turnover_801150.si ↔ ashare idx_sw_daily.ts_code='801150.SI'
  （代码段相同，后缀 .si↔.SI）；行业名以 idx_sw_daily.name / idx_sw_classify 为准。
  legulegu 降为**方法参考**（指标定义/口径学习来源，非数据源，ADR-0007）：原 datahub sw_amount_*.si（31）+
  sw_turnover_*.si（31）共 62 key 均 vip_blocked 为历史权限事实，不再爬取、不再作为取数路径。
computation: |
  (a) 成交金额占比分位（自算）：
  1. 逐日取行业 amount：SELECT ts_code, trade_date, amount FROM ashare.idx_sw_daily WHERE ts_code IN (<申万一级指数代码>)；
  2. 分母 = 全市场（或申万一级合计）当日 amount（合计口径须声明；一级合计用现行分类版本，避免历史版本重复计入）；
  3. 占比序列 = 行业 amount / 分母；再取滚动历史分位（窗口自定义，如 250 日，须声明），输出 0~100%；
  (b) 等权换手率分位（自算）：
  4. 对每个交易日 t 按 idx_sw_member_all（in_date<=t 且 out_date 为空或 >t）取行业当日成分；
  5. 个股换手率 = stk_daily.vol ÷ stk_share_float 流通股本（单位先对齐；停牌/无流通股本记录的个股剔除并声明）；
  6. 行业等权平均换手率 = 当日有效成分换手率算术平均，再取滚动历史分位（窗口自定义，须声明）；
  7. 输出附数据日期、"自算/窗口自定义"标签与分母/剔除规则声明；不声称还原 legulegu 原值；
     与 in-0048 指数成交额占比拥挤度交叉印证行业抱团。
unit: 分位数（0~100%，自算，滚动窗口自定义如 250 日须声明）
sources:
- title: Tushare 申万行业日线行情接口文档（sw_daily，ashare.idx_sw_daily 官方同源；自持 CH 宿主 47.98.53.40 库 ashare 经 ch-ashare-sync 同步）
  url: https://tushare.pro/document/2?doc_id=327
  date: '2026-11-29'
- title: Tushare 申万行业成分构成(分级)接口文档（index_member_all，ashare.idx_sw_member_all 同源，point-in-time 成分）
  url: https://tushare.pro/document/2?doc_id=335
  date: '2026-11-29'
- title: 乐咕乐股网：数据中心 data-hub（方法参考：指标定义/口径学习来源，非数据源，ADR-0007；原 sw_amount/sw_turnover 族 62 key vip_blocked 为历史事实）
  url: https://www.legulegu.com/stockdata/data-hub
  date: '2026-11-29'
intended_use: 判断行业资金抱团/拥挤程度，供行业轮动风险与抱团瓦解预警（与 in-0048 指数成交占比拥挤度、in-0055 估值组合）；自持自算，无需外部权限。
limitations: |
  ADR-0007 自持转向：本族由 blocked_by_permission 转 candidate——自持 ashare 可计算成交占比分位与等权换手率分位，
  legulegu 会员墙对申万族形同虚设；legulegu 仅作方法参考，不再爬数据。
  **分位滚动窗口自定义须声明**（如 250 日）：legulegu 原窗口未知，自算不声称还原原值，读数对窗口敏感，
  跨行业/跨期比较须先对齐窗口；读数必须标注"自算/窗口自定义"。
  等权换手率口径声明：流通股本（ashare.stk_share_float），vol 与股本单位须先对齐（以 Tushare 口径为准）；
  停牌/缺失剔除规则自定义并声明。amount 单位以 Tushare 为准（千元）。
  占比分母口径（全市场 vs 申万一级合计）须声明；一级合计用现行分类版本，历史版本指数（一级 59 含历史版本，推断）
  不得重复计入；成分 point-in-time 严格执行，避免前视。
  与 in-0048（指数成交额占比）池与口径不同：本族是申万行业分位数，不重复编制。
created: '2026-11-29'
updated: '2026-11-29'
---

# 申万行业拥挤度系列（自持可得 ashare 自算：成交金额占比/等权换手率分位，原 datahub 62 key）

## 口径说明

- ADR-0007 自持转向：外部站点（legulegu）只作指标方法参考，不再爬数据；本族改由自持 ClickHouse ashare 自算，status 由 blocked_by_permission 转 candidate。
- 两种自算口径：(a) 成交金额占比的滚动历史分位；(b) 行业成分股等权平均换手率的滚动历史分位。均为**自算**，滚动窗口自定义（如 250 日）须声明，不声称还原 legulegu 原值。
- 数据事实（brain 2026-11-29 实测）：ashare.idx_sw_daily 2,397,839 行 / 689 指数 / 2000-01-04→2026-11-27（一级 59 + 二级 238 + 三级 573，idx_sw_classify）；idx_sw_member_all 5919 行。实测示例（brain 已算）：最新日申万一级成交额占比 电子26.71%/通信7.88%/机械设备7.72%。
- 个股换手率需 stk_daily.vol ÷ 流通股本（ashare.stk_share_float）；idx_dailybasic 有 turnover_rate 但仅 15 宽基指数，不能用于行业个股换手。amount 单位以 Tushare 为准（千元）。
- series_id 映射：legulegu chartKey `sw_amount_801150.si`/`sw_turnover_801150.si` ↔ ashare `idx_sw_daily.ts_code='801150.SI'`（代码段相同，后缀 .si↔.SI）；行业名以 idx_sw_daily.name / idx_sw_classify 为准。
- 与现有条目关系：in-0048 为指数层面成交额占比拥挤度，本族为申万行业层面分位数拥挤度（自算），related 互链。

## 计算步骤

(a) 成交金额占比分位（自算）：

1. 逐日取行业 amount：`SELECT ts_code, trade_date, amount FROM ashare.idx_sw_daily WHERE ts_code IN (<申万一级指数代码>)`；
2. 分母 = 全市场（或申万一级合计）当日 amount（合计口径须声明；一级合计用现行分类版本，避免历史版本重复计入）；
3. 占比序列 = 行业 amount / 分母；再取滚动历史分位（窗口自定义，如 250 日，须声明），输出 0~100%。

(b) 等权换手率分位（自算）：

4. 对每个交易日 t 按 `idx_sw_member_all`（`in_date<=t` 且 `out_date` 为空或 `>t`）取行业当日成分；
5. 个股换手率 = `stk_daily.vol` ÷ `stk_share_float` 流通股本（单位先对齐；停牌/无流通股本记录的个股剔除并声明）；
6. 行业等权平均换手率 = 当日有效成分换手率算术平均，再取滚动历史分位（窗口自定义，须声明）；
7. 输出附数据日期、"自算/窗口自定义"标签与分母/剔除规则声明；不声称还原 legulegu 原值；与 in-0048 指数成交额占比拥挤度交叉印证行业抱团。

## 解读注意

- 成交占比分位与换手率分位同高=行业交易过热（资金+换手双拥挤），瓦解风险叠加（解读，推断）；单指标高可能是结构变化。
- 分位数是相对自身历史的读数，不是绝对占比；窗口自定义且未对齐前不得跨行业直接比较分位高低。
- 自算值必须标注"自算/窗口自定义"，不得当作 legulegu 原序列读数引用；实测示例（电子26.71%/通信7.88%/机械设备7.72%）是占比原值而非分位，引用时区分。
- 成分 point-in-time 严格执行（in_date/out_date），避免前视偏差；行业分类版本修订处历史不可比，先按 idx_sw_classify 对齐版本。
