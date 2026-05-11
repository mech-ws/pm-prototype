# PM Agent 状态文件说明

## 文件结构

- `working_spec.template.json` — Working Spec 空壳模板（提交到 Git）
- `working_spec.json` — 当前需求真源（运行时生成，已忽略）
- `prd_write_state.template.json` — PRD 增量状态模板（参考结构）
- `prd_write_state.json` — PRD 写入状态（首轮 `/talk` 后由脚本维护，已忽略）

## 首次使用

在仓库根目录执行：

```powershell
python PM_Agent/scripts/bootstrap.py
```

该命令会：

1. 若尚无 `working_spec.json`，从模板创建
2. 将 `skills/` 联接至 `.cursor/skills/`，便于在 Cursor 中 `@` 技能

需要重置需求真源时：

```powershell
python PM_Agent/scripts/bootstrap.py --force-spec
```

## 注意事项

- 状态文件会在 PM Agent 运行时自动更新
- 每个项目应从模板开始，生成本机状态文件
- 不要将实际状态文件提交到版本控制
