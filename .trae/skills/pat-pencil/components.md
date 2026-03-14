# 组件模板

遵循uDSP，本文件为组件模板的索引入口；模板按域拆分到多个 `components-*.md` 文件中。

## 快速检索（双通道）

### 通道 1：结构化索引（优先）
1. 先在“组件索引”中用关键词定位到组件 ID（如 `Modal/Shell`、`Table/HeaderSort`）。  
2. 再看“文件”列：只打开该文件，在文件内搜索组件 ID 或标题关键字复制使用（避免一次性加载大文档）。

### 通道 2：全文兜底（索引未命中时）
当索引找不到时，用同义词表扩展关键词后再全文搜索（例如：`弹窗`/`对话框`/`confirm`/`Modal`）。

### 同义词表（用于扩展检索）
- 弹窗 = 对话框 = Modal
- 抽屉 = 侧滑 = Drawer
- 筛选区 = 筛选条 = FilterBar
- 表格 = Table = Data Table
- 分页 = Pagination
- 富文本 = RichText = Editor
- 树 = Tree = Outline
- 拖拽 = Drag = Drag&Drop = DnD
- 空状态 = Empty State
- 错误态 = Error State
- 批量操作 = Batch Actions

## 组件索引（按 ID / 场景）

| 组件/区块 | 关键词（用于搜索） | 常见场景 | 文件 |
|---|---|---|---|
| Button/Primary / Secondary / Ghost / Destructive | 按钮 / 主按钮 / 次按钮 / 危险 | 列表工具栏、表单提交、确认操作 | components-actions.md |
| Modal/Shell | 弹窗 / 对话框 / overlay | 统一弹窗外壳（标题/内容/底部按钮） | components-overlays.md |
| Modal/Confirm | 确认 / 删除确认 / 二次确认 | 不可逆操作确认 | components-overlays.md |
| Modal/Form | 表单弹窗 / 新增 / 编辑 | 弹窗内表单录入 | components-overlays.md |
| Drawer/Shell / Drawer/Overlay | 抽屉 / 侧滑 / Drawer | 右侧详情/编辑面板 | components-overlays.md |
| Filter Input / Select | 筛选 / 查询 / 下拉 / 输入 | 列表页顶部筛选区 | components-data-entry.md |
| Text Input / Input with Icon | 输入框 / 搜索框 | 表单输入、搜索 | components-data-entry.md |
| Form/Container / Form/Field | 表单 / Form / 字段 | 表单布局与字段编排 | components-data-entry.md |
| Select/Default | 选择器 / 下拉 / Select | 表单选择、枚举字段 | components-data-entry.md |
| DatePicker/Default | 日期选择 / DatePicker / 日历 | 截止日期、日期范围（简化） | components-data-entry.md |
| Switch/On / Switch/Off | 开关 / Switch / 启用 | 是否启用策略、布尔字段 | components-data-entry.md |
| Checkbox | 复选框 / 勾选 | 表格选择、筛选项 | components-data-entry.md |
| TextArea/Default | 多行文本 / TextArea / 备注 | 表单多行录入、原因说明 | components-data-entry.md |
| RichText/Editor | 富文本 / RichText / 编辑器 | 问题描述、指引、回答、正文编辑 | components-data-entry.md |
| List Item | 列表项 / 行 / active | 列表导航、左侧菜单、条目列表 | components-data-display.md |
| Data Table Header / Row / Cell | 表格 / 表头 / 行 / 单元格 | 数据表格展示与交互 | components-data-display.md |
| Data Table Header (Sortable) | 排序 / sort / 表头排序 | 表格可排序列 | components-data-display.md |
| Table Operation Icon | 行操作 / 更多 / 操作按钮 | 表格行内操作入口 | components-data-display.md |
| Pagination Bar / Pagination (Full) | 分页 / page / 翻页 | 表格/列表分页 | components-data-display.md |
| Tree/Container / Tree/Node | 树 / 大纲 / 层级 / 目录 | 章节/节点层级展示与编辑入口 | components-data-display.md |
| Drag/Handle | 拖拽 / 排序 / Drag&Drop | 树/列表拖拽排序句柄 | components-data-display.md |
| Descriptions/List | 描述列表 / 详情 / KV | 详情页字段展示 | components-data-display.md |
| Progress/Bar | 进度 / Progress | 进度展示（完成度、步骤进度） | components-data-display.md |
| Standard Card | 卡片 / 容器 | 概览卡片、区块容器 | components-data-display.md |
| State/* | 状态规范 / 选中态 / 展开 / 勾选 | 选中态、表格选择/展开等状态 | components-state.md |
| Avatar | 头像 / 用户 | 用户信息、列表头像 | components-identity.md |
| Badge | 徽章 / 标签 / Tag / 状态 | 状态标记、分类标记 | components-identity.md |
| Desktop Header | 顶部导航 / Header | 后台顶部栏 | components-navigation.md |
| Desktop Page / Large Desktop Page | 页面模板 / 1440 / 1920 | 管理后台/大屏基础画布 | components-navigation.md |
| DataViz/* | 大屏 / 看板 / 图表 / KPI | 大屏图表容器与交互层 | components-dataviz.md |

## 模板文件
- [components-actions.md](components-actions.md)
- [components-overlays.md](components-overlays.md)
- [components-data-entry.md](components-data-entry.md)
- [components-data-display.md](components-data-display.md)
- [components-state.md](components-state.md)
- [components-identity.md](components-identity.md)
- [components-navigation.md](components-navigation.md)
- [components-dataviz.md](components-dataviz.md)
