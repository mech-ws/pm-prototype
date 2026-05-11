# 快速上手指南（Demo：会议室预订后台）

用一个小而完整的后台场景，在 **约 15～30 分钟**内走通：需求澄清 → 预览 PRD →（可选）HTML 预览 → 交付 PRD →（可选）Vue3 原型。

**Demo 范围（刻意收窄，便于上手）**

| 项 | 约定 |
|----|------|
| 产品 | 单入口后台：会议室预订管理 |
| 角色 | 管理员（全量）、普通员工（仅本人预订） |
| 页面 | 预订列表、新建预订、预订详情 |
| 本期不做 | 与 Outlook/钉钉日历同步、审批流、多租户 |
| 原型路径 | 先 `PRD/prd_pre.md` + HTML；定稿后再 `PRD/prd.md` + Vue3 |

编排与门禁以 `PM_Agent/AGENT.md` 为准；本文只给**可复制的操作顺序**。

---

## 0. 环境准备（一次性）

1. 用 **Cursor** 打开**仓库根目录**（不要只开子文件夹）。
2. 在终端执行：

```powershell
python PM_Agent/scripts/bootstrap.py
```

3. 打开 **Agent 对话**（非仅 Ask）。每条用户消息**必须以命令开头**（如 `/talk`），否则易按普通讨论处理。

**可选**：需要本地跑 Vue3 时安装 Node.js 16+。

---

## 1. 总览：推荐顺序

```mermaid
flowchart TD
  init[初始化 working_spec + skills] --> t1["/talk 第 1 轮：目标与范围"]
  t1 --> t2["/talk 第 2 轮：答关键问题"]
  t2 --> t3["/talk 第 3 轮：权限/样例/边界"]
  t3 --> pre["/write-pre"]
  pre --> html["/html 可选"]
  t3 --> write["/write 或 /write new"]
  write --> vue3["/vue3 可选"]
  write --> pux["/pux 可选 需 Pencil MCP"]
```

- **只想先对齐需求**：做到 `/talk` + `/spec` 即可。
- **想先看页面长什么样**：`/write-pre` → `/html`（浏览器打开 `PM_Agent/state/prd_preview.html`）。
- **要给研发定稿**：门禁满足后 `/write` → `/vue3`。
- **Pencil 线框**：在已有 `PRD/prd.md` 且 MCP 可用时用 `/pux`。

---

## 2. Demo 对话脚本（可直接粘贴）

### 第 1 轮：抛出场景

```
/talk 我想做一个「会议室预订管理」后台（单入口）。管理员可查看全部预订、代他人预订、取消任意预订；普通员工只能看和管自己的预订。核心页面：预订列表、新建预订、预订详情。列表支持按会议室、日期、状态筛选；新建时要校验时间冲突；本期不做日历同步和审批流。请按成熟度诊断，并给出 1～3 个关键问题。
```

**Agent 应做**：成熟度诊断、更新 `PM_Agent/state/working_spec.json`、输出 Spec 卡片与「离 /write 还差什么」、末尾 **本轮工作集**。

**你只需回复**：下面「关键问题」里的答案（不必复述整段需求）。

---

### 第 2 轮：钉死导航与页面

把 Agent 上一轮的问题换成你的答案；若问题不同，用同一结构回答即可。

```
/talk 关键问题答复：
1）导航：一级菜单仅「预订管理」，下挂列表页；新建从列表页按钮进入；详情从列表行点击进入。
2）列表字段：预订编号、会议室名称、日期、时段、预订人、状态（待开始/进行中/已结束/已取消）；默认按创建时间倒序；每页 20 条。
3）新建字段：会议室（下拉）、日期、开始时间、结束时间、用途说明（选填）；提交前校验结束晚于开始、不与同室同时段冲突。
4）详情：只读展示上述字段 + 创建时间；员工仅可取消自己的「待开始」预订，管理员可取消任意待开始预订。
5）UI：单入口后台（single_entry），沿用常见左侧菜单 + 顶栏布局。
请更新 Spec，并说明下一轮工作集。
```

---

### 第 3 轮：后台硬约束（为 `/write` 门禁铺路）

```
/talk 后台约束答复：
- 权限：员工仅可见本人预订；管理员可见全部；越权访问详情返回无权限提示，不泄露他人预订内容。
- 对象与状态：预订单状态仅 待开始→进行中→已结束；取消后变 已取消；已结束/已取消不可再编辑。
- 审计：记录创建、取消操作（操作者、时间、预订编号）；本期不做审计导出。
- 导出：不做批量导出。
- 隐私：列表与详情不展示手机号；用途说明仅预订人与管理员可见。
- 失败：冲突时提示「该时段已被预订」；网络失败可重试提交。
- 样例：列表至少 3 行（含一条已取消）；新建表单给 1 组示例值；边界样例：无权限查看他人详情。
若 Gate 仍不足，请只问剩余 1～3 个关键问题；否则标明可进入 /write-pre。
```

多轮 `/talk` 正常；每轮只改 **本轮工作集**，不必重写已确认内容。

---

### 同步现状（可选）

```
/spec
```

只读 `working_spec` 快照，**不写文件**，适合贴给同事对齐。

---

### 预览 PRD（允许 TBD）

```
/write-pre
```

**产物**：`PRD/prd_pre.md`（过程稿，可有 `TBD`）。

---

### HTML 快速看图（可选）

```
/html
```

**前置**：已有 `PRD/prd_pre.md`。  
**产物**：`PM_Agent/state/prd_preview.html`（或多入口时的 `prd_preview_<entry_id>.html`）。用浏览器打开即可。

---

### 交付 PRD

首次全量定稿：

```
/write new
```

后续小改（依赖 `prd_write_state` 增量）：

```
/write
```

**产物**：`PRD/prd.md`；`PRD/changes.md`；`PRD/archive/`（`new` 时归档）。

若提示 Gate A/B/C/D 未过：回到 `/talk` 补 **本轮工作集** 对应缺口，不要手改 `prd.md` 绕过门禁。

---

### Vue3 原型（可选）

```
/vue3
```

**前置**：已有 `PRD/prd.md`。  
**产物**：`Prototype/vue3-app/`。

本地预览：

```powershell
cd Prototype/vue3-app
npm install
npm run dev
```

---

### Pencil 线框（可选）

需安装 Pencil 扩展并连接 **Pencil MCP**，且在编辑器中打开目标 `.pen`。

```
/pux 按 PRD 更新会议室预订相关页面 Frame
```

**产物**：`Prototype/` 下 `.pen`（无则新建 `Prototype/prototype.pen`）。**禁止**手改 `.pen` 文本。

---

## 3. 跑通后应看到什么

| 阶段 | 主要文件 |
|------|----------|
| `/talk` 后 | `PM_Agent/state/working_spec.json`、`PM_Agent/state/prd_write_state.json` |
| `/write-pre` | `PRD/prd_pre.md` |
| `/html` | `PM_Agent/state/prd_preview*.html` |
| `/write` | `PRD/prd.md`、`PRD/changes.md` |
| `/vue3` | `Prototype/vue3-app/` |
| `/pux` | `Prototype/*.pen` |

`PRD/`、`PM_Agent/state/` 下运行时文件通常不提交 Git；每个新项目从模板重新初始化。

---

## 4. 常见卡点

| 现象 | 处理 |
|------|------|
| Agent 没按命令走 | 确认消息**以 `/talk` 等开头**；工作区为仓库根目录 |
| 提示缺少 `working_spec.json` | 执行 `python PM_Agent/scripts/bootstrap.py` |
| `/html` 失败 | 先 `/write-pre`；`/html` **只读** `prd_pre.md`，不用 `prd.md` |
| `/vue3` 失败 | 先 `/write` 生成 `prd.md` |
| `/write` 被 Gate 拒绝 | 用 `/talk` 补导航、页面闭环、样例数据、权限/审计等；或先用 `/write-pre` 看 `TBD` 缺口 |
| `/pux` 失败 | 检查 Pencil MCP；无 MCP 时改用 `/html` 或 `/vue3` |
| 大改版 | `/write new`；小步迭代用 `/write` |

---

## 5. 换你自己的题目

保留同一套命令顺序，把 Demo 换成你的业务即可。首轮 `/talk` 建议自带：

- 谁用、解决什么问题  
- 单入口还是多入口  
- 3～5 个核心页面或模块  
- 明确 **本期不做**（收窄范围）  
- 1～2 条可判定规则（谁能看、谁能改、失败怎么提示）

更全命令表见 `AGENTS.md`；协议细节见 `PM_Agent/AGENT.md`。
