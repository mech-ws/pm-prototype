# PM Prototype

🚀 **AI 驱动的产品经理原型工具** - 通过自然语言对话快速生成产品需求文档（PRD）和可交互原型

> **分支说明**：当前为 **`cursor` 分支** — Skills 位于 `skills/`，配套 Cursor Rules 与 [`AGENTS.md`](AGENTS.md)。若你需要旧版 **Trae + `.trae/skills`** 目录结构，请切换到 **`master`** 分支。

---

## 📖 简介

PM Prototype 是一个智能化的产品经理工具箱，通过 AI Agent 辅助完成从需求分析到原型生成的完整流程。你只需要用自然语言描述产品想法，它就能帮你：

- ✅ 分析需求成熟度
- ✅ 生成结构化产品需求文档（PRD）
- ✅ 创建可交互的 Vue3 原型
- ✅ 维护需求变更追踪

---

## ✨ 核心功能

### 1. **智能需求分析**
- 需求成熟度评估（RA0~RA5 模型）
- 自动识别需求反模式
- 生成关键问题清单
- 提供可执行方案建议

### 2. **PRD 自动生成**
- 结构化产品需求文档
- 页面规格说明（组件/交互/状态）
- 权限与审计规则
- 验收标准（Given/When/Then）

### 3. **快速原型开发**
- **Pencil 原型** - 可视化线框图设计草图（`.pen` 文件）
- **HTML 原型** - 快速交互预览（单文件 HTML）
- **Vue3 原型** - 正式开发原型（Vite + Vue3 项目）
- 组件化 UI 构建
- 模拟数据展示
- 支持单页/多页应用模式

### 4. **变更追踪管理**
- 增量更新支持
- 版本归档
- 变更记录维护
- 状态哈希校验

---

## 📦 项目结构
**pat-pencil 与 prd-render-vue3 中含 UX 规范，可按项目让 AI 引用。**

```
PM-Prototype/
├── PM_Agent/                 # Agent 编排与状态
│   ├── AGENT.md
│   ├── skill_registry.json
│   ├── scripts/              # 如 link_cursor_skills.py
│   └── state/
│       ├── README.md
│       └── working_spec.template.json
├── skills/                   # Skills（各子目录含 SKILL.md）
├── .cursor/rules/            # Cursor 项目规则（随仓库提交）
├── PRD/                      # 运行时生成（默认不提交内容）
├── Prototype/
├── AGENTS.md                 # Cursor 快速上手
├── README.md
└── LICENSE
```

---

## 🚀 快速开始

### 前置要求

- **Cursor**（推荐）或 Trae / 其他编辑器
- Node.js 16+、npm 或 yarn（仅本地跑 **Vue3 原型**时需要）

### 安装步骤

1. **克隆并切换到本分支**
   ```bash
   git clone https://github.com/patsyang/pm-prototype.git
   cd pm-prototype
   git checkout cursor
   ```

2. **用 Cursor 打开仓库根目录**，阅读根目录 [`AGENTS.md`](AGENTS.md)。

3. **初始化 PM Agent 状态**
   ```powershell
   Copy-Item PM_Agent/state/working_spec.template.json PM_Agent/state/working_spec.json
   ```

4. **（推荐）安装 Cursor 可 `@` 的 Skills**
   ```powershell
   python PM_Agent/scripts/link_cursor_skills.py
   ```

5. **安装原型依赖**（可选）
   ```bash
   cd Prototype/vue3-app
   npm install
   ```

6. **启动原型开发服务器**（可选）
   ```bash
   npm run dev
   ```

---

## 📚 使用指南

### 基本工作流

#### 1. 需求讨论（`/talk`）
```
/talk 我想做一个数据治理平台，需要管理数据资产目录...
```

AI 会：
- 分析需求成熟度
- 提出 1-3 个关键问题
- 输出 Spec 卡片（Confirmed/Assumptions/Open Questions）

#### 2. 生成 PRD（`/write`）
```
/write
```

生成结构化 PRD 文档到 `PRD/prd.md`

#### 3. 生成原型（`/vue3`）
```
/vue3
```

生成 Vue3 前端原型到 `Prototype/vue3-app/`

#### 4. 生成 HTML 预览（`/html`）
```
/html
```

生成可交互的 HTML 原型预览

#### 5. 生成 Pencil 原型（`/pux`）
```
/pux
```

生成 Pencil 原型文件（`.pen`），需在编辑器中安装 **Pencil** 扩展并配置 **Pencil MCP**（Cursor 与 VS Code 系通常可用同类扩展）。

**Pencil 原型特点**：
- 🎨 可视化线框图设计
- 📐 快速页面布局草图
- 🔗 页面间跳转关系
- 💾 在编辑器内编辑和预览

**使用 Pencil 原型**：
1. 在 Cursor 中打开生成的 `.pen` 文件
2. 使用 Pencil 插件编辑线框图
3. 导出为图片或 PDF 用于分享

---

### 原型类型对比

| 原型类型 | 命令 | 用途 | 输出格式 |
|---------|------|------|---------|
| **HTML 原型** | `/html` | 快速预览、演示 | `.html` |
| **Pencil 原型** | `/pux` | 高保真设计图 | `.pen` |
| **Vue3 原型** | `/vue3` | 高保真正式原型 | Vue 项目 |

**使用流程只需达到目的就好，无强约束**：
1. 使用 `/html` 生成交互预览，此阶段未增加交互和样式约束，目的是灵感和业务检查。
2. 使用 `/pux` 生成 Pencil 草图，快速讨论页面布局，UX小伙伴的主要工具，也可以和PRD一起给到开发团队，直接Vibe Coding。
3. 使用 `/vue3` 生成正式原型，将PRD和VUE原型给到开发团队，直接Vibe Coding

### 可用命令

| 命令 | 说明 |
|------|------|
| `/talk` | 需求讨论与澄清 |
| `/spec` | 输出 Working Spec 快照 |
| `/write-pre` | 生成过程预览 PRD |
| `/write` | 生成交付 PRD |
| `/html` | 生成 HTML 原型预览 |
| `/vue3` | 生成 Vue3 正式原型 |
| `/pux` | 生成 Pencil 原型草图 |

---

15035344@qq.com