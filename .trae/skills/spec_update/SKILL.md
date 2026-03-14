---
name: "spec_update"
description: "把本轮 /talk 结论写入 Working Spec（Confirmed/Assumption/Open Questions 强制分类）。用于每轮讨论结束后更新唯一真相源。"
---

# spec_update

## 触发条件（强制）
- 仅在 `/talk` 语境下、且每轮讨论收束时使用
- `/spec` 不触发（快照不应改动 Working Spec）
- `/write` 不触发（写入前如需补齐缺口，应先回 `/talk` 更新 Spec）

## 输入
- 本轮结论（用要点，不要逐字稿）
- requirements_diagnose 的输出（ra_state / gaps / key_questions / interventions）
- 当前 Working Spec（JSON 结构）

## 输出（必须）
- 更新后的 Working Spec（保持 JSON 结构稳定）
- Spec 卡片（用于 /talk 结尾与 /spec 输出）
说明：用户本轮只需要回答“关键问题”；Spec 卡片中的 Open Questions 只用于沉淀“未决问题池”，不是额外需要本轮回答的一组问题。

## 强制规则
- Confirmed：只能放“可测/可判定”的内容；形容词需求必须改写为规则/状态/动作/验收口径
- Working Spec 全文禁止出现 `TBD`（包括出现在句子里）：
  - 仍不确定的信息：必须改写为可读的 Open Questions 或 Assumptions（并补齐 bad_decision_if_unanswered / how_to_verify / owner），不得用 `TBD` 当占位
  - 用户不关心但又必须定口径的点：允许你做“暂定决策”，写入 Decisions（明确暂定 + 后续回滚触发信号），但同样禁止写 `TBD`
- Assumptions：显式假设；每条都包含 how_to_verify 与 owner
- Open Questions：每条都包含 bad_decision_if_unanswered
- Decisions：当出现方案选择或原则确定，记录 options/decision/consequences/revert_strategy
- 若“decision”来自用户的决策委托（例如“你来定/给最优方案”），必须：
  - 在 decision 文本中标注“暂定”
  - 在 consequences 写清取舍依据与主要风险
  - 在 revert_strategy 写清回滚触发信号与替代方案
- maturity.ra_state：必须来自诊断输出；不得跳级
- maturity.gates_passed：只有在门禁明确通过时才添加 A/B/C/D
- “完备程度”必须可追溯：任何“已完成/已覆盖/都设计完了”等结论，只有在 Spec 中能落为可核对清单时才允许进入 Confirmed；否则必须进入 Open Questions 或 Assumptions（并补 how_to_verify / bad_decision_if_unanswered）

## 组件清单写入（强制）
- 对 `confirmed.pages[]` 的每个页面：必须维护 `ui_components` 字段（数组，且非空）
  - 每个组件项必须包含：
    - pat_component_id：必须精确命中 `.trae/skills/pat-pencil/components.md` 的"组件索引（按 ID / 场景）"表格第一列（组件/区块）
    - type：组件类型，必须为"中文(English)"格式（例如：表格(Table)、表单(Form)、树(Tree)、弹窗(Modal)、抽屉(Drawer)）
  - 允许可选字段：purpose（该组件在本页承担的职责，1 句话）
- 禁止自由发挥组件：不得发明不在 `pat-pencil/components.md` 索引里的 pat_component_id
- 当用户未明确页面组件但页面已进入 confirmed（即页面字段/交互已明确）时：
  - 你必须基于页面信息（key_fields / role_variants / state_rules）补齐最小组件集合，使其可用于 PRD/原型输入
  - 如存在多个合理组件 ID 选择且无法从已知信息判定：不得拍脑袋选其一；必须写入 open_questions 询问"组件口径"，并在本轮 Spec 卡片的 Next 指向"组件口径/原型输入"

## 样例数据写入（强制）
- 对 `confirmed.pages[]` 的每个页面：必须维护 `sample_data` 字段（对象，且非空）
  - 必须包含：
    - 表格样例：至少 3 行数据（若页面包含表格/列表组件）
    - 表单/详情样例：至少 1 组对象（若页面包含表单/详情组件）
  - 边界场景覆盖：至少 1 种边界场景（空态/无权限/失败/部分成功）
- 当用户未明确样例数据但页面已进入 confirmed 时：
  - 必须基于页面字段（key_fields）生成最小组例数据
  - 如无法生成：必须写入 open_questions 询问"样例数据"
  - 禁止跳过或留空

## 冲突与回滚处理（强制）
- 若本轮信息与既有 Confirmed 矛盾：不得覆盖式“拍脑袋更新”
- 处理方式必须二选一：
  - 降级：把原 Confirmed 移入 Open Questions，并写清 bad_decision_if_unanswered
  - 决策化：新增 Decisions，记录 options/decision/consequences/revert_strategy，并在 decision 标注“暂定”（如属于决策委托）

## Spec 卡片输出格式（固定）
- Confirmed：3~7 条（每条 1 行，禁止长段解释）
- Assumptions：1~5 条（每条 1 行，字段齐全即可）
- Open Questions：0~8 条（用于沉淀“未决问题池”，默认不展开给用户；若本轮无需展示可写 1 行：Open Questions：略（已写入 Working Spec）；若需展示，优先引用关键问题避免重复；逐条展示时每条必须包含 bad_decision_if_unanswered）
- Next：下一轮要打穿的问题域（例如“权限/审计/导出控制”）

## PRD 增量状态维护（强制）
说明：`/talk` 可能连续多轮才触发 `/write`。为了保证 `/write`（默认 update）能稳定产出“可用于增量原型更新”的 changes 记录，本技能在每轮 `/talk` 写入 Working Spec 成功后，都必须同步更新 PRD 增量状态文件。

### 文件约定
- 状态文件：`PM_Agent/state/prd_write_state.json`
- Working Spec：`PM_Agent/state/working_spec.json`

### 更新规则（每轮 /talk 收束后执行）
- 前置：仅当本轮 Working Spec 写入成功后才允许更新状态文件；若写入失败，不得改动状态文件
- 必须调用脚本更新状态文件：`python .trae/skills/spec_update/scripts/update_prd_write_state.py`
- 脚本会计算本轮 Working Spec 的指纹并写入 state.current 与 pending.units
- 首次建立 baseline（仅当 baseline.spec_hash 为空）：
  - baseline = current（作为“变更跟踪起点”）
  - pending.units = []
- 常规更新（baseline 已存在）：
  - pending.units 必须由 baseline.unit_hashes 与 current.unit_hashes 重新计算得到（不做人工总结、不做拍脑袋合并）
  - change_type 仅允许：added | modified | removed

## 最小示例（Spec 卡片片段）
```json
{
  "【Confirmed】": [
    "导出仅允许管理员执行；导出对象=报告；文件命名=<报告名称>_<状态>_<YYYYMMDD-HHmm>.docx",
    "不做审计留痕（MVP）"
  ],
  "【Assumptions】": [
    {
      "assumption": "默认不允许导出敏感字段",
      "how_to_verify": "与安全/合规负责人确认导出策略",
      "owner": "产品"
    }
  ],
  "【Open Questions】": [
    {
      "question": "哪些字段属于敏感字段？是否允许导出？",
      "bad_decision_if_unanswered": "可能默认放开导出导致合规失败或数据泄露"
    }
  ],
  "【Next】": [
    "导出/审计/隐私口径"
  ]
}
```

## 质量门禁（自检）
- [ ] Confirmed 不包含“灵活/可视化/高性能/安全/好用”等纯形容词
- [ ] Assumptions 每条都有 how_to_verify 与 owner
- [ ] Open Questions 每条都有 bad_decision_if_unanswered，或使用“略（已写入 Working Spec）”
- [ ] Spec 卡片字段齐全且数量范围正确
- [ ] Working Spec 写入成功后，已同步更新 `PM_Agent/state/prd_write_state.json`
