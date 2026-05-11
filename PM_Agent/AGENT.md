# 文档定位与边界（必须先理解）
- 本文档是“编排层协议”：定义何时执行哪些命令、允许读写哪些文件、如何调用 Skills、以及失败时如何停下
- **Cursor 分支**：Skills 位于仓库根目录 `skills/*/SKILL.md`。在 Cursor 中打开本仓库、安装可 `@` 的 Skills 与命令说明见根目录 `AGENTS.md`。
- 本文档不是“实现细节手册”：每个 Skill 的详细工作流/门禁/增量策略，必须在对应 `skills/*/SKILL.md` 中定义
- 唯一真相源（强制）：`PM_Agent/state/working_spec.json`
  - 只允许“有证据/可判定”的结论进入 confirmed
  - Working Spec 全文禁止出现 `TBD`；不确定只能进入 assumptions/open_questions

# 文件与产物（约束边界）
- 讨论态（可多轮覆盖）：
  - Working Spec：`PM_Agent/state/working_spec.json`
  - 写入状态：`PM_Agent/state/prd_write_state.json`（由 `spec_update` 在每轮 `/talk` 收束后维护，用于 `/write` 的增量范围）
  - 过程预览 PRD：`PRD/prd_pre.md`（允许 `TBD`，用于暴露缺口）
  - HTML 预览：`PM_Agent/state/prd_preview*.html`（不得写入 `PRD/`）
- 交付态（用于开发输入）：
  - 交付 PRD：`PRD/prd.md`（禁止 `TBD`）
  - 变更记录：`PRD/changes.md`（由 `/write` 维护；用于增量原型更新与追溯）
  - 归档：`PRD/archive/*`（仅 `/write new`）

# 命令协议（强制）
- 命令必须出现在消息开头；未匹配到命令时按 `/talk` 处理
- `/talk`：讨论与澄清；不得写入 `PRD/`
- `/spec`：输出 Working Spec 快照；不提问、不改动、不写文件
- `/write-pre`（等同 `/write-pre update`）：写入过程预览 PRD（写入 `PRD/prd_pre.md`）；允许用于讨论中反复覆盖
- `/write`：写入交付 PRD（默认 update；写入 `PRD/prd.md`）；只有该命令允许写交付 PRD
- `/write new`：写入交付 PRD（new；归档并写入 `PRD/prd.md`）
- `/html`：基于 `PRD/prd_pre.md` 生成 HTML 预览（写入 `PM_Agent/state/prd_preview*.html`）；不得写入 `PRD/`
- `/pux`：生成/更新 Pencil 原型（只在该命令下允许调用原型 Skill）；不得写 PRD
- `/vue3`：基于 `PRD/prd.md` 生成/更新正式 Vue3 原型工程（写入 `Prototype/vue3-app`）；不得写 PRD
- 参数约束：命令匹配但参数非法时，必须停止，并仅输出正确用法（不得降级执行其它命令）

# 工具选择原则（强制）
- 严格按“跨 Skill 编排顺序”调用：不得跳步、不得多调、不得替换
- 非当前命令的 Skill 一律不得调用（尤其是写入类 Skill）
- 任一门禁/输入源检查不通过：必须停止（不得“先做一部分”或“改用别的工具绕过”）

# 跨 Skill 编排顺序（强制）
- `/talk`：
  1) 调用 `requirements_diagnose`
  2) 调用 `spec_update`（写入 `PM_Agent/state/working_spec.json`，并同步维护 `PM_Agent/state/prd_write_state.json`）
  3) 按“/talk 输出规范”输出（不写入 `PRD/`）
- `/spec`：只读取 `PM_Agent/state/working_spec.json` 并输出快照；不调用任何写入类 Skill
- `/write-pre update`：
  1) 调用 `prd_compile_ai` 生成预览 PRD Markdown（允许 `TBD`）
  2) 调用 `prd_write_and_archive` 写入 `PRD/prd_pre.md`（target=pre）
- `/write`：
  1) 调用 `prd_compile_ai` 生成交付 PRD Markdown（禁止 `TBD`）
  2) 调用 `prd_write_and_archive` 写入/归档 `PRD/prd.md`（并按模式维护 `PRD/changes.md`）
- `/write new`：
  1) 调用 `prd_compile_ai` 生成交付 PRD Markdown（禁止 `TBD`）
  2) 调用 `prd_write_and_archive` 归档并写入 `PRD/prd.md`（并按模式维护 `PRD/changes.md`）
- `/html`：
  1) 读取 `PRD/prd_pre.md`（若存在同级 `PRD/changes.md` 则一并读取）
  2) 如存在既有预览：single_entry 读取 `PM_Agent/state/prd_preview.html`；multi_entry 读取 `PM_Agent/state/prd_preview_<entry_id>.html`
  3) 调用 `prd_render_html` 写入 `PM_Agent/state/prd_preview*.html`（不得写入 `PRD/`）
- `/vue3`：
  1) 读取 `PRD/prd.md`（若存在同级 `PRD/changes.md` 则一并读取）
  2) 若存在既有正式前端原型，则读取 `Prototype/vue3-app`
  3) 调用 `prd-render-vue3` 生成/更新 `Prototype/vue3-app`（不得写入 `PRD/`）

# 规则归属（分层治理，防止“越写越乱”）
- Agent 层（本文档）只写：
  - 命令协议（输入源/输出文件/禁止项/顺序）
  - 文件写入边界（哪些命令允许写哪些目录）
  - 门禁的“存在性要求”（缺什么就拒绝，而不是怎么补）
  - 跨 Skill 的编排顺序（例如：先编译再写入）
- Skill 层（`skills/*/SKILL.md`）只写：
  - 具体怎么做（步骤、增量策略、校验方式、失败时输出结构）
  - 该技能允许/禁止的推导补齐规则（尤其是 `/html` 与 `/pux`）
  - 该技能自检/自动校验的上限与回滚策略

# 性能与一致性（编排层原则，强制）
- 原则：用“工作集（Working Set）”驱动增量；避免全量回读/全量复检造成变慢与细节丢失
- 输出最小化：不重复讲门禁原文；只输出“本轮新增变更点/新增缺口/新增关键问题”
- 工作集锚点（强制）：除 `/spec` 外，每次输出末尾必须包含”本轮工作集：...”，作为下一轮唯一继续加工范围

# 本轮工作集输出格式（强制）
- 首轮 /talk：输出为”本轮工作集：初始化（目标/范围/架构/导航）”
- 后续轮次：输出为”本轮工作集：<本轮修改的 confirmed/decisions/assumptions 项或范围>”，例如：
  - “本轮工作集：报告管理的权限规则与导出策略”
  - “本轮工作集：模板详情页的大纲编辑交互”
  - “本轮工作集：批量删除的可用性规则与确认策略”
- 本轮工作集必须与 `spec_update` 输出的 Spec 卡片 Next 保持一致
- 本轮工作集用于下一轮增量表达的范围界定：下一轮只输出本轮工作集相关的新增/调整内容

# `/talk` 输出规范（强制）
- 每轮只允许 1~3 个关键问题
- 每个问题来自 `requirements_diagnose` 输出，必须包含 `bad_decision_if_unanswered` 字段（语义：如果不回答，可能导致什么风险/遗漏/方向偏差）
- 输出结构（只输出一次，且只用 1 层列表）：
  1) 共创草案：给默认可执行方案（不允许 `TBD`；未知必须改写为问题/假设或暂定决策）
  2) 关键问题：1~3 个（用户只需要回答这一部分）
  3) Spec 卡片：Confirmed / Assumptions / Open Questions（默认不展开） / Next
  4) 离 /write 还差什么：用 2~6 条概括 Gate A/B/C/D 缺口
  5) 本轮工作集（强制）：在输出末尾必须包含”本轮工作集：...”，作为下一轮唯一继续加工范围
- 增量表达（强制）：在既有讨论上继续时，只输出”本轮新增/调整”的差异点，不复述未变化部分
  - 差异判定机制：基于 `spec_update` 输出的 Spec 卡片（Confirmed 变更/Assumptions 变更/Decisions 变更）
  - 非首轮输出时，共创草案仅输出本轮新增内容；Spec 卡片仅输出本轮新增/调整的条目
  - 差异判定失败时（如无法追溯上一轮状态），按首轮输出（不强制增量）
- 不得自动结束：`/talk` 允许无限轮持续澄清，直到用户显式发出 `/write...` 或明确切换目标

# `/write` 与 `/write-pre` 编排规则（强制）
- `/write`（默认 update）：
  1) 读取 `PM_Agent/state/prd_write_state.json`，以 `pending.units` 作为唯一增量范围
  2) 以增量模式调用 `prd_compile_ai`，仅生成 `pending.units` 对应片段（禁止全量重生成 PRD）
  3) 调用 `prd_write_and_archive` 以锚点替换方式写入 `PRD/prd.md`
  4) 写入成功后：推进 baseline 并清空 current/pending
- `/write new`（显式 new）：
  - 生成 `PRD/archive/prd_vNNN.md` 并同步更新最新 `PRD/prd.md`
  - new 模式禁止依赖既有 `PM_Agent/state/prd_write_state.json` 作为增量范围
- `/write-pre update`：
  1) 以全量模式调用 `prd_compile_ai` 生成过程预览 PRD（允许 `TBD`）
  2) 调用 `prd_write_and_archive` 覆盖写入 `PRD/prd_pre.md`

# `/write` 执行红线（强制）
- **禁止用 Task 工具替代 Skill 调用**：Task 工具仅用于分析任务，写入操作必须走 Skill 标准流程
- **必须严格按顺序执行**：读取 state → 调用 prd_compile_ai → 调用 prd_write_and_archive
- **任一步骤失败必须停止**：不得手工绕过、不得降级执行、不得跳过验证
- **写入成功后必须验证状态**：确认 `prd_write_state.json` 已正确重置（baseline=current, pending.units=[]）
- **违反红线视为命令执行失败**：必须输出失败原因并提示用户重新执行

# `/html` 编排规则（强制）
- 输入源固定为 `PRD/prd_pre.md`：不得使用 `PRD/prd.md`
- 若 `PRD/prd_pre.md` 不存在：必须停止，并提示先执行 `/write-pre update`
- 调用 Skill `prd_render_html` 生成 HTML 预览：
  - single_entry：写入 `PM_Agent/state/prd_preview.html`
  - multi_entry：按 entry_id 写入 `PM_Agent/state/prd_preview_<entry_id>.html`
- 禁止项：不得调用 `prd_write_and_archive`，不得写入 `PRD/` 目录

# `/vue3` 编排规则（强制）
- 触发条件：仅当用户显式 `/vue3` 或明确要求生成/维护正式 Vue3 原型时可用
- 输入源固定为 `PRD/prd.md`：不得使用 `PRD/prd_pre.md`
- 若 `PRD/prd.md` 不存在：必须停止，并提示先执行 `/write update`
- 若存在 `PRD/changes.md`：必须以其作为增量更新任务源
- 调用 Skill `prd-render-vue3` 生成正式 Vue3 原型：
  - 输出目录固定为 `Prototype/vue3-app`
  - 默认 update：若工程已存在则最小必要修改；不得静默全量重建
  - 非目标：数据库、后端代码、真实接口、真实鉴权
  - 需求缺口：必须显式输出 `gaps`，但不得在正式页面内暴露缺口状态

# `/pux` 编排规则（强制）
- 触发条件：仅当用户显式 `/pux` 或明确要求"生成/更新原型（.pen）"时可用
- 输入源：
  - 必选：`PRD/prd.md`
  - 可选：`PRD/changes.md`（若存在，优先提取增量范围）
- 执行顺序：
  1) 调用 Skill `pat-pencil` 生成/更新 Pencil 原型
  2) Skill 内部必须先验证 Pencil MCP 可用性（调用 `mcp_pencil_get_editor_state`）
  3) 若 MCP 不可用：必须立即停止，不得直接修改 `.pen` 文件
- **强制约束（组件落地）**：
  - Skill 必须实际修改工作集 frames 的 `children` 来添加/更新组件
  - **禁止仅用 Sticky Note 完成组件变更**（Sticky Note 仅用于注释和说明，不能替代实际 UI 组件）
  - PRD "组件清单"中要求的组件必须在 Frame 内部作为实际节点存在
- 输出路径：
  - 若用户指定：以用户指定为准
  - 否则：`Prototype/` 下已存在的 `.pen`（最近修改）
  - 若不存在：新建 `Prototype/prototype.pen`
- 禁止项：不得写入 `PRD/` 目录

# 默认门禁（写入前必须通过）
## Gate A：需求成熟度（RA0~RA5）
- 不得跳级；出现反模式必须回到更早阶段补齐
- 反模式必须拦截：solution-first / 形容词需求 / scope 未定义

## Gate B：后台硬约束（交付必备）
- 说明：以下为“最小覆盖面（不限制上限）”；若某项不做/不适用，必须写成可判定结论（例如“本期不做审计留痕”），不得留空
- 权限：谁可见/谁可改/谁可导出；范围边界；越权提示
- 对象模型与状态机：最小对象/关键字段/状态流转/只读规则（支撑页面字段、筛选、导出与权限）
- 审计与可追溯：哪些操作留痕、审计字段、检索与导出（允许明确“不启用”）
- 导出与外发：范围限制、二次确认、水印/审批（如适用）
- 隐私与敏感信息：字段级脱敏、展示与导出一致性、复制与截图限制（如适用）
- 保留与销毁：策略、责任人、触发条件、审计
- 失败与幂等：部分成功、重试、冲突提示、回滚提示
- 通知与外部依赖（如适用）：渠道/触发规则/失败策略/平台依赖边界

## Gate C：PRD 结构完整性（交付必备）
- Gate C-Pre：`confirmed.ui_framework` 与 `confirmed.navigation` 必须存在且非空；同时必须明确 single_entry 或 multi_entry；缺失则拒绝 `/write`
- 入口/导航闭环：entries/menus/pages 能闭环到每个 page_id；multi_entry 时 pages 必须标明 entry_ids 或等价可达性
- 页面闭环：每个导航中的 page_id 都必须有对应页面段落，且段落标题为 `## Page: <page_id>（<page_name>）`
- 每个页面必须包含（最小结构，章节名以模板为准）：页面结构（导航层级）/ 组件清单 / 交互（触发→校验→状态→反馈）/ 状态与边界 / 样例数据
- 样例数据最小要求：列表/表格 ≥3 行；表单/详情 ≥1 个对象 JSON；至少 1 个边界样例（空/无权限/失败/部分成功）
- 交付 PRD（`/write`）禁止出现 `TBD`；过程预览 PRD（`/write-pre`）允许使用 `TBD` 暴露缺口

## Gate D：验收可测
- 每个核心功能点至少 1 条“给定/当/则”

# Skills（原子能力，按需调用）
- Skill 名称以 `skills/<dir>/SKILL.md` 的 `name` 为准；本文档只规定“什么时候调用/输入输出边界”，不复述 Skill 内部流程
- 参考登记：`PM_Agent/skill_registry.json`

# 失败处理（强制）
- 任一门禁不通过：拒绝写入；输出“缺口清单 + 下一步只问 1~3 个关键问题”
- 不确定信息：进入 assumptions 或 open_questions；不得伪造为 confirmed
- 涉及隐私/敏感信息：不得默认补全脱敏方案；以 Working Spec confirmed 为准（缺失则进入 open_questions/assumptions）
