# PM Agent 状态文件说明

## 文件结构

- `working_spec.template.json` - 工作规范模板（首次使用时复制为 `working_spec.json`）
- `working_spec.json` - 当前工作规范状态（运行时生成，已忽略）
- `prd_write_state.json` - PRD 写入状态（运行时生成，已忽略）

## 首次使用步骤

1. 复制模板文件：
   ```powershell
   Copy-Item PM_Agent/state/working_spec.template.json PM_Agent/state/working_spec.json
   ```

2. 开始使用 PM Agent 进行需求分析和 PRD 编写

## 注意事项

- 这些状态文件会在 PM Agent 运行时自动更新
- 状态文件包含项目特定的需求和设计哈希值
- 每个项目应该从模板开始，生成自己的状态文件
- 不要将实际的状态文件提交到版本控制
