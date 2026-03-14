# 组件模板：按钮

## 按钮组件

### Primary Button (32px)
```javascript
primaryBtn=I(parent, {
  type: "frame",
  name: "Button/Primary",
  reusable: true,
  height: 32,
  layout: "horizontal",
  padding: [8, 14],
  gap: 8,
  alignItems: "center",
  justifyContent: "center",
  fill: "#FFCB33",
  cornerRadius: 4
})
primaryBtnText=I(primaryBtn, {
  type: "text",
  content: "按钮",
  fontSize: 13,
  fontWeight: 500,
  fill: "#000000",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"
})
```

### Secondary Button (32px)
```javascript
secondaryBtn=I(parent, {
  type: "frame",
  name: "Button/Secondary",
  reusable: true,
  height: 32,
  layout: "horizontal",
  padding: [8, 14],
  gap: 8,
  alignItems: "center",
  justifyContent: "center",
  fill: "#FFFFFF",
  stroke: { thickness: 1, fill: "#DCDFE6" },
  cornerRadius: 4
})
secondaryBtnText=I(secondaryBtn, {
  type: "text",
  content: "按钮",
  fontSize: 13,
  fontWeight: 500,
  fill: "#606266",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"
})
```

### Ghost Button (32px)
```javascript
ghostBtn=I(parent, {
  type: "frame",
  name: "Button/Ghost",
  reusable: true,
  height: 32,
  layout: "horizontal",
  padding: [8, 14],
  gap: 8,
  alignItems: "center",
  justifyContent: "center",
  fill: "#FFFFFF",
  stroke: { thickness: 1, fill: "#DCDFE6" },
  cornerRadius: 4
})
ghostBtnText=I(ghostBtn, {
  type: "text",
  content: "取消",
  fontSize: 13,
  fontWeight: 500,
  fill: "#606266",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"
})
```

### Ghost Button (Hover)
```javascript
ghostBtnHover=I(parent, {
  type: "frame",
  name: "Button/GhostHover",
  reusable: true,
  height: 32,
  layout: "horizontal",
  padding: [8, 14],
  gap: 8,
  alignItems: "center",
  justifyContent: "center",
  fill: "#F7CA62",
  stroke: { thickness: 1, fill: "#F7CA62" },
  cornerRadius: 4
})
ghostBtnHoverText=I(ghostBtnHover, {
  type: "text",
  content: "取消",
  fontSize: 13,
  fontWeight: 500,
  fill: "#000000",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"
})
```

### Destructive Button (32px)
```javascript
destructiveBtn=I(parent, {
  type: "frame",
  name: "Button/Destructive",
  reusable: true,
  height: 32,
  layout: "horizontal",
  padding: [8, 14],
  gap: 8,
  alignItems: "center",
  justifyContent: "center",
  fill: "#606266",
  cornerRadius: 4
})
destructiveBtnText=I(destructiveBtn, {
  type: "text",
  content: "删除",
  fontSize: 13,
  fontWeight: 500,
  fill: "#FFFFFF",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"
})
```

### Destructive Outline Button (32px)
```javascript
destructiveOutlineBtn=I(parent, {
  type: "frame",
  name: "Button/DestructiveOutline",
  reusable: true,
  height: 32,
  layout: "horizontal",
  padding: [8, 14],
  gap: 8,
  alignItems: "center",
  justifyContent: "center",
  fill: "#FFFFFF",
  stroke: { thickness: 1, fill: "#606266" },
  cornerRadius: 4
})
destructiveOutlineBtnText=I(destructiveOutlineBtn, {
  type: "text",
  content: "删除",
  fontSize: 13,
  fontWeight: 500,
  fill: "#606266",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"
})
```

