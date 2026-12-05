# 长程任务拆解：从手工采集到 Agent Swarm pipeline

本文件把「自动化 Agent Swarm 集群持续从公开领域采集经验、完善策略并写入仓库」这一长期目标，拆解为相互独立、可分别推进与验收的小问题。每个小问题定义一个**机器可检查的接口**（gate），自动化即逐步用机器替换接口两侧的手工劳动。本轮（2026-12-04）的手工编排就是 pipeline v0：采集 agent → 条目写作 agent → register 门 → 验证 → 文档同步。

## 拆解原则

1. **接口独立**：每个小问题的输入/输出是明确契约，可单独替换实现（如采集渠道适配器坏了不影响验证引擎）。
2. **机器门优先**：能用 `library.py register/validate/index` 或测试检查的，不靠人眼；人眼只评审机器查不了的（来源真实性、适用边界、正文质量）。
3. **诚实纪律贯穿**：来源可核验、数字有归属、作者宣称与独立复测分离、状态与 evidence 绑定、代理/镜像读取注明。candidate 一律「未验证，仅供参考」。
4. **增量自动化**：先手工跑通一轮（v0），再把重复步骤固化为脚本/调度（v1），最后引入 swarm 编排与经验反馈（v2）。不一步到位。

## 小问题清单

### P1 条目契约与标签体系 ✅ 本轮完成

- **问题**：策略经验要以什么结构入库，才能被人读、被 agent 过滤、被机器校验？
- **接口**：`schema.md`（字段定义）+ `library.py register/validate/index`（机器门）+ `index.json`（agent 消费面）。
- **现状**：schema v2 已落地——`markets` 闭集增 `futures`；新增可选 `frequency`（hft/intraday/daily/weekly/monthly/quarterly/event，决策频率，与 horizon 持有期正交）、`completeness`（full_rules/partial_rules/idea_only，规则完善度，与 status 验证状态正交）、`tags`（自由分类标签）；index.json 输出三新字段。43 测试全过，94 条目 0 违规，向后兼容。存量 17 条 kn/st 已回填标签。
- **验收**：新条目 `register` 通过；`validate` 0 违规；`index` 字段齐全；旧条目不受影响。
- **下一步**：标签词表随采集批次演进（新策略家族出现时扩 tags 约定，不扩闭集除非必要）。

### P2 采集渠道适配器 🔶 首批完成

- **问题**：公开策略来源分散且各有访问障碍，如何稳定产出「规则 + 已验证来源 + 完善度评估」的结构化采集报告？
- **接口**：采集报告（每条策略含：名称/市场/频率/选股→入场→出场→仓位规则与阈值/来源 title+url+date/完善度/局限/回测所需数据）。来源 URL 必须经 fetch 核验；数字必须归属；镜像/代理读取注明。
- **现状（首批 4 路并行）**：
  - JoinQuant：桌面页 JS 渲染 + 地域拦截 → `detailMobile?postId=` 可取标题/作者/日期/引言；**完整代码走 GitHub 镜像**（HiRenyi/EasyQuant、hugo2046/QuantsPlaybook、charliedream1/ai_quant_trade、WAYLON/ashare-quant-strategies）。原帖 URL 作 provenance，镜像作规则来源，双引用。
  - GitHub：clone/raw 可靠（qlib、vnpy_ctastrategy、freqtrade-strategies、WorldQuant_alpha101_code、alpha191 等）。
  - 论文：arXiv/SSRN/NBER/Springer 摘要页可靠；PDF 需文本抽取；效应量/t 值/样本期只取已核验页面。
  - 雪球/青知识/iamquant/zpyztech 等：部分域名拦截 → `r.jina.ai` reader 代理可取全文，注明代理读取。
- **未适配渠道**：bilibili/youtube（视频转写未做）、淘股吧（二手汇编，质量分层）、知乎（搜索受限，未核验不引用）。
- **验收**：报告中每条策略的来源可复核；无编造 URL/数字；完善度分级与规则实际齐全度一致。
- **下一步**：把「镜像优先 + 原帖 provenance」固化为 JoinQuant 适配器脚本；视频渠道做转写适配器；每轮采集先 `library.py search` 去重。

### P3 来源核验与证据衰减 ⬜ 待建

- **问题**：入库来源会失效（删帖/改版/域名拦截），已验证结论会随 regime 衰减，如何持续监控？
- **接口**：周期性 link-check（sources[].url 可达性）+ evidence 衰减扫描（VT 已有 `feat/strategy-evidence-decay` 分支可复用）；失效来源降级标注，衰减证据触发重验。
- **现状**：本轮采集已做一次性 fetch 核验；register 只查 URL 格式不查可达性。
- **下一步**：独立脚本定期重验 sources；与 VT evidence-decay 对接；衰减条目状态流转附新证据。

### P4 数据层 🔶 本轮摸清

- **问题**：验证用什么数据，口径如何声明，全市场/小市值/事件数据从哪来？
- **接口**：统一取数路径 + 口径声明（复权 qfq/raw、volume 手/股、amount 元/千元）。
- **现状（已核验）**：
  - 本地面板 `/Users/mgong/LegoNanoBot/Vibe-Trading/research/quantsplaybook/data/`（1.1GB）：1437 只 A 股（沪深300∪中证500 PIT 并集），2017-01-03→2026-09-01，qfq，OHLCV+amount+turnover+pe/pb+isST；`indices/index_close.parquet`（2014→2026-09）；`constituents/universe.json`（19 个 PIT 日期）；manifest `PROVENANCE.md`/`validation_report.md`。**非小市值宇宙**。
  - ClickHouse 全市场（DB `ashare`，67 表，1990→2026-12-04）：`stk_factor_pro` 18.77M 行/6174 只/261 列（含 `circ_mv`/`total_mv`/`ma_bfq_250`/`ma_hfq_250`/pe/pb，价格 raw）；事件表 `stk_st_daily`/`stk_suspend`/`stk_limit`。**本地 Mac 直连被拒 → SSH 隧道**：`ssh -N -L 18123:172.24.165.51:8123 prod-ecs-156`，env `CLICKHOUSE_HOST=127.0.0.1 CLICKHOUSE_PORT=18123 CLICKHOUSE_DATABASE=ashare` + 服务器 .env 凭据。已验证本地 loader 经隧道取数 465 行至 2026-12-04。
  - Tushare token 本地可用（8000+ 积分，qfq，`daily_basic` 有 circ_mv）；Tencent 免费 qfq。
- **口径纪律**：CH 价格 raw，长周期总收益claim须用复权数据（Tushare/Tencent loader 或本地 qfq 面板）；CH 用于宇宙/事件/市值过滤。run_card 记录 data_sources 与 caliber_warning。
- **缺口**：小市值 PIT 成分（399101 历史成分）与退市收益—— survivorship 处理需专门数据；分钟级数据（日内策略验证）未盘点。
- **下一步**：把隧道+取数固化为数据访问脚本；补 399101 PIT 成分与退市表；声明每轮回测口径。

### P5 验证引擎 🔶 方法已明，入口有 bug

- **问题**：给定规则与数据，如何机械地产出可复核的回测证据并判定状态？
- **接口**：`run_dir`（config.json + code/signal_engine.py）→ VT daily 引擎 → artifacts（metrics/equity/trades/ohlcv）→ analysis.json → 条目 evidence。证据阶梯 backtest→holdout→shadow→live（当前只到 holdout）。
- **方法论（沿用前轮，claim-based 非 7 门）**：规则忠实实现并声明操作化边界；真实数据次日开盘成交含成本；同口径 B&H 基准；子区间稳健（ halves/年度/2022 压力）；claim 专属统计检验（截面分位价差/事件研究，naive+非重叠+Newey-West）；参数与成本敏感性；执行完整性（mask=翻转日、fills⊆mask、prep vs artifact rtol 1e-5）；判定映射：**validated=预先声明的机制 claim 跨市场/窗口成立（不要求跑赢 B&H）**，research_only=机制可跑但预测 claim 弱/混合，rejected=显著反证，blocked=缺数据/权限。holdout：warmup 自 2022-01，评估 2024-01-01→2026-11-25，冻结参数只改窗口。
- **已知 bug（重要）**：mymain worktree（commit c69221cd6）`python -m backtest.runner` 与 MCP `backtest` 工具均因 `_execute_stages` 引用未定义 `roots` 而 NameError（回归自 d4223c9345，2026-11-23）。**已验证 workaround**：调用前注入模块全局 `R.roots = FileRoots.from_config(get_env_config().api)` 再 `R.main(run_dir)`。run_dir 须在允许根（`~/.vibe-trading/runs`）或设 `VIBE_TRADING_ALLOWED_RUN_ROOTS`。上游一行修复（把 roots 传入 `_execute_stages`）待提交。
- **日内策略边界**：打板/竞价类决策依赖盘口/封单/排队，日线只能近似「次日低开买入」等可观测部分；不可近似部分必须在条目 limitations 与验证证据中显式声明，不得用日线回测冒充日内执行验证。
- **下一步**：修 runner bug（上游）；固化截面轮动引擎模板（小市值/多因子）；为首板低开等可日线化策略写验证脚本；holdout 深化。

### P6 台账与文档同步 🔶 本轮部分完成

- **问题**：库内条目、index、持有策略列表文档、VT strategy_store 台账如何保持一致？
- **接口**：`index.json`（机器生成）+ `docs/strategy-list.md`（由 index 生成，不手编）+ `vt_artifact_id` 交叉引用 VT 台账（`promote_strategy`/`sdm_register`，代码门：state success/metrics/finite equity/trades>0）。
- **现状**：index 已含新标签字段；持有列表文档与生成脚本本轮建立。
- **下一步**：每批条目入库后重生成 index + 列表；验证通过的策略经 promote/sdm_register 回写 vt_artifact_id；文档与代码一致性由生成保证。

### P7 编排自动化 ⬜ 待建（v1→v2）

- **问题**：如何把 P2-P6 串成可调度、可并行、不冲突的 swarm pipeline？
- **接口**：调度器（触发采集轮）+ 去重（search 命中则跳过/合并）+ **ID 分配服务**（并行 agent 不撞号，本轮用号段预分配手工解决）+ 质量门（register→评审→验证）+ 人审边界（正典纪律：合并走 git 评审，自动只到 candidate 起草与验证证据）。
- **现状**：本轮手工编排 = v0（4 路采集并行 + 4 路写作并行 + 号段隔离 + 中央 validate/index）。
- **下一步**：v1 把号段分配/去重/重生成固化为脚本；v2 引入调度与 agent 集群，人只评审边界与状态流转。

### P8 经验反馈 ⬜ 待建

- **问题**：验证结论如何反哺采集与策略完善，让库成为 swarm 的记忆？
- **接口**：验证发现 → 采集优先级（如打板「全成交 +1.44%/笔 vs 可执行 -0.06%/笔」→ 优先采集执行现实变体；小市值 regime 知识 → 按 regime 过滤候选）→ 条目 combination_hints/related 更新 → 下一轮采集带着库内经验去重与定向。
- **现状**：本轮已把负面证据（连板龙头 -86.96%、小市值失效史、个股年线负超额）写入条目风险节，作为反馈 v0。
- **下一步**：把「验证结论→采集提示」结构化；库内 related/combination_hints 随验证演进。

## 本轮执行记录（2026-12-04）

- P1：schema v2 + library.py + tests + SKILL/agents-patch 同步；存量 17 条回填标签。
- P2：4 路采集（打板龙头/250日线小市值/GitHub多因子/论文因子），来源经 fetch/镜像/代理核验。
- P4：摸清本地面板/CH 隧道/Tushare/Tencent 与口径；验证 CH 隧道取数。
- P5：发现并绕过 runner roots bug（workaround 已验证）；明确 claim-based 方法论与日内边界。
- 条目写作：4 路并行完成，**新增 34 条**（策略 st-0015..0029 共 15 条；知识 kn-0004..0011 共 8 条；指标 in-0078..0088 共 11 条）。st-0030 因来源缺 TopK/DropN 阈值/仓位/成本模型合理跳过。全库 **128 条，validate 0 违规，43 测试过**，index + docs/strategy-list.md 已重生成。
- P6：scripts/gen_strategy_list.py 生成器 + docs/strategy-list.md 落地；README 状态计数改为指向生成列表。
- 验证（首批完成）：3 路并行，claim-based 判定，证据入 evidence/st-XXXX/（各 21–24 文件，含脚本/config/metrics/equity/analysis.json/README）：
  - **st-0021 小市值轮动 → validated（有界版本）**：PIT 重构中小板综指（002/003 全体含 55 退市股，无幸存者偏差），hfq 总收益，2010–2026（16.9 年）。规模溢价 D1−D10 +1.07%/月（NW lag3 t=2.22），策略 41.1% CAGR ≫ 同口径 EW 10.1%；2017/2024-02/2024-04 三压力窗口确认 regime 脆弱。作者"年化100%"未被支持。仅 backtest 层，holdout 待深化；容量 ~¥185 万、克隆拥挤未建模。
  - **st-0020 MA250 指数择时 → research_only**：主规则 confirm3 全窗口 MDD 反深于 B&H（负 carry 复合）、holdout 不成立；cross1 长窗口改善但 holdout≈噪声；3 日确认未改善无确认；2022 全年空仓完美避熊。混合证据。
  - **st-0015 首板低开 → research_only**：双低首板次日反弹方向显著（非重叠 t=3.16/NW t=3.10），但核心出场 11:28/14:50 分钟级不可复现——VT 组合出场 bar 移一格即 +283%→+30.7%，实证日线近似太粗；低开入场避开排队税。不予转正。
- 交叉引用：打板家族 st-0015..0019 ↔ kn-0011（涨停触及效应）双向链接；kn-0011 ↔ st-0018。
- 全库终态：**128 条，validate 0 违规，43 测试过**，index + docs/strategy-list.md 重生成。状态分布：validated 8、research_only 14、rejected 2、candidate 85、blocked_by_permission 19。

## 已知风险与边界

- **runner bug**：mymain 官方回测入口当前不可用，workaround 已验证；上游修复前所有验证脚本走注入式调用。
- **部署认知纠正**：远程 prod-ecs-156 跑的是旧 `mymain-engine-bridge`（v0.1.15，无 strategy_library），**不是 mymain**；mymain 代码在本地 worktree `Vibe-Trading-wt/mymain-boot`；本地无 docker 容器。
- **数据口径**：CH raw vs 面板/Tushare qfq；长周期收益 claim 必须用复权；volume 手、amount 千元（CH）vs 元（面板）。
- **日内不可回测部分**：打板封单/排队/竞价撮合细节日线无法复现，只能近似可观测部分并显式声明。
- **来源访问**：JoinQuant 地域拦截/JS → 镜像 provenance；部分域名 → r.jina.ai 代理；视频渠道未适配。
- **小市值数据缺口**：399101 PIT 成分与退市收益未持有，survivorship 偏差须在验证中声明或补数据。
