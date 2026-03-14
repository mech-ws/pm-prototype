# Git 分支管理说明

## 分支结构

本项目采用**双分支策略**实现本地私有内容与远程开源内容的分离：

### 📦 master 分支（公开）

**用途**：推送到远程仓库的开源分支

**包含内容**：
- ✅ `.gitignore` - Git 忽略规则
- ✅ `PRD/.gitkeep` - PRD 目录占位文件
- ✅ `Prototype/.gitkeep` - 原型目录占位文件
- ✅ `PM_Agent/state/README.md` - 状态文件说明
- ✅ `PM_Agent/state/working_spec.template.json` - 工作规范模板

**不包含**：
- ❌ `PRD/` 目录的实际内容（需求文档）
- ❌ `Prototype/` 目录的实际内容（原型源码）
- ❌ `.trae/` 目录（IDE 配置和技能）
- ❌ `PM_Agent/` 目录的实际配置
- ❌ `PM_Agent/state/working_spec.json` - 运行时状态
- ❌ `PM_Agent/state/prd_write_state.json` - 写入状态

### 🔒 local-private 分支（本地私有）

**用途**：本地开发和管理私有内容，**永不推送到远程**

**包含内容**：
- ✅ 所有 master 分支的内容
- ✅ `PRD/` 目录的完整内容
- ✅ `Prototype/` 目录的完整内容（不含 `node_modules/`）
- ✅ `.trae/` 目录的完整配置
- ✅ `PM_Agent/` 目录的完整配置
- ✅ 运行时状态文件

## 工作流程

### 日常开发

1. **在 local-private 分支开发**
   ```powershell
   git checkout local-private
   # 进行需求分析、PRD 编写、原型开发
   ```

2. **提交私有内容**
   ```powershell
   git add .
   git commit -m "更新 PRD 和原型"
   ```

### 准备开源发布

1. **切换到 master 分支**
   ```powershell
   git checkout master
   ```

2. **验证公开内容**
   ```powershell
   git status
   # 确认只有 .gitkeep 和模板文件
   ```

3. **推送到远程仓库**
   ```powershell
   git push origin master
   ```

### 从远程同步

```powershell
# 在 master 分支同步远程更新
git checkout master
git pull origin master

# 合并到本地私有分支
git checkout local-private
git merge master
```

## 重要提醒

⚠️ **永远不要推送 local-private 分支到远程**
```powershell
# ❌ 错误：不要这样做
git push origin local-private

# ✅ 正确：只推送 master 分支
git checkout master
git push origin master
```

⚠️ **node_modules 处理**
- `Prototype/vue3-app/node_modules/` 已被 `.gitignore` 忽略
- 克隆后需要重新安装依赖：
  ```powershell
  cd Prototype/vue3-app
  npm install
  ```

## 克隆后的初始化

其他人克隆你的开源仓库后：

```powershell
# 1. 克隆仓库
git clone <仓库地址>
cd PM-Prototype

# 2. 初始化 PM Agent 状态
Copy-Item PM_Agent/state/working_spec.template.json PM_Agent/state/working_spec.json

# 3. 安装原型依赖（如需要）
cd Prototype/vue3-app
npm install
```

## 分支列表查看

```powershell
# 查看所有本地分支
git branch

# 查看当前所在分支
git status
```

当前分支标记说明：
- `* master` - 当前在 master 分支（公开）
- `  local-private` - 本地私有分支
