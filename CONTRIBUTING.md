# 贡献指南

欢迎参与 PM Prototype 项目的开发！本文档将帮助你了解如何贡献代码。

## 🚀 快速开始

### 1. Fork 仓库

在 GitHub 页面右上角点击 "Fork" 按钮

### 2. 克隆仓库

```bash
git clone https://github.com/YOUR_USERNAME/pm-prototype.git
cd pm-prototype
```

### 3. 创建分支

```bash
git checkout -b feature/your-feature-name
```

## 📝 提交规范

### Commit Message 格式

```
<type>(<scope>): <subject>

<body>

<footer>
```

### Type 类型

- `feat`: 新功能
- `fix`: Bug 修复
- `docs`: 文档更新
- `style`: 代码格式调整
- `refactor`: 重构
- `test`: 测试相关
- `chore`: 构建/工具/配置

### 示例

```
feat(agent): 添加新的需求分析技能

- 实现 RA0-RA5 成熟度评估
- 添加反模式识别
- 生成关键问题清单

Closes #123
```

## 🔍 Pull Request 流程

1. **确保代码通过验证**
   - 代码符合项目规范
   - 提交信息清晰准确

2. **创建 PR**
   - 填写清晰的标题和描述
   - 关联相关的 Issue
   - 说明变更内容和原因

3. **代码审查**
   - 等待维护者审查
   - 根据反馈进行修改
   - 讨论通过后合并

## 💡 开发建议

### 分支策略

本项目采用双分支管理：

- **master**: 公开分支
- **local-private**: 本地私有分支（包含 PRD 和原型）

**注意**：提交到远程仓库时，请确保只推送 `master` 分支的公开内容。

### 文件组织

- **Agent 配置**: `PM_Agent/`
- **Skills**: `.trae/skills/`
- **原型**: `Prototype/`（运行时生成）
- **PRD**: `PRD/`（运行时生成）

### 测试验证

提交前请验证：

- [ ] 代码可以正常运行
- [ ] 没有破坏现有功能
- [ ] 提交信息符合规范

## 🤔 常见问题

### Q: 如何报告 Bug？

A: 请通过 [Issues](https://github.com/patsyang/pm-prototype/issues) 报告 Bug，并提供：
- 问题描述
- 复现步骤
- 预期行为
- 实际行为
- 环境信息

## 📞 联系方式

- **GitHub Issues**: [问题反馈](https://github.com/patsyang/pm-prototype/issues)
- **GitHub Profile**: [@patsyang](https://github.com/patsyang)

---

感谢你的贡献！🎉
