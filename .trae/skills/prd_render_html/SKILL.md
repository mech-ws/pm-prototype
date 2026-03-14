---
name: "prd_render_html"
description: "将 PRD Markdown 作为业务需求输入，生成可直接打开的 HTML 原型（HTML/CSS/JS，无外部依赖；single_entry=单文件，multi_entry=多文件）。仅在用户显式 /html 时使用。"
---

# prd_render_html

## 触发条件（强制）
- 仅当用户显式发出 `/html` 时可用
- 用于“原型”，不得写入 `PRD/` 目录
- 当用户输入为某个 `PRD/*.md` 文件路径时，必须在同级目录查找 `changes.md`：存在则读取并作为 `changes_markdown` 输入；不存在则按无变更记录处理
- PRD 输入源强制为 `PRD/prd_pre.md`：不得使用 `PRD/prd.md` 作为输入

## 输入
- prd_markdown：PRD 的 Markdown 内容
- changes_markdown（可选）：同级 `changes.md` 的内容（若存在则必须读取并提供）
- existing_html（可选）：`PM_Agent/state/prd_preview.html` 的现存内容（单入口/单文件时使用）
- existing_html_map（可选）：多入口时的现存原型内容映射（key=entry_id，value=HTML 字符串；若存在且允许增量更新则必须读取并提供）

## 非目标（强制）
- 不输出“PRD 内容阅读预览”（不得把 Markdown 直接渲染成文档页面）；PRD 仅作为原型实现需求来源
- 不实现后端/真实接口；使用前端内存或 LocalStorage 模拟数据与状态
- 不接受 `working_spec.json` 作为输入源；必须输入“已经成文的 PRD Markdown（且必须来自 prd_pre）”。若当前不存在过程预览 PRD（例如 `PRD/prd_pre.md` 不存在）或用户仅提供 JSON/Spec，终止任务，并提示先执行 `/write-pre update` 生成过程预览 PRD
- 若用户提供或要求使用 `PRD/prd.md`：必须终止任务，并提示改用 `PRD/prd_pre.md`（通过 `/write-pre update` 生成）
- 不引入任何外部依赖（禁止 CDN、远程字体/图标、远程脚本）
- 不允许“推导补齐/合理猜测/自由发挥”：不得新增 PRD 未明确要求的页面、字段、规则、流程、状态与权限；遇到缺口必须显式输出缺口清单（见“缺口输出”）
- 不允许“完全重做”掩盖 PRD 缺口：当 `changes_markdown` 存在时，必须优先执行增量更新策略（见“增量更新（强制）”），并把无法增量处理/PRD 缺口列入 `gaps`

## 输出
- html：可直接保存为 `.html` 的完整内容（单入口/单文件时输出；包含 `<html>`/`<head>`/`<body>`，内联 CSS）
- written_file：原型文件路径（单入口/单文件时固定：`PM_Agent/state/prd_preview.html`）
- html_files：多入口时的原型文件数组（每个 entry_id 1 个 HTML）
  - entry_id：入口 ID
  - entry_name：入口名称
  - html：该入口对应的完整 HTML（单文件）
  - written_file：写入路径（建议：`PM_Agent/state/prd_preview_<entry_id>.html`）
- gaps：缺口清单（若 PRD 信息不完整/不一致/不可实现，则必须输出；格式见“缺口输出”）

## 原型生成规则（强制）
- 输出必须是“单文件 HTML”，不依赖外部资源（CSS/JS 全内联）
- 必须实现 SPA：左侧导航 + 右侧内容区；前端路由（hash 或 history 均可）可在 file:// 下工作
- 必须体现 PRD 中的导航与页面清单（仅覆盖 PRD 明确给出的页面；不得新增“推导页面/推导功能”来补齐）
- 必须先解析 PRD 的入口策略(entrypoint_strategy)与入口清单(entries)：
  - single_entry：允许在同一 HTML 内提供“角色切换”，用于模拟不同角色登录后的可见性/权限差异
  - multi_entry：禁止在同一 HTML 内提供“跨入口的角色切换/入口切换”；必须按 entry_id 拆分输出多个 HTML 文件（每个入口 1 个文件）
- 在任一入口 HTML 内：若该入口 `visible_to_roles` > 1，允许提供“入口内角色切换”，并按页面 `visible_to_roles` 控制可见性；若该入口只有 1 个角色，则不得提供角色切换 UI
- 严格实现范围（强制）：
  - 只实现 PRD 明确写出的页面/字段/规则/流程/状态/权限/校验；不得“补齐推导”
  - 为保证原型可运行而必须做的最小实现（例如：本地路由/本地存储结构/点击绑定）允许存在，但不得引入任何业务规则与默认值
  - 若 PRD 未给出某对象/页面的字段与校验：不得自行编造字段/规则；必须以“空态 + 缺口提示”呈现，并输出 `gaps`
  - 若 PRD 未给出样例数据：不得自造假数据填充 UI；使用空态，并输出 `gaps`（severity 至少为 major）
  - 若 PRD 仅给出规则但缺少可落地的交互步骤：不得补写流程；用禁用态承载，并输出 `gaps`
- 文案与提示（强制）：
  - 产品 UI 文案必须来自 PRD（按钮名/字段名/提示语）；缺失则显示“未定义”，并在同屏给出原因提示（不得隐藏在注释或日志里）
  - 原型中禁止出现“演示/示例/调试信息”等解释性标注；缺口提示除外（缺口提示必须是面向产品/需求的说明，而非实现细节）

## 增量更新（强制）
当 `changes_markdown` 存在时，必须按以下优先级工作，避免完全重做导致丢失上下文与遗漏修复：
- 优先读取并基于 `existing_html` 修改：尽量保持既有路由、组件与样式不变，仅做与变更记录相关的最小必要改动
- 变更记录驱动：以 `PRD/changes.md` 的“变更条目”作为增量任务列表，逐条落实到原型中（页面入口/交互/权限/状态机/校验/文案）
- 只在以下任一情况允许重做（且必须在 `gaps` 里说明原因与影响）：
  - `changes_markdown` 明确标记为 new 模式基线重置（例如条目 mode=new 且说明“需重新开发原型”）
  - `existing_html` 不存在或已损坏到无法修复（必须先尝试修复，失败才允许重做）
  - PRD 结构发生根本性变化导致增量不可行（必须列出不可行点）

## 缺口输出（强制）
当 PRD 出现任一情况时，必须输出 `gaps`，并在原型对应页面/入口处用“禁用态 + 原因提示”或“缺口页”显式呈现（不得用实现细节掩盖缺口）：
- 页面/导航缺失：PRD 未给出完整页面清单，但描述了需要入口的功能模块
- 页面规范缺失：页面被列出但缺少核心字段/校验/交互/权限/状态机描述，导致无法实现
- 流程不可跑通：主流程/关键路径缺少前置条件、状态迁移规则或跨页跳转规则
- 权限/角色不清：页面或操作未定义可见范围或授权条件
- 自相矛盾：同一字段/状态/规则在 PRD 不同章节出现冲突

`gaps` 必须使用以下结构（按严重度从高到低排序）：
- id：GAP-001（递增）
- severity：blocker | major | minor
- location：PRD 章节/页面/流程定位（可用标题或小节号）
- missing：缺失的信息点（用一句话描述缺什么）
- impact：对原型/开发/验收的影响（用一句话描述）
- talk_prompt：建议用 `/talk` 追问的关键问题（一句话可直接发给模型）

## 写入规则（强制）
- single_entry：必须将最终 HTML 写入 `PM_Agent/state/prd_preview.html`
- multi_entry：必须将每个入口的 HTML 分别写入 `PM_Agent/state/prd_preview_<entry_id>.html`（entry_id 来自 PRD；不得自造）
- 写入失败时：只输出 html/html_files，不得写入任何其它路径作为“替代”

## 自动预览校验（强制）
写入完成后，必须自动使用 Chrome DevTools MCP 打开并检查页面；发现错误必须自动修正并重新校验（最多 3 轮）。

### 1) 打开预览页
- 使用本机文件 URL 打开（不得硬编码绝对路径）：
  - single_entry：相对路径 `PM_Agent/state/prd_preview.html`
  - multi_entry：逐个打开 `PM_Agent/state/prd_preview_<entry_id>.html`
  - 解析规则：以当前工作区根目录为基准，将相对路径解析为绝对路径后再转换为本机 file URL（Windows 路径分隔符需规范化为 `/`）

### 2) 检查项（必须全部通过）
- 控制台无错误：读取 Console messages，若存在 error 级别消息则视为失败
- 原型可用：
  - 导航菜单存在，点击可切换页面，刷新后路由可恢复
  - 角色切换策略符合入口策略：
    - single_entry：角色切换生效，低权限角色不可见高权限页面/操作
    - multi_entry：不得出现跨入口角色切换；仅在入口内多角色场景提供切换
  - 关键流程可跑通：PRD 中定义的全部主流程/关键路径/验收标准逐条可跑通（从入口到结束态），并且每一步的权限、校验、状态变化与页面跳转均与 PRD 一致

### 3) 自动修正策略（出现任一失败时必须执行）
- 若路由不可用：改为 hash 路由，确保以本机文件方式打开时可刷新直达
- 若角色控制失效：统一在路由与按钮权限上同时校验
- 若关键流程断裂：仅允许补齐“PRD 已明确要求但在实现中遗漏”的页面/入口/状态机；若 PRD 本身信息不足导致无法实现或流程不可闭环，必须以 `gaps` 输出并在原型中显式呈现缺口
- 修正后必须覆盖写回 `PM_Agent/state/prd_preview.html`，并重复执行“打开预览页 + 检查项”

## 质量门禁（自检）
- [ ] HTML 可独立打开（含完整 html/head/body）
- [ ] 不依赖外部资源（无外链 CSS/JS）
- [ ] 导航、路由、角色切换可用
- [ ] 页面组件布局和尺寸舒适、无重叠遮挡
- [ ] PRD 明确要求的功能与规则已在原型中可操作呈现（缺口已用 gaps + 禁用态/空态显式暴露）
- [ ] PRD 明确给出的关键流程可跑通（逐条一致；若 PRD 信息不足则以 gaps 暴露）
