---
id: in-0047
type: indicator
title: 中国人口结构与出生死亡统计系列（datahub cn_pop_* 族，10 个 free key，5 key 停更 2007）
status: candidate
markets: [ashare]
asset_classes: [macro]
horizon: 年频统计（部分 key 返回混合密度点），长期结构观察
related: []
formula: |
  人口规模：cn_pop_struct_nmzrk=年末总人口（万人，12月31日24时，不含港澳台与海外华侨，description 原值）；
  cn_pop_struct_age15_to_65=15-64岁人口（万人，**key 字面 15_to_65，name 实为 15-64 岁，以 name 为准**）；
  cn_pop_struct_age65_to_14=65岁及以上人口（万人，**key 字面 65_to_14 易误读，name 实为 65 岁及以上，以 name 为准**）。
  抚养比：cn_pop_struct_lnfyb=老年抚养比（%）=老年人口/劳动年龄人口×100；cn_pop_struct_sefyb=少儿抚养比（%）=少儿人口/劳动年龄人口×100；
  cn_pop_struct_zfybl=总抚养比（%）=非劳动年龄人口/劳动年龄人口×100（description 定义）。
  少儿人口（b3 补录）：cn_pop_struct_age0_to_14=中国: 0-14岁人口(万人)（pass2 精审 free_json，窗口未实测）。
  出生死亡：cn_pop_rkcsl=人口出生率、cn_pop_rkswl=人口死亡率、cn_pop_rkzrzz=人口自然增长率=出生率−死亡率（description 原值）；
  **单位冲突：name 标 (%)，description 公式为千分率 ‰（出生率=年出生人口/年平均人口×1000‰），实际单位待核，不得默认 %**。
data_source: |
  legulegu data-hub 聚合探针端点 POST /api/get-aggregation-data/preview?token=<MD5(当天 YYYY-MM-DD)>，
  须带 X-CSRF-TOKEN 头（取法见 ACCESS.md），body {"requestedDataKeys":[...]}（每批 ≤20 key）；
  响应 xAxis/series/yAxisNames 与 keys 顺序对齐。glob cn_pop_* 在 registry 匹配 10 key，均 free_json（本条目）：
  cn_pop_struct_age15_to_65、cn_pop_struct_nmzrk、cn_pop_struct_age65_to_14、cn_pop_struct_lnfyb、cn_pop_struct_sefyb、
  cn_pop_struct_zfybl、cn_pop_rkcsl、cn_pop_rkswl、cn_pop_rkzrzz；
  b3 更新（2026-11-29）：第 10 key cn_pop_struct_age0_to_14（中国: 0-14岁人口(万人)）pass2 逐 key 精审释放为 free_json，
  窗口未实测（无 window_facts 记录），停更/续更以 preview 实测为准，不得类比 5 key 停更 2007 事实。
  频率与窗口以 window_facts.json（2026-11-28 preview 审计实测）为准，按 key 分组：
  - 年频（1.1 点/年≈1 点/年）：cn_pop_struct_age15_to_65、cn_pop_struct_nmzrk、cn_pop_struct_age65_to_14、
    cn_pop_struct_lnfyb、cn_pop_struct_sefyb 共 5 key，各 18 点 1990-12-31→2007-12-31。**停更 2007**（显著：末端 2007-12-31，
    距审计日 2026-11-28 已近 19 年），不得用于 2008 年及以后分析。
  - 混合密度（146.9 点/年）：cn_pop_struct_zfybl、cn_pop_rkcsl、cn_pop_rkswl、cn_pop_rkzrzz 共 4 key，
    各 5276 点 1990-12-31→2026-11-27。人口出生/死亡/抚养比本体为年度统计，146.9 点/年远高于年频、低于日频，
    推断为年度统计的前向填充/插值展开，待采样核实，**不得断言单一日频**。
  ClickHouse 映射：legulegu.series，datahub 系列 series_id=chartKey 原值（如 cn_pop_struct_nmzrk、cn_pop_rkcsl），
  与产品页端点族的 <endpoint_slug>:<param>:<field> 约定不同（ch-legulegu-sync 管道并行建设中，仅引用约定）。
computation: |
  1. 按 ACCESS.md 配方取会话 cookie 与 _csrf（GET /stockdata/a-ttm-lyr 取 meta），token=MD5(当天 YYYY-MM-DD，Asia/Shanghai)；
  2. POST preview，requestedDataKeys 按 ≤20 key/批 分批（本族 10 key 一批即可），限速 ≤1 请求/3 秒；
  3. 解析 xAxis/series，series 与 keys 顺序对齐；restrict=true 表示无权限（本族 10 key 已审计 free_json）；
  4. 按 key 落库，附 chartKey、窗口起点/末端与频率标签（年频/混合密度前向填充待核）；停更 2007 的 5 key 打停更标记；
  5. 混合密度 4 key 采样核实填充方式（相邻点重复模式/年内插值痕迹），核实前只按年度统计使用（每年取一个代表点）；
  6. 出生/死亡/自然增长率单位核实（name % vs description ‰ 冲突），核实前不做跨源数值比较；自然增长率=出生率−死亡率恒等式采样验证；
  7. 输出附数据日期、停更说明与单位待核声明。
unit: "人口为万人（name 明示）；抚养比为 %（name 明示）；出生率/死亡率/自然增长率 name 标 % 但 description 公式为千分率 ‰，单位冲突待核"
sources:
  - title: 乐咕乐股网：数据中心 data-hub（cn_pop_* 族 10 个 free key（b2 9 key 实测窗口 + b3 pass2 释放 cn_pop_struct_age0_to_14 窗口未实测））
    url: https://www.legulegu.com/stockdata/data-hub
    date: 2026-11-29
  - title: 国家统计局（人口统计；转引，站点未声明转引路径）
    url: https://www.stats.gov.cn/
    date: 2026-11-29
intended_use: 中国人口规模、年龄结构、抚养比与出生/死亡/自然增长率的长期结构观察，供老龄化、劳动力供给与消费结构等慢变量背景判断；不作择时信号。
limitations: |
  candidate 未验证。**5 key 停更 2007**（cn_pop_struct_age15_to_65/nmzrk/age65_to_14/lnfyb/sefyb，末端 2007-12-31），
  不得用于 2008 年及以后分析；2008 后人口结构须另取全量/更新数据。
  混合密度 4 key（5276 点，146.9 点/年）为年度统计的填充/插值展开推断，未采样核实，不得断言单一日频。
  出生/死亡/自然增长率单位冲突（name % vs description ‰），未核实前数值不可直接引用。
  key 字面误导：age15_to_65 实为 15-64 岁、age65_to_14 实为 65 岁及以上（以 name 为准）。
  年末总人口不含港澳台与海外华侨（description 原值），跨源比较须对齐口径。
  preview 窗口非全历史（18/5276 点两组）；b3 更新：cn_pop_struct_age0_to_14 pass2 精审释放为 free_json，窗口未实测（停更/续更待核），少儿人口规模缺口已补齐但窗口事实未定。
  人口是长期结构变量，不是择时信号。站点免责声明：数据来自第三方自动采集，不保证准确。
created: 2026-11-29
updated: 2026-11-29
---

# 中国人口结构与出生死亡统计系列（datahub cn_pop_* 族）

## 口径说明

- glob 族（机械匹配 registry key）：`cn_pop_*` 在 registry 匹配 **10 key，均 free_json**（本条目显式清单）：
  `cn_pop_struct_age15_to_65`、`cn_pop_struct_nmzrk`、`cn_pop_struct_age65_to_14`、`cn_pop_struct_lnfyb`、`cn_pop_struct_sefyb`、`cn_pop_struct_zfybl`、`cn_pop_rkcsl`、`cn_pop_rkswl`、`cn_pop_rkzrzz`、`cn_pop_struct_age0_to_14`（b3 pass2 精审释放，中国: 0-14岁人口(万人)，窗口未实测，停更/续更待核）。
- name 对照（registry 原值）：age15_to_65=中国: 15-64岁人口(万人)、nmzrk=中国-年末总人口(万人)、age65_to_14=中国: 65岁及以上人口(万人)、lnfyb=中国: 老年抚养比(%)、sefyb=中国: 少儿抚养比(%)、zfybl=中国: 总抚养比(%)、rkcsl=中国-人口出生率(%)、rkswl=中国-人口死亡率(%)、rkzrzz=中国-人口自然增长率(%)。
- 窗口分组（window_facts.json 实测，频率按点数/年推断）：

| 窗口组 | key | points | first→last | 点/年 | 频率推断 |
| --- | --- | --- | --- | --- | --- |
| 年频（**停更 2007**） | cn_pop_struct_age15_to_65、cn_pop_struct_nmzrk、cn_pop_struct_age65_to_14、cn_pop_struct_lnfyb、cn_pop_struct_sefyb | 18 | 1990-12-31→2007-12-31 | 1.1 | ≈1 点/年 → 年频；末端 2007-12-31，停更 |
| 混合密度 | cn_pop_struct_zfybl、cn_pop_rkcsl、cn_pop_rkswl、cn_pop_rkzrzz | 5276 | 1990-12-31→2026-11-27 | 146.9 | 年度统计前向填充/插值推断待核，不得断言单一日频 |

- 命名与口径陷阱：
  - **key 字面误导**：`cn_pop_struct_age15_to_65` 的 name 实为 **15-64 岁**人口；`cn_pop_struct_age65_to_14` 的 name 实为 **65 岁及以上**人口（不是 65→14 岁区间）。一律以 name 为准。
  - **单位冲突**：出生率/死亡率/自然增长率 name 标 (%)，但 description 公式为千分率（出生率=年出生人口/年平均人口×1000‰，死亡率/自然增长率同），实际单位待核，不得默认 %。
  - 自然增长率 = 出生率 − 死亡率（description 原值），可作恒等式采样验证。
  - 年末总人口指每年 12 月 31 日 24 时人口数，**不含港澳台与海外华侨**（description 原值）。
  - 抚养比定义（description）：老年/少儿/总抚养比 = 对应人口 / 劳动年龄人口 × 100，表示每 100 名劳动年龄人口负担的人数。
  - 停更 2007 的 5 key 与更新到 2026-11-27 的 4 key 不可拼接成"连续人口结构序列"。
- ClickHouse 映射：`legulegu.series`，series_id=chartKey 原值（`cn_pop_struct_nmzrk`、`cn_pop_rkcsl`…；datahub 约定，与产品页 `<endpoint_slug>:<param>:<field>` 约定不同，管道建设中仅引用约定）。

## 计算步骤

1. 按 ACCESS.md 配方建立会话（浏览器 UA GET 页面取 cookie，GET /stockdata/a-ttm-lyr 取 _csrf meta），token=MD5(当天日期，Asia/Shanghai)。
2. POST `/api/get-aggregation-data/preview`，带 X-CSRF-TOKEN 头，10 key 一批（≤20/批），限速 ≤1 请求/3 秒。
3. 按 keys 顺序对齐 series 与 xAxis；restrict=true 即无权限（本族 10 key 已审计 free_json）；检查末端日期（5 key 停更 2007-12-31，4 key 至 2026-11-27）。
4. 按 key 落库并附窗口/频率标签；停更 5 key 打停更标记，2008 后分析禁用。
5. 混合密度 4 key 采样核实填充方式，核实前按年度统计使用（每年取一个代表点，注明取法）；单位（% vs ‰）核实前不做跨源比较。
6. 自然增长率=出生率−死亡率恒等式采样验证；输出附 chartKey、区间、数据日期、停更与单位待核声明。

## 解读注意

- **人口是长期结构变量，不是择时信号**：老龄化、抚养比、出生率变化以年/十年计，对资产价格的影响经劳动力、消费、财政等慢渠道传导，不构成月度/日度交易依据。
- 停更 2007 的 5 key（总人口/15-64岁/65岁及以上/老年抚养比/少儿抚养比）不得用于 2008 年及以后分析；引用其"最新"读数即是误用。
- 混合密度 4 key 的日频尺度点若为年度统计前向填充，日度"变化"多为填充伪影；年内插值点同样不得当观测值（推断待核）。
- 出生/死亡/自然增长率单位未核实（name % vs description ‰）前，绝对读数差 10 倍量级，跨源比较与阈值设定都不可靠。
- 总抚养比（更新中）与老年/少儿抚养比（停更 2007）不可直接加总互验；0-14 岁人口 key（b3 释放）窗口未实测，结构拆分前须先核实其停更/续更状态。
- 年末总人口口径不含港澳台与海外华侨，与"全国总人口"其他口径比较须注明。
- 本条目 candidate，引用须标注未验证；preview 窗口不是全历史，长周期研究须另取全量数据。
