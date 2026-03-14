# Pencil 组件到 Vue3 组件映射

本文件定义 `pat-pencil` 组件库在 Vue3 原型中的落地规则。目的是保证不同轮次生成和修改都使用同一套 Vue 组件语义，而不是每次重新发明实现。

## 映射原则
- 优先复用模板内现成 Vue 组件。
- 同一类业务语义始终映射到同一个 Vue 组件。
- 不因页面不同而切换交互模式、配色策略或间距体系。
- PRD 未要求的复杂组件不要提前实现。

## 组件映射表

| Pencil 组件 | Vue3 组件 | 使用规则 |
|---|---|---|
| `Button/Primary` | `BaseButton variant="primary"` | 主操作按钮，页面内保持唯一主焦点 |
| `Button/Secondary` | `BaseButton variant="secondary"` | 次操作按钮 |
| `Button/Ghost` | `BaseButton variant="ghost"` | 弱操作、返回、取消 |
| `Button/Destructive` | `BaseButton variant="danger"` | 删除、停用、不可逆操作 |
| `Modal/Shell` | `BaseModal` | 统一弹层骨架、统一 footer 按钮区 |
| `Modal/Confirm` | `BaseModal tone="confirm"` | 二次确认，不新增额外视觉分支 |
| `Modal/Form` | `BaseModal tone="form"` | 表单弹窗 |
| `Drawer/Shell` | `BaseDrawer` | 右侧详情与编辑抽屉 |
| `Text Input` | `BaseField type="text"` | 普通输入 |
| `TextArea/Default` | `BaseField type="textarea"` | 多行说明 |
| `Select/Default` | `BaseField type="select"` | 枚举字段 |
| `Switch/On/Off` | `BaseSwitch` | 布尔状态 |
| `Checkbox` | `BaseCheckbox` | 多选与勾选 |
| `Form/Container` | `FormSection` | 表单区域分组 |
| `Data Table Header/Row/Cell` | `BaseTable` | 统一表格骨架与表头样式 |
| `Pagination` | `BasePagination` | 统一分页条 |
| `Standard Card` | `BaseCard` | 页面容器、概览卡片 |
| `Descriptions/List` | `KeyValueList` | 详情页 KV 展示 |
| `Badge` | `BaseBadge` | 状态标签 |
| `State/*` | `StatePanel` | 空态、错态、无权限、缺口提示 |
| `Desktop Header` | `AppShell` 顶部栏 | 顶栏只走一个骨架 |
| `Desktop Page` | `AppShell` + `PageSection` | 后台页面标准布局 |

## 禁止项
- 不得混用多个按钮系统。
- 不得在单个页面里创造新的卡片、表格或弹窗视觉规范。
- 不得为某个页面单独定义新的间距刻度或圆角刻度。
- 不得在 PRD 没要求时引入图表、拖拽、富文本等复杂组件。

## 新组件准入
- 只有当 PRD 明确要求，且现有映射无法承载时，才允许新增 Vue 组件。
- 新组件必须继承模板中的变量、命名方式和交互约束。
