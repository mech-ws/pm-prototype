# PRD 变更记录

## 元信息
- prototype_pen_selection_policy: 优先用户在 /pux 指定，其次取 Prototype/ 下最近修改的 .pen
- prototype_frame_naming: Page/<page_id>@<entry_id>
- prototype_frame_id_naming: page_<page_id>_<entry_id>
- consume_policy: auto  # auto: /pux 成功后自动归档; manual: 需显式归档

## 变更条目（待应用）
> 仅此章节参与 /pux 增量定位；执行成功后条目应移动到"已应用归档"。

### CHG-001
- occurred_at: TBD（YYYY-MM-DD HH:mm:ss）
- mode: update | new
- scope: TBD（页面/对象/流程/规则/数据字典/验收标准）
- summary: TBD（一句话概述）
- details:
  - TBD（要点 1）
  - TBD（要点 2）
- pux_scope（用于 /pux 增量定位）: TBD（global_rules | pages_only | mixed）
- targets（用于 /pux 增量定位）:
  - prd_units: TBD（例如：page:report_list、global:ui_framework）
  - page_ids: TBD（例如：report_list, task_fill）
  - entry_ids: TBD（例如：entry_admin, entry_user）
  - pen_frames: TBD（例如：Page/report_list@entry_admin）
- pux_delta（机器可读，供快速提取）:
```json
{
  "pen_file": "Prototype/<auto>",
  "pen_selection_policy": "优先用户在 /pux 指定，其次取 Prototype/ 下最近修改的 .pen",
  "scope": "TBD",
  "units": ["TBD"],
  "pages": ["TBD"],
  "entries": ["TBD"],
  "frames": ["TBD"],
  "notes_hint": ["TBD"]
}
```
- prd_sections:
  - TBD（定位到 PRD 小节标题或编号）
- impact:
  - 对原型：TBD
  - 对研发：TBD
  - 对测试/验收：TBD
- followups（用于 /talk）:
  - TBD（追问 1：不回答会导致什么错误决策）

## 已应用归档
> /pux 禁止读取本章节；仅用于保留历史与审计。
