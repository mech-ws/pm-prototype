# 组件模板：弹框与抽屉

## 弹框组件（统一样式）

统一目标：
- 确认提示弹框与业务表单弹框使用同一套外壳（圆角/边框/分割线/按钮区/间距）
- 允许在“标题弱化 vs 标题强调”、“内容对齐策略”等细节上做变体

推荐尺寸：
- Confirm：360（高度默认 hug_content，需要固定时用 240）
- Form（示例：添加应用）：460（高度默认 hug_content）

主题轴（可选）：
```json
{
  "themes": {
    "modal_message": ["single", "multi"]
  }
}
```

### Modal/Shell（通用外壳）
结构约束：
- Header（标题区）+ Divider/Top
- Body（内容区，默认 hug_content）
- Divider/Actions + Actions（按钮区靠底）

组件模板：
```javascript
modalShell=I(parent, {
  type: "frame",
  name: "Modal/Shell",
  reusable: true,
  width: 360,
  height: "hug_content",
  layout: "vertical",
  gap: 0,
  padding: 16,
  fill: "#FFFFFF",
  cornerRadius: 12,
  stroke: { thickness: 1, fill: "#DCDFE6" }
})

modalHeader=I(modalShell, {
  type: "frame",
  name: "Header",
  width: "fill_container",
  height: 32,
  fill: "transparent",
  layout: "horizontal",
  alignItems: "center"
})

modalDividerTop=I(modalShell, {
  type: "rectangle",
  name: "Divider/Top",
  width: "fill_container",
  height: 1,
  fill: "#EBEEF5"
})

modalBody=I(modalShell, {
  type: "frame",
  name: "Body",
  width: "fill_container",
  height: "hug_content",
  layout: "vertical",
  gap: 16,
  justifyContent: "start",
  alignItems: "start",
  padding: [16, 0],
  fill: "transparent"
})

modalDividerActions=I(modalShell, {
  type: "rectangle",
  name: "Divider/Actions",
  width: "fill_container",
  height: 1,
  fill: "#EBEEF5"
})

modalActions=I(modalShell, {
  type: "frame",
  name: "Actions",
  width: "fill_container",
  height: 32,
  layout: "horizontal",
  gap: 12,
  justifyContent: "end",
  alignItems: "center",
  fill: "transparent"
})
```

### Modal/Confirm（基于 Shell）
结构约束：
- 标题弱化（提示语义），内容强调（主信息）
- 内容区默认 hug_content（单行居中 / 多行居左）

提示内容对齐规则（推荐）：
- 单行：居中显示（`modal_message = single`）
- 多行：居左并自动换行（`modal_message = multi`）

组件模板：
```javascript
confirmModal=I(parent, {
  type: "frame",
  name: "Modal/Confirm",
  reusable: true,
  width: 360,
  height: "hug_content",
  layout: "vertical",
  gap: 0,
  padding: 16,
  fill: "#FFFFFF",
  cornerRadius: 12,
  stroke: { thickness: 1, fill: "#DCDFE6" }
})

confirmHeader=I(confirmModal, {
  type: "frame",
  name: "Header",
  width: "fill_container",
  height: 32,
  fill: "transparent",
  layout: "horizontal",
  alignItems: "center"
})
confirmTitle=I(confirmHeader, {
  type: "text",
  content: "提示",
  fontSize: 13,
  fontWeight: 600,
  fill: "#909399",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"
})

confirmDividerTop=I(confirmModal, {
  type: "rectangle",
  name: "Divider/Top",
  width: "fill_container",
  height: 1,
  fill: "#EBEEF5"
})

confirmBody=I(confirmModal, {
  type: "frame",
  name: "Body",
  width: "fill_container",
  height: "hug_content",
  layout: "vertical",
  gap: 12,
  justifyContent: "start",
  alignItems: "start",
  padding: [16, 0],
  fill: "transparent"
})

confirmMessageSingle=I(confirmBody, {
  type: "text",
  theme: { modal_message: "single" },
  content: "开启监控，请确认！",
  width: "fill_container",
  fontSize: 14,
  fontWeight: 600,
  fill: "#303133",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif",
  lineHeight: 1.5,
  textGrowth: "fixed-width",
  textAlign: "center"
})

confirmMessageMulti=I(confirmBody, {
  type: "text",
  theme: { modal_message: "multi" },
  content: "开启监控，请确认！",
  fontSize: 14,
  fontWeight: 600,
  fill: "#303133",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif",
  lineHeight: 1.5,
  textGrowth: "fixed-width",
  width: "fill_container",
  textAlign: "left"
})

confirmDividerActions=I(confirmModal, {
  type: "rectangle",
  name: "Divider/Actions",
  width: "fill_container",
  height: 1,
  fill: "#EBEEF5"
})

confirmActions=I(confirmModal, {
  type: "frame",
  name: "Actions",
  width: "fill_container",
  height: 32,
  layout: "horizontal",
  gap: 12,
  justifyContent: "end",
  alignItems: "center",
  fill: "transparent"
})

confirmCancel=I(confirmActions, {
  type: "frame",
  name: "Action/Cancel",
  width: 80,
  height: 32,
  fill: "#FFFFFF",
  cornerRadius: 4,
  stroke: { thickness: 1, fill: "#DCDFE6" },
  justifyContent: "center",
  alignItems: "center"
})
confirmCancelText=I(confirmCancel, {
  type: "text",
  content: "取消",
  fontSize: 13,
  fontWeight: "normal",
  fill: "#303133",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"
})

confirmConfirm=I(confirmActions, {
  type: "frame",
  name: "Action/Confirm",
  width: 80,
  height: 32,
  fill: "#FFCB33",
  cornerRadius: 4,
  justifyContent: "center",
  alignItems: "center"
})
confirmConfirmText=I(confirmConfirm, {
  type: "text",
  content: "确认",
  fontSize: 13,
  fontWeight: "normal",
  fill: "#000000",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"
})
```

### Modal/Form（示例：添加应用）
结构约束：
- 标题强调（业务语义），表单为正文内容
- 必填用 `*` 标记，按钮区一致对齐与尺寸

组件模板：
```javascript
formModal=I(parent, {
  type: "frame",
  name: "Modal/Form",
  reusable: true,
  width: 460,
  height: "hug_content",
  layout: "vertical",
  gap: 0,
  padding: 16,
  fill: "#FFFFFF",
  cornerRadius: 12,
  stroke: { thickness: 1, fill: "#DCDFE6" }
})

formHeader=I(formModal, {
  type: "frame",
  name: "Header",
  width: "fill_container",
  height: 32,
  fill: "transparent",
  layout: "horizontal",
  alignItems: "center"
})
formTitle=I(formHeader, {
  type: "text",
  content: "添加应用",
  fontSize: 16,
  fontWeight: 600,
  fill: "#303133",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"
})

formDividerTop=I(formModal, {
  type: "rectangle",
  name: "Divider/Top",
  width: "fill_container",
  height: 1,
  fill: "#EBEEF5"
})

formBody=I(formModal, {
  type: "frame",
  name: "Body",
  width: "fill_container",
  height: "hug_content",
  layout: "vertical",
  gap: 16,
  justifyContent: "start",
  alignItems: "start",
  padding: [16, 0],
  fill: "transparent"
})

fieldName=I(formBody, {
  type: "frame",
  name: "Field/AppName",
  width: "fill_container",
  height: 32,
  layout: "horizontal",
  gap: 12,
  justifyContent: "start",
  alignItems: "center",
  fill: "transparent"
})
fieldNameLabel=I(fieldName, {
  type: "frame",
  name: "Label",
  width: 72,
  height: 32,
  layout: "horizontal",
  gap: 4,
  justifyContent: "end",
  alignItems: "center",
  fill: "transparent"
})
fieldNameRequired=I(fieldNameLabel, {
  type: "text",
  content: "*",
  fontSize: 12,
  fontWeight: 600,
  fill: "#F56C6C",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"
})
fieldNameText=I(fieldNameLabel, {
  type: "text",
  content: "应用名称",
  fontSize: 13,
  fontWeight: "normal",
  fill: "#606266",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"
})
fieldNameInput=I(fieldName, {
  type: "frame",
  name: "Input",
  width: "fill_container",
  height: 32,
  fill: "#FFFFFF",
  cornerRadius: 4,
  stroke: { thickness: 1, fill: "#DCDFE6" },
  padding: 10,
  alignItems: "center"
})
fieldNamePlaceholder=I(fieldNameInput, {
  type: "text",
  content: "请输入应用名称",
  fontSize: 13,
  fontWeight: "normal",
  fill: "#C0C4CC",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"
})

fieldUrl=I(formBody, {
  type: "frame",
  name: "Field/AppUrl",
  width: "fill_container",
  height: 32,
  layout: "horizontal",
  gap: 12,
  justifyContent: "start",
  alignItems: "center",
  fill: "transparent"
})
fieldUrlLabel=I(fieldUrl, {
  type: "frame",
  name: "Label",
  width: 72,
  height: 32,
  layout: "horizontal",
  gap: 4,
  justifyContent: "end",
  alignItems: "center",
  fill: "transparent"
})
fieldUrlRequired=I(fieldUrlLabel, {
  type: "text",
  content: "*",
  fontSize: 12,
  fontWeight: 600,
  fill: "#F56C6C",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"
})
fieldUrlText=I(fieldUrlLabel, {
  type: "text",
  content: "应用地址",
  fontSize: 13,
  fontWeight: "normal",
  fill: "#606266",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"
})
fieldUrlInput=I(fieldUrl, {
  type: "frame",
  name: "Input",
  width: "fill_container",
  height: 32,
  fill: "#FFFFFF",
  cornerRadius: 4,
  stroke: { thickness: 1, fill: "#DCDFE6" },
  padding: 10,
  alignItems: "center"
})
fieldUrlPlaceholder=I(fieldUrlInput, {
  type: "text",
  content: "请输入应用地址",
  fontSize: 13,
  fontWeight: "normal",
  fill: "#C0C4CC",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"
})

formDividerActions=I(formModal, {
  type: "rectangle",
  name: "Divider/Actions",
  width: "fill_container",
  height: 1,
  fill: "#EBEEF5"
})

formActions=I(formModal, {
  type: "frame",
  name: "Actions",
  width: "fill_container",
  height: 32,
  layout: "horizontal",
  gap: 12,
  justifyContent: "end",
  alignItems: "center",
  fill: "transparent"
})

formCancel=I(formActions, {
  type: "frame",
  name: "Action/Cancel",
  width: 80,
  height: 32,
  fill: "#FFFFFF",
  cornerRadius: 4,
  stroke: { thickness: 1, fill: "#DCDFE6" },
  justifyContent: "center",
  alignItems: "center"
})
formCancelText=I(formCancel, {
  type: "text",
  content: "取消",
  fontSize: 13,
  fontWeight: "normal",
  fill: "#303133",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"
})

formSubmit=I(formActions, {
  type: "frame",
  name: "Action/Submit",
  width: 80,
  height: 32,
  fill: "#FFCB33",
  cornerRadius: 4,
  justifyContent: "center",
  alignItems: "center"
})
formSubmitText=I(formSubmit, {
  type: "text",
  content: "提交",
  fontSize: 13,
  fontWeight: "normal",
  fill: "#000000",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"
})
```

---

## 抽屉组件（统一样式）

统一目标：
- 所有抽屉使用同一套外壳（背景/边框/阴影/标题区/关闭按钮/间距）
- 抽屉宽度不随意填写，必须按外层内容区域做“档位化比例”选型

### 宽度规范（相对外层内容区域）

定义：
- 外层内容区域宽度：`contentWidth`（主内容容器的实际宽度，不是画布/浏览器全宽）
- 抽屉宽度：`drawerWidth`

选型（3 档，按内容复杂度选择）：
- S（表单/详情较简单）：`drawerWidth = clamp(480, round(contentWidth * 0.35), 640)`
- M（默认）：`drawerWidth = clamp(640, round(contentWidth * 0.55), 860)`
- L（表格/配置项较多）：`drawerWidth = clamp(820, round(contentWidth * 0.70), 1040)`

落地规则（在 .pen 里无法计算比例时）：
- 直接使用档位的最小推荐值作为固定宽度：S=480 / M=720 / L=820
- 同一页面内的所有抽屉必须复用同一档位，避免出现“同页多尺寸”导致观感混乱

### Drawer/Overlay（遮罩 + 右侧抽屉容器）
```javascript
drawerOverlay=I(parent, {
  type: "frame",
  name: "Drawer/Overlay",
  reusable: true,
  enabled: true,
  width: "fill_container",
  height: "fill_container",
  fill: "#00000066",
  layout: "horizontal",
  justifyContent: "space_between"
})

drawerSpacer=I(drawerOverlay, {
  type: "frame",
  name: "Spacer",
  width: "fill_container",
  height: "fill_container",
  fill: "transparent"
})
```

### Drawer/Shell（通用外壳）

结构约束：
- Header（标题区，含右上角关闭按钮）
- Divider/Top（标题与内容分割线）
- Body（内容区，默认 vertical + fill_container / hug_content 按场景选择）
- Divider/Actions（内容与底部操作分割线）
- Footer（可选：底部按钮区；有操作按钮时必须固定在底部）

组件模板：
模板以 M 档演示（`width=720`）；S/L 按上面的档位规范替换。
```javascript
drawerShell=I(parent, {
  type: "frame",
  name: "Drawer/Shell",
  reusable: true,
  width: 720,
  height: "fill_container",
  layout: "vertical",
  gap: 0,
  padding: 16,
  fill: "#FFFFFF",
  stroke: { thickness: 1, fill: "#DCDFE6" },
  effect: {type: "shadow", shadowType: "outer", color: "#00000014", blur: 15, offset: {x: 0, y: 8}}
})

drawerHeader=I(drawerShell, {
  type: "frame",
  name: "Header",
  width: "fill_container",
  height: 40,
  layout: "horizontal",
  gap: 8,
  alignItems: "center",
  fill: "transparent"
})
drawerTitle=I(drawerHeader, {
  type: "text",
  content: "抽屉标题",
  fontSize: 16,
  fontWeight: 600,
  fill: "#303133",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"
})
drawerHeaderSpacer=I(drawerHeader, {
  type: "frame",
  name: "Spacer",
  width: "fill_container",
  height: 1,
  fill: "transparent"
})
drawerCloseBtn=I(drawerHeader, {
  type: "frame",
  name: "Close",
  width: 32,
  height: 32,
  alignItems: "center",
  justifyContent: "center",
  fill: "transparent"
})
drawerCloseIcon=I(drawerCloseBtn, {
  type: "icon_font",
  iconFontFamily: "Material Symbols Rounded",
  iconFontName: "close",
  width: 20,
  height: 20,
  fontSize: 20,
  fill: "#909399"
})

drawerDividerTop=I(drawerShell, {
  type: "rectangle",
  name: "Divider/Top",
  width: "fill_container",
  height: 1,
  fill: "#EBEEF5"
})

drawerBody=I(drawerShell, {
  type: "frame",
  name: "Body",
  width: "fill_container",
  height: "fill_container",
  layout: "vertical",
  gap: 16,
  padding: [16, 0],
  fill: "transparent"
})

drawerDividerActions=I(drawerShell, {
  type: "rectangle",
  name: "Divider/Actions",
  width: "fill_container",
  height: 1,
  fill: "#EBEEF5"
})

drawerFooter=I(drawerShell, {
  type: "frame",
  name: "Footer",
  width: "fill_container",
  height: 40,
  layout: "horizontal",
  justifyContent: "space_between",
  alignItems: "center",
  fill: "transparent"
})
drawerFooterHint=I(drawerFooter, {
  type: "text",
  content: "提示文案（可选）",
  fontSize: 12,
  fontWeight: 400,
  fill: "#909399",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif",
  lineHeight: 1.4
})
drawerFooterActions=I(drawerFooter, {
  type: "frame",
  name: "Actions",
  layout: "horizontal",
  gap: 8,
  alignItems: "center",
  fill: "transparent"
})
```

