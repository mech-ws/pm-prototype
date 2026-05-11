# PM Prototype — Cursor 使用说明（`cursor` 分支）

在 Cursor 中打开本仓库根目录后，Agent 须遵守 `PM_Agent/AGENT.md` 与各 `skills/*/SKILL.md`。

## 首次初始化

1. **Working Spec**（若尚无 `working_spec.json`）：

```powershell
Copy-Item PM_Agent/state/working_spec.template.json PM_Agent/state/working_spec.json
```

2. **安装可在 Agent 中 `@` 到的 Skills**（本机 junction，不提交到 Git）：

```powershell
python PM_Agent/scripts/link_cursor_skills.py
```

## 命令（须写在消息开头）

| 命令 | 作用 |
|------|------|
| `/talk` | 需求讨论；不写 `PRD/` |
| `/spec` | 输出 Working Spec 快照；不改文件 |
| `/write-pre` | 预览 PRD → `PRD/prd_pre.md` |
| `/write` / `/write new` | 交付 PRD → `PRD/prd.md`（及归档） |
| `/html` | 自 `prd_pre.md` 生成 HTML → `PM_Agent/state/prd_preview*.html` |
| `/vue3` | 自 `prd.md` 更新 `Prototype/vue3-app/` |
| `/pux` | Pencil `.pen`（需 Pencil MCP） |

编排顺序与写入边界以 `PM_Agent/AGENT.md` 为准。

## Skills 目录

- **真源**：`skills/<技能目录>/SKILL.md`
- **Cursor 入口**：运行 `link_cursor_skills.py` 后，`.cursor/skills/` 联接至上述目录，便于 `@` 引用。

## Vue3 预览

在已生成 `Prototype/vue3-app` 后：

```powershell
cd Prototype/vue3-app
npm install
npm run dev
```

需要 Node.js 16+。

## 与 `master`（Trae 导向）的差异

本分支将原 `.trae/skills` **重命名为** `skills/`，规则迁入 `.cursor/rules/`；协议文件已同步路径。若需 Trae 旧路径，请使用 `master` 分支。
