---
name: pat-pencil
description: /pux 生成/更新 Pencil 原型（.pen）；仅当用户显式输入 /pux 或明确要求更新 .pen 原型时触发（包含 JSON 校验/截图抽查）
---

# pat-pencil

## 可渲染与不可渲染（强制）
- 可渲染：页面标题、字段标签、按钮文字、状态标签、最终用户提示、空态/错态、帮助文案、示例数据
- 不可渲染：页面摘要、系统代号、需求解释、实现约束、权限摘要、列表规则、验收描述、开发注释、入口说明、角色说明
- 若 PRD 没有显式拆分 `页面元数据（非渲染）`、`原型可见内容` 与 `实现与约束`，先做内部过滤，再落到画布
- 需求说明只能保留在非画布分析过程，不允许作为最终 `.pen` 画面元素出现
- 只有 PRD 显式声明为最终用户可见且指定展示方式的提示，才允许绘制到画布
- `gaps` 只允许出现在交付说明，不允许作为页面组件、横幅、便签或卡片绘制

## 入口与泄漏门禁（强制失败）
- multi-entry 原型继续按 `Page/<page_id>@<entry_id>` 拆页，但不得绘制管理员/填报者入口切换控件
- 画布上出现 `仅管理员可见`、`支持筛选/搜索/多选`、`默认按创建时间倒序`、`交互约束`、`列表规则`、`演示说明` 等文案时，视为失败
- 截图验收时必须专门检查需求性文案泄漏、角色混显、伪交互控件三类问题
- 画布上出现默认品牌、系统代号、原型身份标题、`Prototype`、`Demo`、缺口卡片或缺口便签时，视为失败

## 触发条件（强制）
- 仅当用户显式 `/pux` 或明确要求"生成/更新原型（.pen）"时可用
- 不得在 `/talk` 与 `/write` 语境下自行触发
- 若不满足触发条件，必须拒绝执行，仅输出缺口清单与触发方式

## 置顶执行清单（强制）
1. **P0 环境门禁**：验证 Pencil MCP 可用性，失败则立即停止
2. **读取输入**：`PRD/prd.md`（可选合并 `PRD/changes.md`）
3. **P1 Frame 门禁**：全量生成时闭环页面矩阵；增量更新时校验工作集 frames
4. **P2 逐页完成**：每页达到"可评审级"内容密度
5. **P3 验证**：每完成一页截图抽查；修改后 JSON 校验
6. **P4 交付**：输出"任务清单完成情况 + 冲突检测"

## 目标与交付底线
- 产出可用于评审与开发对齐的 Pencil 原型，严格按 PRD 落地页面与交互
- 交付底线：Frame 覆盖率达标、页面内容完成度达标、截图检查通过、`.pen` 为合法 JSON

## 输入与输出
- **输入**：`PRD/prd.md`（必选）、`PRD/changes.md`（可选）
- **输出**：`Prototype/` 下已存在的 `.pen`（若有多个选最近修改的），或新建 `Prototype/prototype.pen`

## 增量执行策略
- 工作集来源优先级：`pux_delta.frames` → `targets.pen_frames` → 推导 `Page/<page_id>@<entry_id>`
- 空工作集时停止并输出"无待应用变更"
- MCP 读取使用最小必要 `readDepth/searchDepth`（默认 ≤2/≤3）

## changes.md 清理机制（强制）
- 执行时机：/pux 成功后（页面更新完成 + 截图通过 + JSON 校验通过）
- 执行动作：将已应用条目移至 `## 已应用归档`，或清空为"无待应用变更"

## 硬约束（不可违背）
- Tokens 真源：`design-tokens.json`，新增设计优先使用变量
- 字体：设计稿用 `"Microsoft Yahei", Arial, sans-serif`
- 图标：`Material Symbols Rounded`（节点类型 `icon_font`）
- 组件复用：`reusable: true` 定义组件；`ref` 复用；`U()` 覆盖属性
- 环境门禁：MCP 不可用时立即停止，禁止直接修改 `.pen` 文件

## 关键规则
- 优先复用：已有可复用组件必须 `ref` 复用
- 优先变量：tokens 已存在则禁止硬编码
- 注释承载：使用 Sticky Note（`type: "note"`），模板见 [references/sticky_note_template.md](references/sticky_note_template.md)
- 分段验收：每完成一个页面就截图抽查

---

## 门禁（强制，未通过则视为未交付）

### P0 环境检查
- 调用 `mcp_pencil_get_editor_state({ include_schema: false })`
- 失败时输出错误信息并停止：
  ```
  ❌ Pencil MCP 不可用。请检查：1) Pencil 扩展是否安装启用；2) 是否已打开 .pen 文件；3) 尝试重启 Cursor。
  ```

### P1 Frame 覆盖率
- 从 PRD "导航与页面清单"推导页面矩阵，每个 `page_id` 至少 1 个 Frame
- Modal 场景创建独立 Modal Frame（命名：`Modal/<page_id>_<action>`）
- 命名规范：页面 Frame = `Page/<page_id>[@<entry_id>]`，ID = `page_<page_id>[@<entry_id>]`

### P2 页面内容完成度
- 页面结构完整：Header + Content 区块分组
- 组件落地：PRD 要求的组件必须作为实际 UI 节点存在（禁止仅用 Sticky Note 替代）
- 数据形态可见：表格≥3行示例、列表≥3条、表单≥1组字段
- 操作入口：只出现 PRD 明确要求的入口，不得凭空添加

### P3 验证
- 每新增/修改页面 Frame：截图抽查（对齐/间距/字体/遮挡/溢出）
- 全部完成后：JSON 校验

### P4 输出
- 必须输出"任务清单完成情况"，每项明确 ✅/⚠️/❌

---

## 工作流
1. 验证 MCP 可用性 → 载入/创建 `.pen`
2. 读取 PRD → 生成页面矩阵与逐页内容清单
3. 创建/核对页面 Frame（P1 门禁）
4. 逐页填充内容 → 截图验证（P2/P3 门禁）
5. JSON 校验 → 输出完成清单（P4 门禁）
6. 清理 changes.md

## 冲突检测（必须输出）
```
冲突检测：
- 组件复用：✅无冲突 / ⚠️发现重复，已改用 ref
- tokens：✅无漂移 / ⚠️发现硬编码值
- 资产：✅无重复 / ⚠️发现重复资产
- 版式：✅无溢出 / ⚠️发现溢出
```

---

## Pencil MCP 工具清单

| 分类 | 工具 | 用途 |
|-----|------|------|
| 环境 | `mcp_pencil_get_editor_state` | 获取编辑器状态 |
| 读取 | `mcp_pencil_batch_get` | 批量获取节点 |
| 读取 | `mcp_pencil_get_screenshot` | 节点截图 |
| 创建 | `mcp_pencil_batch_design` | 批量创建/更新节点 |
| 修改 | `mcp_pencil_replace_all_matching_properties` | 批量替换属性 |
| 修改 | `mcp_pencil_set_variables` | 设置设计变量 |
| 布局 | `mcp_pencil_find_empty_space_on_canvas` | 查找空白区域 |

详细用法见下方"原型绘制流程"。

---

## 原型绘制流程

### 1. 环境确认
```javascript
mcp_pencil_get_editor_state({ include_schema: false })
```

### 2. 设置变量（首次创建）
```javascript
mcp_pencil_set_variables({ filePath: "<file.pen>", variables: { /* 参考 design-tokens.json */ } })
```

### 3. 列出可复用组件
```javascript
mcp_pencil_batch_get({ filePath: "<file.pen>", patterns: [{ reusable: true }], readDepth: 2 })
```

### 4. 批量创建节点
```javascript
mcp_pencil_batch_design({ filePath: "<file.pen>", operations: "..." })
```

### 5. 批量替换属性
```javascript
mcp_pencil_replace_all_matching_properties({ filePath: "<file.pen>", parents: ["id1"], properties: { "fillColor": [{ "from": "#FFF", "to": "#F0F2F5" }] } })
```

### 6. 查找空白区域
```javascript
mcp_pencil_find_empty_space_on_canvas({ filePath: "<file.pen>", direction: "right", width: 600, height: 400, padding: 24 })
```

### 7. 截图验证
```javascript
mcp_pencil_get_screenshot({ filePath: "<file.pen>", nodeId: "<node-id>" })
```

---

## 设计规范速查
- **颜色**：`background` `foreground` `card` `primary` `success` `warning` `destructive` `border`
- **字号**：`xs(10)` `sm(12)` `base(14)` `lg(16)` `xl(18)` `2xl(20)` `3xl(24)`
- **间距**：`0/1/2/3/4/5/6/8/10/12` → `0/4/8/12/16/20/24/32/40/48px`
- **圆角**：`sm(6)` `md(4)` `lg(12)` `xl(16)` `full(9999)`
- **画布**：`desktop(1440×900)` `desktop-lg(1920×1080)`
- 完整 tokens 见 [design-tokens.json](design-tokens.json)

## 图标规范
- 节点：`type: "icon_font"`，`iconFontFamily: "Material Symbols Rounded"`
- 尺寸：16 / 20 / 24 / 32 / 48
- 常用：`menu` `close` `search` `add` `edit` `delete` `info` `warning` `error`

## JSON 质量检查
```powershell
python -m json.tool "<your-file.pen>" | Out-Null
```

---

## 输出格式
```
Plan：
- 页面矩阵：<page_id 列表>
- Modal 矩阵：<modal 场景列表>

任务清单完成情况：
- [ ] P0 环境门禁通过
- [ ] P1 Frame 覆盖率通过
- [ ] <Page/...> 完成 + 截图通过
- [ ] P3 JSON 校验通过

冲突检测：
- 组件复用：✅
- tokens：✅
- 资产：✅
- 版式：✅
```

---

## 关联文件
- 组件模板：[components.md](components.md)
- Sticky Note 模板：[references/sticky_note_template.md](references/sticky_note_template.md)
- QA 清单：[references/qa_checklist.md](references/qa_checklist.md)
- Design Tokens：[design-tokens.json](design-tokens.json)
