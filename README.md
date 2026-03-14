# PM Prototype

🚀 **AI 驱动的产品经理原型工具** - 通过自然语言对话快速生成产品需求文档（PRD）和可交互原型

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Vue 3](https://img.shields.io/badge/Vue-3.x-green.svg)](https://vuejs.org/)
[![Vite](https://img.shields.io/badge/Vite-latest-purple.svg)](https://vitejs.dev/)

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
- Vue3 + Vite 前端原型
- 组件化 UI 构建
- 模拟数据展示
- 支持单页/多页应用模式

### 4. **变更追踪管理**
- 增量更新支持
- 版本归档
- 变更记录维护
- 状态哈希校验

---

## 🛠️ 技术栈

| 分类 | 技术 |
|------|------|
| **前端框架** | Vue 3 |
| **构建工具** | Vite |
| **AI Agent** | Trae AI |
| **原型工具** | Pencil（可选） |
| **状态管理** | Working Spec JSON |
| **文档格式** | Markdown |

---

## 📦 项目结构

```
PM-Prototype/
├── PM_Agent/              # AI Agent 配置
│   ├── AGENT.md          # Agent 编排协议
│   ├── skill_registry.json # Skills 注册表
│   └── state/            # 运行时状态
│       ├── README.md
│       └── working_spec.template.json
├── PRD/                   # 产品需求文档（运行时生成）
│   └── .gitkeep
├── Prototype/             # 原型文件
│   ├── vue3-app/         # Vue3 原型工程（运行时生成）
│   └── .gitkeep
├── .trae/                 # Trae IDE 配置与 Skills
│   ├── rules/
│   └── skills/
├── README.md
└── LICENSE
```

---

## 🚀 快速开始

### 前置要求

- Node.js 16+ 
- npm 或 yarn
- Trae IDE（推荐）

### 安装步骤

1. **克隆仓库**
   ```bash
   git clone https://github.com/patsyang/pm-prototype.git
   cd pm-prototype
   ```

2. **初始化 PM Agent 状态**
   ```powershell
   Copy-Item PM_Agent/state/working_spec.template.json PM_Agent/state/working_spec.json
   ```

3. **安装原型依赖**（可选）
   ```bash
   cd Prototype/vue3-app
   npm install
   ```

4. **启动原型开发服务器**（可选）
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

## 🤝 贡献指南

欢迎贡献！请遵循以下步骤：

1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启 Pull Request

详见 [CONTRIBUTING.md](CONTRIBUTING.md)

---

## 📄 许可证

本项目采用 **MIT 许可证** - 查看 [LICENSE](LICENSE) 文件了解详情

### MIT License 摘要

✅ **允许**：
- 商业使用
- 修改源码
- 分发
- 私有使用

⚠️ **条件**：
- 保留版权和许可证声明

---

## 🙏 致谢

- [Vue.js](https://vuejs.org/) - 渐进式 JavaScript 框架
- [Vite](https://vitejs.dev/) - 下一代前端构建工具
- [Trae AI](https://trae.ai/) - AI 驱动的开发环境

---

## 📬 联系方式

- **作者**：patsyang
- **GitHub**：[@patsyang](https://github.com/patsyang)
- **Issues**：[问题反馈](https://github.com/patsyang/pm-prototype/issues)

---

<div align="center">

**Made with ❤️ by patsyang**

</div>
