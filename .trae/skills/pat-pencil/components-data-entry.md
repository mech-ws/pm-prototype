# 组件模板：数据录入

## 顶部筛选区组件

### Input (Filter Small)
```javascript
filterInput=I(parent, {
  type: "frame",
  name: "Input/FilterSmall",
  reusable: true,
  height: 32,
  width: 240,
  layout: "horizontal",
  padding: [0, 15],
  alignItems: "center",
  fill: "#FFFFFF",
  stroke: { thickness: 1, fill: "#DCDFE6" },
  cornerRadius: 0
})
filterInputText=I(filterInput, {
  type: "text",
  content: "请输入",
  fontSize: 13,
  fontWeight: 400,
  fill: "#C0C4CC",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"
})
```

### Select (Filter Small)
```javascript
filterSelect=I(parent, {
  type: "frame",
  name: "Select/FilterSmall",
  reusable: true,
  width: 128,
  height: 32,
  layout: "horizontal",
  padding: 10,
  justifyContent: "space_between",
  alignItems: "center",
  fill: "#FFFFFF",
  stroke: { thickness: 1, fill: "#DCDFE6" },
  cornerRadius: 0
})
filterSelectText=I(filterSelect, {
  type: "text",
  content: "请选择",
  fontSize: 13,
  fontWeight: 400,
  fill: "#606266",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"
})
filterSelectCaret=I(filterSelect, {
  type: "icon_font",
  iconFontFamily: "Material Symbols Rounded",
  iconFontName: "keyboard_arrow_down",
  fontSize: 20,
  width: 20,
  height: 20,
  fill: "#C0C4CC"
})
```

### Select (Filter)
```javascript
filterSelectNormal=I(parent, {
  type: "frame",
  name: "Select/Filter",
  reusable: true,
  width: 160,
  height: 32,
  layout: "horizontal",
  padding: 10,
  justifyContent: "space_between",
  alignItems: "center",
  fill: "#FFFFFF",
  stroke: { thickness: 1, fill: "#DCDFE6" },
  cornerRadius: 4
})
filterSelectNormalText=I(filterSelectNormal, {
  type: "text",
  content: "请选择",
  fontSize: 13,
  fontWeight: 400,
  fill: "#606266",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"
})
filterSelectNormalCaret=I(filterSelectNormal, {
  type: "icon_font",
  iconFontFamily: "Material Symbols Rounded",
  iconFontName: "keyboard_arrow_down",
  fontSize: 16,
  width: 16,
  height: 16,
  fill: "#C0C4CC"
})
```

---

## 输入框组件

### Text Input (32px)
```javascript
input=I(parent, {
  type: "frame",
  name: "Input/Default",
  reusable: true,
  width: "fill_container",
  height: 32,
  layout: "horizontal",
  padding: [0, 15],
  gap: 8,
  alignItems: "center",
  fill: "#FFFFFF",
  stroke: { thickness: 1, fill: "#DCDFE6" },
  cornerRadius: 4
})
inputPlaceholder=I(input, {
  type: "text",
  content: "请输入",
  fontSize: 13,
  fill: "#C0C4CC",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"
})
```

### Input with Icon (32px)
```javascript
inputWithIcon=I(parent, {
  type: "frame",
  name: "Input/WithIcon",
  reusable: true,
  width: "fill_container",
  height: 32,
  layout: "horizontal",
  padding: [0, 15],
  gap: 8,
  alignItems: "center",
  fill: "#FFFFFF",
  stroke: { thickness: 1, fill: "#DCDFE6" },
  cornerRadius: 4
})
inputIcon=I(inputWithIcon, {
  type: "icon_font",
  iconFontFamily: "Material Symbols Rounded",
  iconFontName: "search",
  fontSize: 16,
  width: 16,
  height: 16,
  fill: "#C0C4CC"
})
inputText=I(inputWithIcon, {
  type: "text",
  content: "搜索",
  fontSize: 13,
  fill: "#C0C4CC",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"
})
```

---

## 复选框组件

### Checkbox (16px, Unchecked)
```javascript
checkbox=I(parent, {
  type: "frame",
  name: "Checkbox/Unchecked",
  reusable: true,
  width: 16,
  height: 16,
  fill: "#FFFFFF",
  cornerRadius: 4,
  stroke: { thickness: 1, fill: "#C0C4CC" }
})
```

### Checkbox (16px, Checked)
```javascript
checkboxChecked=I(parent, {
  type: "frame",
  name: "Checkbox/Checked",
  reusable: true,
  width: 16,
  height: 16,
  fill: "#FFCB33",
  cornerRadius: 4,
  stroke: { thickness: 1, fill: "#FFCB33" },
  layout: "vertical",
  alignItems: "center",
  justifyContent: "center"
})
I(checkboxChecked, {
  type: "icon_font",
  iconFontFamily: "Material Symbols Rounded",
  iconFontName: "check",
  fontSize: 14,
  width: 14,
  height: 14,
  fill: "#000000"
})
```

---

## 多行文本与富文本

### TextArea (Default)
```javascript
textArea=I(parent, {
  type: "frame",
  name: "TextArea/Default",
  reusable: true,
  width: "fill_container",
  height: 120,
  layout: "vertical",
  padding: 12,
  gap: 8,
  fill: "#FFFFFF",
  stroke: { thickness: 1, fill: "#DCDFE6" },
  cornerRadius: 4
})
textAreaPlaceholder=I(textArea, {
  type: "text",
  content: "请输入",
  fontSize: 13,
  fill: "#C0C4CC",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"
})
```

### RichText Editor (Default)
```javascript
richTextEditor=I(parent, {
  type: "frame",
  name: "RichText/Editor",
  reusable: true,
  width: "fill_container",
  height: 240,
  layout: "vertical",
  gap: 0,
  fill: "#FFFFFF",
  stroke: { thickness: 1, fill: "#DCDFE6" },
  cornerRadius: 4
})

richTextToolbar=I(richTextEditor, {
  type: "frame",
  name: "RichText/Toolbar",
  width: "fill_container",
  height: 40,
  layout: "horizontal",
  gap: 8,
  padding: [0, 12],
  alignItems: "center",
  fill: "#F5F7FA",
  stroke: { align: "inside", thickness: 1, fill: "#EBEEF5" }
})

richTextToolbarBtn=I(richTextToolbar, {
  type: "frame",
  width: 28,
  height: 28,
  fill: "#FFFFFF",
  stroke: { thickness: 1, fill: "#DCDFE6" },
  cornerRadius: 4,
  layout: "vertical",
  alignItems: "center",
  justifyContent: "center"
})
I(richTextToolbarBtn, {
  type: "icon_font",
  iconFontFamily: "Material Symbols Rounded",
  iconFontName: "format_bold",
  fontSize: 16,
  width: 16,
  height: 16,
  fill: "#606266"
})

richTextBody=I(richTextEditor, {
  type: "frame",
  name: "RichText/Body",
  width: "fill_container",
  height: "fill_container",
  layout: "vertical",
  padding: 12,
  gap: 8,
  fill: "#FFFFFF"
})
richTextPlaceholder=I(richTextBody, {
  type: "text",
  content: "请输入内容…",
  fontSize: 13,
  fill: "#C0C4CC",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"
})
```

---

## 表单与控件（通用）

### Form/Container
```javascript
form=I(parent, {
  type: "frame",
  name: "Form/Container",
  reusable: true,
  width: "fill_container",
  layout: "vertical",
  gap: 16,
  fill: "transparent"
})
```

### Form/Field (Label + Control)
```javascript
formField=I(parent, {
  type: "frame",
  name: "Form/Field",
  reusable: true,
  width: "fill_container",
  layout: "vertical",
  gap: 6,
  fill: "transparent"
})
fieldLabel=I(formField, {
  type: "text",
  content: "字段名",
  fontSize: 13,
  fontWeight: 500,
  fill: "#303133",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"
})
fieldControl=I(formField, {
  type: "frame",
  name: "Form/ControlSlot",
  width: "fill_container",
  height: 32,
  fill: "#FFFFFF",
  stroke: { thickness: 1, fill: "#DCDFE6" },
  cornerRadius: 4
})
```

### Select (Default)
```javascript
select=I(parent, {
  type: "frame",
  name: "Select/Default",
  reusable: true,
  width: "fill_container",
  height: 32,
  layout: "horizontal",
  padding: [0, 12],
  justifyContent: "space_between",
  alignItems: "center",
  fill: "#FFFFFF",
  stroke: { thickness: 1, fill: "#DCDFE6" },
  cornerRadius: 4
})
selectText=I(select, {
  type: "text",
  content: "请选择",
  fontSize: 13,
  fontWeight: 400,
  fill: "#606266",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"
})
selectCaret=I(select, {
  type: "icon_font",
  iconFontFamily: "Material Symbols Rounded",
  iconFontName: "keyboard_arrow_down",
  fontSize: 18,
  width: 18,
  height: 18,
  fill: "#C0C4CC"
})
```

### DatePicker (Default)
```javascript
datePicker=I(parent, {
  type: "frame",
  name: "DatePicker/Default",
  reusable: true,
  width: "fill_container",
  height: 32,
  layout: "horizontal",
  padding: [0, 12],
  gap: 8,
  alignItems: "center",
  justifyContent: "space_between",
  fill: "#FFFFFF",
  stroke: { thickness: 1, fill: "#DCDFE6" },
  cornerRadius: 4
})
datePickerText=I(datePicker, {
  type: "text",
  content: "YYYY-MM-DD",
  fontSize: 13,
  fontWeight: 400,
  fill: "#606266",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"
})
datePickerIcon=I(datePicker, {
  type: "icon_font",
  iconFontFamily: "Material Symbols Rounded",
  iconFontName: "calendar_month",
  fontSize: 18,
  width: 18,
  height: 18,
  fill: "#C0C4CC"
})
```

### Switch (Off)
```javascript
switchOff=I(parent, {
  type: "frame",
  name: "Switch/Off",
  reusable: true,
  width: 44,
  height: 22,
  fill: "#DCDFE6",
  cornerRadius: 9999,
  layout: "horizontal",
  padding: 2,
  alignItems: "center",
  justifyContent: "flex_start"
})
I(switchOff, {
  type: "ellipse",
  width: 18,
  height: 18,
  fill: "#FFFFFF"
})
```

### Switch (On)
```javascript
switchOn=I(parent, {
  type: "frame",
  name: "Switch/On",
  reusable: true,
  width: 44,
  height: 22,
  fill: "#FFCB33",
  cornerRadius: 9999,
  layout: "horizontal",
  padding: 2,
  alignItems: "center",
  justifyContent: "flex_end"
})
I(switchOn, {
  type: "ellipse",
  width: 18,
  height: 18,
  fill: "#FFFFFF"
})
```

