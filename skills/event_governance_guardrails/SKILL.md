---
name: "event_governance_guardrails"
description: "生成审计/行为事件清单与字段规范（No PII、命名规则、禁止项）。用于任何会产生审计事件/行为事件的模块设计。"
---

# event_governance_guardrails

## 触发条件（强制）
- 当出现“需要审计的关键操作”（创建/编辑/删除/导出/审批/权限变更等）时使用
- 输出必须遵守 No PII，且只描述事件治理口径，不输出埋点 SDK/实现代码

## 输入
- 关键操作列表（例如：创建/编辑/删除/导出/分配/提交/审批）
- 角色与权限约束
- 对象模型与关键字段（标注敏感字段）
- 导出/变更路径

## 输出（必须）
### 1) 事件清单（按业务操作分组）
每个事件必须包含：
- event_name（命名规范见下）
- trigger（触发条件）
- actor（操作者：角色/用户）
- object（客体：对象类型/对象标识）
- properties（允许字段：口径明确、可行动；禁止敏感字段）
- audit_level（例如：必审计/可选/不需要）
- retention（事件保留策略占位）

### 2) 命名规范（强制）
- 统一风格：`<domain>.<object>.<action>`（示例：`dsra.report.export`）
- 动词使用过去时或动词原形保持一致（择一，全局统一）

### 3) No PII（强制）
- 禁止把姓名/手机号/身份证/邮箱/地址/口令/令牌/明文内容等写入事件属性
- 若必须关联用户：仅使用内部 user_id / tenant_id 等非 PII 标识
- 对敏感业务字段：用“分类标签/范围/是否命中”替代原值

## 最小示例（事件片段）
```json
{
  "event_name": "dsra.report.export",
  "trigger": "用户点击“导出”并导出任务创建成功",
  "actor": { "role": "审计员", "user_id": "TBD" },
  "object": { "type": "report", "id": "TBD" },
  "properties": {
    "export_format": "csv",
    "field_whitelist_id": "TBD",
    "contains_sensitive": "TBD"
  },
  "audit_level": "必审计",
  "retention": "TBD"
}
```

## 禁止项示例（不得出现在 properties）
- email / phone / name / address / id_card / password / token
- content / raw_payload / 明文业务字段原值（尤其敏感字段）

## 质量门禁（自检）
- [ ] 每个关键操作都有对应事件
- [ ] properties 中不包含 PII 或敏感原值
- [ ] 每个事件都包含 actor/object/trigger
