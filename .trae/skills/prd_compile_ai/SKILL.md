---
name: "prd_compile_ai"
description: "从 Working Spec 编译生成 PRD Markdown（单文件 PRD，作为唯一 PRD 产物，可用于原型输入）。用于 /write（交付），强制门禁并要求全中文输出。"
---

# prd_compile_ai

## 原型渲染契约（强制）
- 编译页面时必须同时产出三层信息：`页面元数据（非渲染）`、`原型可见内容` 与 `实现与约束`
- `页面元数据（非渲染）` 只允许包含页面摘要、生成备注、路由备注、来源说明等生成器上下文
- `原型可见内容` 只允许包含页面标题、字段标签、按钮文案、筛选项、默认值、状态标签、空态/错态文案、显式业务提示、示例数据
- `实现与约束` 只允许包含权限、状态机、只读条件、列表排序、返回策略、批量规则、审计、并发与异常处理
- 禁止把 `状态与边界`、`交互规则`、`列表规则`、`仅管理员可见`、`支持筛选/搜索/多选` 直接编译成页面文案
- 下拉、单选、多选、状态标签必须输出结构化数组，不得写成 `"全部/待发布/已发布/已归档"` 这类拼接文本
- 当 `multi_entry` 存在时，必须明确为“同工程分路由，入口地址固定，不生成界面切换控件”
- 编译结果必须在内部满足一份“可渲染字段集”：仅包含标题、导航项、字段标签、按钮、选项、状态标签、空态/错态文案、显式业务提示、样例数据
- `页面摘要`、`权限摘要`、`实现规则`、`默认排序`、`抽屉行为`、`MVP 备注` 统一归入不可渲染元数据
- 提示必须输出结构化属性：`display = inline | info_icon | banner | empty_state`；未指定 `display` 的提示默认不渲染
- 品牌必须输出结构化属性：`brand.name`、`brand.short_name`、`brand.logo`；缺失时显式输出 `brand = null`
- `brand = null` 只表示“无品牌内容”，不表示移除页面壳中的 Logo 槽位

## 泄漏检测（强制失败）
- 若页面可见内容中出现 `仅管理员可见`、`支持筛选`、`默认按创建时间倒序`、`交互约束`、`列表规则`、`验收说明` 等需求性句式，视为编译失败
- 若 `multi_entry` 原型要求在界面上展示管理员/填报者入口切换器，视为编译失败
- 若编译结果中出现 `Prototype`、`原型身份说明`、`Demo`、默认品牌占位、`页面摘要` 直出、`gaps` 页面卡片，视为编译失败

## 触发条件（强制）
- 仅在用户显式 `/write`、`/write new` 或 `/write-pre`（含 update）时可用
- 在 `/talk` 与 `/spec` 语境下不得触发
- 本 Skill 只负责“编译输出 PRD Markdown 内容”，不负责落盘与归档
- 上层编排需在本 Skill 成功后，再调用 `prd_write_and_archive` 完成写入/归档（顺序不可颠倒）

## 适用与不适用
### 适用
- Working Spec 已形成稳定的 confirmed（尤其是 UI 框架与导航），准备进入 PRD 交付
- 需要把讨论产物压缩成“可用于原型输入”的、结构化单文件 PRD

### 不适用
- 用户还在探索/发散讨论阶段（应使用 /talk + requirements_diagnose + spec_update）
- confirmed.navigation 或 confirmed.ui_framework 仍为空且用户未授权做暂定决策

## 输入
- Working Spec（JSON）

## 输出
- full_compile：用于写入 `PRD/prd.md`（交付）或 `PRD/prd_pre.md`（过程预览）的完整 Markdown 内容（严格结构化、最小必要）
- unit_compile（用于 `/write`，强制增量）：仅输出需要替换的 unit 片段（见下文“增量编译模式”）
- 变更记录建议（可选）：当触发为 `/write` 或 `/write new` 时，额外输出“建议写入 changes.md 的变更条目草稿”（不得编造，缺失用 `TBD`）

## 前置门禁（必须先检查）
- Gate C-Pre：`confirmed.ui_framework` 与 `confirmed.navigation` 必须具备
- Gate C-Pre：必须明确“用户类型与入口策略”（single_entry 或 multi_entry），并能在 PRD 中结构化表达；不得用 `TBD` 糊弄（否则原型输出策略无法确定）
- 若 Gate C-Pre 不满足：必须输出“写入拒绝”段落，列出缺口清单与下一步 1~3 个关键问题（仍以 Markdown 返回）

## 性能与增量策略（强制）
- 目标：避免“全量重编译 + 大段重复文本”导致的执行变慢与细节漂移
- `/write`：必须只输出 `unit_markdowns`（增量片段），禁止输出完整 PRD
- `/write-pre update`：允许全量输出，但必须优先复用模板结构，禁止为了“文风一致”重写未变化的章节
- 输出最小化（强制）：
  - 禁止在成功编译时重复讲解 Gate 规则/门禁原文
  - 禁止在不相关章节加入“顺带补齐/顺带优化”的改写

## 编译约束（强制）
- 全中文输出：除组件英文括号部分外，禁止输出英文段落/标题
- 组件/控件命名必须使用“中文(英文)”格式，例如：表格(Table)、表单(Form)、抽屉(Drawer)、弹窗(Modal)
- `/write-pre`：允许出现 `TBD`（仅用于过程预览与暴露缺口，不用于交付 AI 开发）
- 交付级 PRD（用于 AI 开发，仅 `/write`）禁止出现 `TBD`：
  - 任何字段/段落一旦缺失且无法从 Working Spec 的 confirmed/decisions 推导：必须视为门禁失败，输出“写入拒绝”
  - 不允许用 `TBD` 充当“占位上下文”（会污染 AI 开发输入并造成歧义）
  - 对于“明确不做/不适用/沿用平台默认”的点：必须写成可判定结论（可标注“暂定”），而不是 `TBD`
- 必须包含“全局 UI 框架(UI Framework)”章节：布局/导航/通用组件/通用状态与交互
- 必须包含“导航与页面清单”章节，并输出可解析的导航 JSON（menus/pages），保证“每个菜单项 → page_id → 对应页面规范”闭环
- “全局 UI 框架”必须明确入口策略与入口清单（entrypoint_strategy + entries），并与导航 JSON 形成闭环（multi_entry 时：menus/pages 必须带 entry_ids，且对每个 entry_id 可闭环出可达页面）
- “全局 UI 框架”与“导航 JSON”必须直接来自 Working Spec 的 confirmed.ui_framework 与 confirmed.navigation，不得临时发明或凭空补全（缺失则 Gate C-Pre 失败）
- Gate B：后台硬约束必须存在；缺失不得用 `TBD` 糊弄，必须触发“写入拒绝”并给出缺口清单
- 每个页面必须包含（Gate C）：
  - 页面结构（导航层级）
  - 组件清单（每个组件写清 pat_component_id、类型、位置、数据源、权限；pat_component_id 必须来自 `.trae/skills/pat-pencil/components.md` 的组件索引）
  - 交互（触发→校验→请求→成功/失败反馈→审计事件）
  - 弹窗与交互状态（强制）：对于涉及"二次确认"的敏感操作（发布/归档/回退/停用/硬删除/审核接受或退回/提交分配等），必须输出结构化弹窗描述，包含 modal_id、场景、触发、标题、内容、按钮、确认后动作、取消后动作
  - 状态与边界（加载/空/无权限/失败/部分成功）
  - 样例数据（表格至少 3 行；表单/详情至少 1 组对象）
- 页面组件清单的数据源（强制）：
  - 优先从 Working Spec 的 `confirmed.pages[].ui_components[]` 逐项输出到 PRD（字段：pat_component_id/type/purpose）
  - 禁止在编译阶段“临时发明组件”或把 `#### 组件清单` 写成非结构化的逗号列表
  - `/write`：若任一 confirmed 页面缺失 `ui_components` 或出现不在 pat-pencil 索引中的 pat_component_id，必须视为门禁失败并输出“写入拒绝”
- 样例数据必须覆盖至少一种边界场景（例如：无权限/空态/失效版本）

## 样例数据提取（强制）
- 样例数据必须从 Working Spec 的 `confirmed.pages[].sample_data` 字段提取
- 提取规则：
  - 表格样例：从 `sample_data` 中的数组字段提取，至少 3 行
  - 表单/详情样例：从 `sample_data` 中的对象字段提取，至少 1 组
- 格式转换：
  - JSON 数组 → Markdown 表格（列名从对象 key 推断）
  - JSON 对象 → Markdown 键值对列表
- 边界场景覆盖：
  - 必须包含至少一种边界场景（空态/无权限/失效版本等）
  - 若 Working Spec 未提供边界场景样例，必须在 Open Questions 中追问
- 禁止编造：
  - 禁止自行编造样例数据
  - 若 Working Spec 缺少样例数据，必须输出缺口并回到 /talk 补齐

- 后台硬约束（Gate B）必须在全局章节出现；不确定必须触发"写入拒绝"（不得输出 `TBD`）
- 验收标准（Gate D）必须存在，使用“给定/当/则”（全中文）

## 增量编译模式（unit_compile，用于 /write，强制）
目的：避免 `/write` 对全量 PRD 做“重生成再 diff”，只编译 `PM_Agent/state/prd_write_state.json` 的 `pending.units` 所涉及的 unit，并由写入技能做锚点替换写入。

### 输入（除 Working Spec 外，增量模式额外需要）
- prd_write_state（JSON）：来自 `PM_Agent/state/prd_write_state.json`
  - 必须包含 baseline 与 current 指纹，且 pending.units 非空或为空（空表示无需业务更新）
- target_units：从 prd_write_state.pending.units 提取的 unit_key 列表（例如：`page:report_detail`、`global:roles_permissions`）
- existing_prd_markdown：当前 `PRD/prd.md` 内容（用于确保输出片段的标题/锚点与现有文件一致；禁止输出整文件）

### 输出（增量模式）
- unit_markdowns：{ "<unit_key>": "<markdown_fragment>" }
  - page unit：必须输出以 `### Page: <page_id>（...）` 开头的完整页面块（直到下一个 `### Page:` 或章节结束）
  - global unit：必须输出对应全局章节的完整块（以 `##` 或 `###` 标题为锚点，直到下一同级标题）

### 禁止项（增量模式）
- 禁止输出完整 PRD
- 禁止对不在 target_units 中的 unit 进行“顺带改写”

## 输出结构建议
优先匹配 `PM_Agent/templates/prd_v001.template.md` 的章节结构（单文件 PRD 模板）。

## 输出格式要点（强制）
- "导航与页面清单"中必须包含可解析的 JSON（不加反引号外的多余文本污染 JSON）
- 每个页面必须有唯一 `page_id`，且能被导航 JSON 引用
- 页面段落最少包含以下小节（小节名可微调但语义必须齐全）：页面结构 / 组件 / 交互 / 弹窗与交互状态 / 状态与边界 / 样例数据
- 弹窗与交互状态章节（强制）：
  - 从交互描述中提取所有涉及"弹窗确认/二次确认"的操作
  - 为每个弹窗场景输出结构化描述（modal_id、场景、触发、标题、内容、按钮、确认后动作、取消后动作）
  - modal_id 命名规范：`modal_<page_id>_<action>`（例如：modal_report_detail_publish）
  - 若页面无二次确认操作，该章节可省略（但需确认无遗漏）
- 标题编号规则：
  - 允许在 L1/L2 章节标题使用顺序编号（例如 `## 6. 页面详细规范（Gate C）`、`### 4.1 角色与权限`）
  - 在“页面详细规范（Gate C）”的每个页面块内，五个固定小节标题不得携带手写编号前缀（禁止 `#### 4.1 ...` 这种跨章节编号）

## 失败输出格式（强制）
当门禁失败时，返回的 Markdown 必须以以下结构开头，便于上层统一处理：
- 标题：`# 写入拒绝`
- 小节：`## 门禁失败原因`（逐条列出 Gate C-Pre/B/C/D 缺口）
- 小节：`## 缺口清单`（用 `TBD` 占位，不得编造）
- 小节：`## 下一步关键问题`（仅 1~3 个，每个含“不回答会导致的错误决策”）

## 与变更记录协作（强制）
- 本 Skill 不落盘 `changes.md`，仅在输出末尾提供“变更条目草稿”，供上层写入/归档 Skill 使用
- 变更条目草稿必须与 `PRD/changes.md` 的模板字段一致（date/mode/scope/summary/details/prd_sections/impact/followups），未知写 `TBD`，不得故事化补全

## 最小示例（片段）
示例仅用于说明结构与格式，不代表真实业务内容（示例中的占位仅限示例，不允许出现在交付 PRD 中）：

````markdown
## 导航与页面清单
```json
{
  "menus": [
    { "menu_id": "m_dashboard", "title": "仪表盘", "pages": ["p_dashboard"] }
  ],
  "pages": [
    { "page_id": "p_dashboard", "title": "仪表盘" }
  ]
}
```

## 页面：仪表盘（p_dashboard）
### 页面结构
- 左侧菜单：仪表盘
- 主区：指标卡片 + 趋势图 + 明细表格

### 组件
- 指标卡片(StatCard)：数据源=后端提供的聚合统计；权限=按角色控制
- 折线图(LineChart)：数据源=后端提供的趋势统计；权限=按角色控制
- 表格(Table)：列=见 PRD 页面字段表；分页=默认；权限=按角色控制

### 交互
- 当用户切换时间范围：触发刷新 → 请求 → 成功更新图表/表格；失败提示并允许重试

### 弹窗与交互状态
- pat_component_id：Modal/Confirm
  - modal_id：modal_dashboard_delete
  - 场景：删除确认
  - 触发：点击"删除"按钮
  - 标题：提示
  - 内容：确认删除该记录？删除后不可恢复。
  - 按钮：取消 / 删除
  - 确认后动作：删除记录，提示成功，刷新列表
  - 取消后动作：关闭弹窗，无副作用

### 状态与边界
- 加载：骨架屏
- 空：提示“暂无数据”+ 建议操作
- 无权限：提示“无访问权限”
- 失败：错误提示 + 重试按钮

### 样例数据
表格(Table)：
| 时间 | 指标A | 指标B |
|---|---:|---:|
| 2026-01-01 | 12 | 3 |
| 2026-01-02 | 0 | 0 |
| 2026-01-03 | 8 | 1 |
````

## 质量门禁（自检）
- [ ] 每个页面都包含结构/组件/交互/弹窗与交互状态/状态/样例数据
- [ ] 涉及二次确认的页面都有结构化弹窗描述（modal_id/场景/触发/标题/内容/按钮/确认后动作/取消后动作）
- [ ] 样例数据从 Working Spec 的 sample_data 字段提取（禁止编造）
- [ ] 表格样例行数 ≥ 3
- [ ] 交付 PRD 中不存在 `TBD`
- [ ] 全中文（仅允许组件英文括号）
- [ ] 组件类型使用"中文(英文)"格式
- [ ] "页面详细规范（Gate C）"内的小节标题不含跨章节编号（例如不得出现 `#### 4.1 ...`）
