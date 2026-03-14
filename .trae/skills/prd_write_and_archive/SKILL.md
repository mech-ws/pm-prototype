---
name: "prd_write_and_archive"
description: "按 /write [new] 规则写入 PRD/ 并生成 vNNN 归档。用于用户显式 /write，且需在门禁不通过时拒绝写入。"
---

# prd_write_and_archive

## 触发条件（强制）
- 仅允许由上层编排器在“写入/归档阶段”显式调用；不得由用户输入直接触发
- 调用前置：必须已获得 `prd_markdown`（由 `prd_compile_ai` 生成）；禁止并行或倒序
- 默认讨论（/talk）与快照（/spec）不得写入 `PRD/`
- `/write` 只负责写入 PRD，不得触发任何原型绘制（例如 pat-pencil）
- `/write-pre` 只负责写入过程预览 PRD（`PRD/prd_pre.md`），不得触发任何原型绘制
- 禁止提供回滚命令；若写入失败，必须输出失败原因与修复指引，不得自动重试或回滚

## 输入
- target：final|pre
- allow_tbd：true/false
- new_archive：true/false（仅 target=final 时允许为 true；target=pre 时必须为 false）
- prd_markdown：用于写入的 PRD Markdown 内容（必填，且不得为空）

### 缺失输入处理（强制）
- `prd_markdown` 缺失或为空：拒绝执行，输出"缺失必填输入：prd_markdown"与修复指引
- `target` 缺失：拒绝执行，输出"缺失必填输入：target（必须为 final 或 pre）"

## 输出
- 成功时：输出已写入文件的相对路径列表（`PRD/prd.md` [、`PRD/archive/prd_vNNN.md`]）
- 失败时：输出失败类型（门禁失败/输入缺失/写入错误）、具体原因、修复指引与下一步所需输入

## 变更记录（强制）
### 文件约定
- 变更记录文件路径：`PRD/changes.md`

### 设计目标（用于 /pux 增量更新）
- `changes.md` 必须包含足够元信息，使 /pux 无需读取完整 PRD 即可定位变更范围
- `changes.md` 必须实现变更条目生命周期管理（待应用 → 已应用归档），避免历史条目干扰后续 /pux

## 写入状态文件（强制）
### 文件约定
- 状态文件：`PM_Agent/state/prd_write_state.json`
- 用途：
  - 在 `/talk` 多轮过程中持续跟踪 Working Spec 的 unit 变化，为 `/write` 生成“可用于增量原型更新”的 changes 变更条目提供确定性输入
  - 该文件由 `spec_update` 在每轮 `/talk` 成功写入 Working Spec 后维护；本技能只在 `/write` 成功后执行“重置”（把 baseline 推进到本次写入）
  - 本文中的“清空 state”语义固定为：保留并更新 baseline；清空 current；清空 pending（units=[]）

### unit 划分规则（unit_def_version=1）
- 全局 unit（global:*）：对 `PM_Agent/state/working_spec.json` 中 `meta` 与 `confirmed` 的关键一级块分别计算指纹
  - global:meta
  - global:goals / global:success_metrics / global:scope_in / global:scope_out
  - global:architecture / global:roles_permissions / global:ui_framework / global:navigation
  - global:objects / global:flows
  - global:audit_requirements / global:privacy_safety / global:retention_disposal / global:failure_idempotency
- 页面 unit（page:<page_id>）：对 `confirmed.pages[]` 中每个 `page_id` 的整页对象计算指纹
- 规范化（必须）：计算指纹前，必须对 JSON 做规范化（字段顺序稳定、列表排序稳定、去除无意义格式差异），避免“顺序变化导致误报”

### 状态字段（schema_version=1）
- baseline：上一次“基线”指纹（通常对应上一次成功 `/write` 后的重置点）
  - set_at: YYYY-MM-DD HH:mm:ss
  - working_spec_last_updated: 来自 `meta.last_updated`
  - spec_hash / unit_hashes
- current：最新一次 `/talk` 成功写入 Working Spec 后计算出的指纹
  - computed_at: YYYY-MM-DD HH:mm:ss
  - working_spec_last_updated: 来自 `meta.last_updated`
  - spec_hash / unit_hashes
- pending：由 baseline 与 current 计算得到的差异（added/modified/removed）

### update 模式（/write，new_archive=false）
- 仅当门禁检查通过、准备写入 `PRD/prd.md` 时，才允许处理变更记录文件
- 必须以 `PM_Agent/state/prd_write_state.json` 为输入，仅处理 `pending.units` 指示的增量范围：
  - 禁止全量重写 PRD：不得要求“重新生成整个 PRD Markdown 再 diff”
  - 只允许对 `pending.units` 涉及的 unit 段落做替换式写入（Route A：单文件 PRD + 稳定锚点替换）
- 在写入 `PRD/prd.md` 前，必须检查 `PRD/changes.md` 是否存在：
  - 不存在：必须先创建，并用模板文件 `.trae/skills/prd_write_and_archive/references/changes_md_template.md` 覆盖写入
  - 存在：保留原内容
- 在成功写入 `PRD/prd.md` 后，必须在 `PRD/changes.md` 追加 1 条变更记录：
  - 必须以 `PM_Agent/state/prd_write_state.json` 的 `pending.units` 作为变更输入，按 unit 逐条列出 changes 的 details（页面/全局块）
  - 若 pending.units 为空：允许记录为“无业务变更（仅格式/措辞调整）”
  - 不得编造 PRD 未说明的业务变更；若 state 不存在或内容不可用，必须记录为 `TBD` 并给出 1~3 个关键追问（用于后续 /talk）
- 在成功写入 `PRD/prd.md` 后，必须“重置” `PM_Agent/state/prd_write_state.json`：
  - baseline = current（baseline.set_at = 写入时间）
  - current 清空（computed_at/spec_hash/unit_hashes 置空）
  - pending.units = []（并同步更新 pending.updated_at）

### new 模式（/write new，new_archive=true）
- 仅当门禁检查通过、准备归档并写入 `PRD/prd.md` 时，才允许处理变更记录文件
- 禁止读取或依赖 `PM_Agent/state/prd_write_state.json` 的既有内容（无论其是否存在）
- 在归档 `PRD/prd.md` 前，必须检查 `PRD/changes.md` 是否存在：
  - 存在：必须一并归档为 `PRD/archive/changes_vNNN.md`（与 `prd_vNNN.md` 的 NNN 一致）
  - 不存在：无需创建归档文件
- 在完成归档并写入最新 `PRD/prd.md` 后，必须重置 `PRD/changes.md`：
  - 用模板文件 `.trae/skills/prd_write_and_archive/references/changes_md_template.md` 覆盖写入（新基线）
  - 必须在 `changes.md` 追加 1 条变更记录，记录类型为"基线重置"，并包含字段：`reset_reason="new 模式"`，`implication="HTML 原型需重新开发，不得受旧变更记录影响"`
- 在完成归档并写入最新 `PRD/prd.md` 后，必须“重置” `PM_Agent/state/prd_write_state.json`：
  - baseline 写入“本次成功写入时刻”的指纹（不得读取旧 state；如 state 不存在则必须创建）
  - current 清空（computed_at/spec_hash/unit_hashes 置空）
  - pending.units = []（并同步更新 pending.updated_at）

### 变更记录模板（强制）
当需要新建或重置 `PRD/changes.md` 时，必须使用以下模板文件覆盖写入：
- 模板文件：`.trae/skills/prd_write_and_archive/references/changes_md_template.md`
- 禁止修改模板文件结构；必须包含且仅包含三个章节（按顺序）：`## 元信息`、`## 变更条目（待应用）`、`## 已应用归档`

### 写入要求（强制）
- `/write`（默认 update）追加条目时必须补齐：`occurred_at`、`pux_scope`、`targets`、`pux_delta`
- `occurred_at` 必须精确到秒；禁止仅写日期或仅写到分钟
- 禁止在 `pux_delta.pen_file` 中写死具体 .pen 文件名；固定为 `Prototype/<auto>` + `pen_selection_policy`

## 写入与归档规则（强制）
### 1) 先门禁后写入
- Gate C 未通过：禁止写 `prd.md`
- Gate D 未通过：禁止写 `prd.md`
- target=final 且 allow_tbd=false 时：PRD 出现任意 `TBD` 禁止写入（必须输出定位：行号+原文片段；并提示回到 /talk 补齐缺口或在 Working Spec 中做“暂定/不做/不适用”决策）
- 任一门禁失败：拒绝写入并给出缺口与下一步 1~3 个关键问题
- 门禁检查必须包含“标题编号一致性”校验：`## 6. 页面详细规范（Gate C）` 下的页面段落内，禁止出现以 `#### 4.` 开头的跨章节小节标题（例如 `#### 4.1 页面结构...`）

### 2) 最新文件路径（永远存在）
- `PRD/prd.md`
- `PRD/prd_pre.md`（target=pre）

### 3) 归档版本号（仅当 new_archive=true）
- 归档目录：`PRD/archive/`
- 文件名：`prd_vNNN.md`
- 版本号算法：
  1) 列出 `PRD/archive/` 下匹配 `*_v###.md` 的文件
  2) 取最大 NNN，若无则从 001 开始
  3) 新版本号 = max + 1
  4) 严禁覆盖已有归档文件

### 4) 同步策略
- 生成归档版本后，必须同步更新最新文件（内容一致）
  - 若存在 `PRD/changes.md`：在 new 模式下按"new 模式"章节要求归档与重置；在 update 模式下仅追加记录不得覆盖

## 边界与失败处理（强制）
- 任一门禁失败：不得写入任何 PRD 文件；输出缺口清单与下一步 1~3 个关键问题
- prd_markdown 缺失或为空：不得写入任何 PRD 文件；输出“缺口清单 + 下一步 1~3 个关键问题”
- 归档目录不存在：必须先创建目录再写入（不得因为目录缺失而跳过归档）
- 归档文件名冲突：必须拒绝写入并提示人工处理（不得覆盖）
- new_archive=false：只更新 `PRD/prd.md`，不得写入 `PRD/archive/`

## 质量门禁（自检）
### 执行要求
- 每次修改本 SKILL 后，必须执行以下自检清单
- 任一检查项未通过：禁止提交修改，必须修复后再执行

### 自检清单
- [ ] 未显式 /write 不写入 PRD
- [ ] new_archive=true 时归档版本号递增且不覆盖
- [ ] 写入前门禁检查已执行，失败时未写入任何 PRD 文件
- [ ] `## 6. 页面详细规范（Gate C）` 中不存在 `#### 4.` 这类跨章节编号小节
- [ ] target=final 且 allow_tbd=false 时：写入产物中不存在 `TBD`

## 写入前自检（强制）
在执行写入操作前，必须验证以下条件：
- [ ] `prd_markdown` 包含所有 `pending.units` 指定的 unit 片段（增量模式）
- [ ] `prd_markdown` 非空且为有效 Markdown 格式
- [ ] `PRD/changes.md` 结构正确：只有一个"## 变更条目（待应用）"章节
- [ ] `PRD/changes.md` 的 `consume_policy` 值为 `auto` 或 `manual`（若文件存在）
- [ ] `pux_delta` JSON 可解析且包含所有待变更 units（若需要追加变更记录）
- [ ] 门禁检查已通过（Gate C/D）

### 自检失败处理（强制）
- 任一自检项失败：立即停止写入操作
- 输出失败项编号、预期值与实际值
- 给出修复指引与下一步所需输入

## 写入后验证（强制）
在写入操作完成后，必须执行以下验证：
1. **PRD 文件验证**：
   - 读取 `PRD/prd.md`，验证所有 `pending.units` 对应的章节已被更新
   - 验证文件中不存在 `TBD`（当 target=final 且 allow_tbd=false）
2. **changes.md 验证**：
   - 验证只有一个"## 变更条目（待应用）"章节
   - 验证新追加的变更条目包含完整的 `pux_delta` JSON
   - 验证 `pux_delta.units` 与 `pending.units` 一致
3. **状态文件验证**：
   - 读取 `PM_Agent/state/prd_write_state.json`
   - 验证 `pending.units` 为空数组 `[]`
   - 验证 `baseline.set_at` 已更新到写入时间
   - 验证 `baseline.unit_hashes` 与写入前的 `current.unit_hashes` 一致
4. **验证失败处理**：
   - 任一验证失败：输出具体失败项与预期值
   - 不得假设验证通过；必须显式检查
