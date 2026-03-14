---
name: prd-render-vue3
description: 基于正式 `PRD/prd.md` 及可选 `PRD/changes.md` 生成或增量更新正式 Vue3 前端原型工程（Vite + Vue3 SPA，固定输出到 `Prototype/vue3-app`）。仅在用户显式 `/vue3` 或明确要求生成/维护正式 Vue3 原型时使用；只做前端原型，统一使用模拟数据，禁止数据库、后端代码、真实接口和自由补齐需求。
---

# prd-render-vue3

## 可渲染与不可渲染（强制）
- 可渲染：页面标题、字段标签、按钮文字、状态标签、最终用户提示、空态/错态、帮助文案、示例数据
- 不可渲染：页面摘要、系统代号、需求解释、实现约束、权限摘要、列表规则、验收描述、开发注释、入口说明、角色说明
- 发现 PRD 未做显式分层时，先在输出中补齐 `页面元数据（非渲染）`、`原型可见内容` 与 `实现与约束` 的内部映射，再继续生成页面
- 任何不属于最终用户直接可见的说明，不得出现在页面标题、区块标题、正文提示、卡片说明中
- 仅当 PRD 显式声明“最终用户可见提示”且给出展示方式时，才允许渲染帮助提示或业务提示条
- `gaps` 只允许出现在生成结果摘要、日志、交付说明；不得落进正式页面
- 未提供 `brand.name`、`brand.short_name`、`brand.logo` 时，默认无品牌内容，但仍保留 Logo 区结构槽位

## 入口与交互一致性（强制）
- 正式 Vue 原型保持同工程分路由：管理员使用 `/admin/...`，填报者使用 `/user/...`
- 不在界面上提供“管理员入口/填报者入口”切换按钮、标签页或演示开关
- `select` 组件必须消费结构化 `options`；闭合态只展示当前值，展开后才显示其它选项
- 帮助信息只能使用轻量提示，例如字段旁 info icon 或紧邻字段的短提示；禁止使用“交互约束”“列表规则”这类说明块
- `PageSection.description` 默认不渲染；只有传入显式允许的提示类型时才可展示
- 禁止渲染默认品牌、默认 eyebrow、原型身份标题、Demo 身份文案

## 泄漏检测门禁（强制失败）
- 页面出现 `仅管理员可见`、`支持筛选/搜索/多选`、`默认按创建时间倒序`、`交互约束`、`列表规则`、`演示说明` 等需求性文案时，视为失败
- `multi_entry` 原型出现用户可见的角色切换器或入口切换器时，视为失败
- 页面出现 `Prototype`、`原型`、`Demo`、未授权的 `查看…`、`填写提示`、默认品牌、系统代号、缺口卡片、需求解释卡片时，视为失败

## 触发条件（强制）
- 仅当用户显式输入 `/vue3` 或明确要求“生成/更新正式 Vue3 原型”时可用
- 不得在 `/talk`、`/write`、`/write-pre`、`/html`、`/pux` 语境下自行触发
- 本 Skill 只负责 Vue3 前端原型，不负责数据库、后端代码、真实接口与真实鉴权

## 适用与不适用
### 适用
- 需要把正式 PRD 落地为可持续维护的 Vue3 SPA 原型
- 需要在既有正式前端原型上做增量更新，并保持交互、风格、样式一致
- 需要把 `pat-pencil` 的组件库和视觉规范迁移成 Vue3 原型骨架

### 不适用
- 只需要讨论中预览 HTML 时；此时应使用 `prd_render_html`
- 需要生成 `.pen` 原型时；此时应使用 `pat-pencil`
- 需要后端接口、数据库、鉴权、服务端渲染或正式研发代码时

## 输入（强制）
- `PRD/prd.md`：必读，正式 PRD 输入源
- `PRD/changes.md`：可选；若存在则必须读取，并按增量更新处理
- `Prototype/vue3-app`：可选；若存在则作为默认更新目标

## 输出（强制）
- `Prototype/vue3-app`：唯一正式 Vue3 原型目录
- Vue3 原型工程：Vite + Vue3 SPA，内含统一路由、页面壳、基础组件、样式令牌和模拟数据
- `gaps`：当 PRD 缺失关键实现信息时，必须显式输出缺口清单

## 前置门禁（必须先检查）
- Gate A：确认用户显式触发 `/vue3`；否则拒绝执行
- Gate B：确认 `PRD/prd.md` 存在；否则停止并提示先生成正式 PRD
- Gate C：若存在 `PRD/changes.md`，必须以其作为增量任务源，而不是静默忽略
- Gate D：若 `Prototype/vue3-app` 已存在，默认执行最小必要更新；不得无故整仓重建

## 工作流（强制）
1. 读取 `PRD/prd.md` 与可选 `PRD/changes.md`
2. 检查 `Prototype/vue3-app` 是否存在；存在则进入 update 模式，不存在则从 `assets/vue3-prototype-template/` 初始化
3. 从 PRD 提取页面、导航、角色、权限、流程、状态、字段、文案和组件需求
4. 基于模板与组件映射更新 `src/pages`、`src/router`、`src/mock`、`src/components`、`src/styles`
5. 只实现 PRD 明确要求的页面和行为；缺口必须显式输出 `gaps`，但只能保留在交付说明、日志或结果摘要中，不得画进正式页面
6. 交付前执行一致性检查、基础可用性检查和非目标检查

## 关键规则（避免低质量）
- 默认更新优先：已有工程时优先保留既有布局壳、组件系统、令牌体系和交互范式
- 统一骨架：所有页面必须复用 `AppShell` 与模板中的基础组件
- 统一令牌：颜色、字号、间距、圆角、阴影、动效全部来自 [design-tokens.json](design-tokens.json) 与 [references/style-tokens.md](references/style-tokens.md)
- 统一组件语义：Pencil 组件到 Vue 组件的映射必须遵循 [references/component-mapping.md](references/component-mapping.md)
- 统一 QA：提交前必须按 [references/qa_checklist.md](references/qa_checklist.md) 自检
- 模拟数据优先：使用 `src/mock` 和前端本地状态支撑交互；不得接入真实 API
- 缺口显式化：PRD 缺字段、规则、流程、权限或样例数据时，必须暴露 `gaps`，不得脑补；但 `gaps` 不进入正式 UI

## 禁止项（强制）
- 禁止开发数据库、后端代码、接口层、服务端鉴权和外部服务依赖
- 禁止把 `PRD/prd_pre.md` 作为输入源
- 禁止自由发挥页面、字段、规则、流程、状态和文案
- 禁止为单个页面私自发明新的按钮体系、表格体系、弹窗体系、配色和间距刻度
- 禁止以“重建全部页面”掩盖增量更新失败；若必须重建，必须明确写出原因与影响

## 资源导航
- 工作流与增量策略：见 [references/workflow.md](references/workflow.md)
- 组件映射：见 [references/component-mapping.md](references/component-mapping.md)
- 样式与令牌：见 [references/style-tokens.md](references/style-tokens.md)
- QA 清单：见 [references/qa_checklist.md](references/qa_checklist.md)
- Vue3 模板骨架：见 `assets/vue3-prototype-template/`

## 最小示例
```text
/vue3
输入：PRD/prd.md + 可选 PRD/changes.md
输出：Prototype/vue3-app
策略：存在既有工程则增量更新，否则初始化模板骨架
```

## 质量门禁（自检）
- [ ] 只在 `/vue3` 下触发
- [ ] 读取源为 `PRD/prd.md`
- [ ] 若存在 `PRD/changes.md`，已作为增量输入消费
- [ ] 输出目录固定为 `Prototype/vue3-app`
- [ ] 未引入后端、数据库、真实接口
- [ ] 新增和修改页面保持统一组件、统一样式、统一交互
- [ ] PRD 缺口已通过 `gaps` 输出，但未进入正式页面
- [ ] 未生成默认品牌、页面摘要、说明卡片、原型身份文案
