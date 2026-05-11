# 组件模板：数据展示

## 列表组件

### List Item (Default)
```javascript
listItem=I(parent, {
  type: "frame",
  name: "List/Item",
  reusable: true,
  width: "fill_container",
  height: 60,
  fill: "transparent",
  layout: "vertical",
  gap: 4,
  padding: 12,
  justifyContent: "center"
})
listItemTitle=I(listItem, {
  type: "text",
  content: "标题",
  fill: "#303133",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif",
  fontSize: 14,
  fontWeight: "normal"
})
listItemSubTitle=I(listItem, {
  type: "text",
  content: "副标题",
  fill: "#909399",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif",
  fontSize: 12,
  fontWeight: "normal"
})
```

### List Item (Active)
```javascript
listItemActive=I(parent, {
  type: "frame",
  name: "List/ItemActive",
  reusable: true,
  width: "fill_container",
  height: 60,
  layout: "horizontal",
  gap: 0,
  fill: "transparent",
  alignItems: "center"
})
listItemActiveIndicator=I(listItemActive, {
  type: "frame",
  width: 3,
  height: 60,
  fill: "#FFCB33"
})
listItemActiveContent=I(listItemActive, {
  type: "frame",
  width: "fill_container",
  height: "fill_container",
  fill: "transparent",
  layout: "vertical",
  gap: 4,
  padding: 12,
  justifyContent: "center"
})
listItemActiveTitle=I(listItemActiveContent, {
  type: "text",
  content: "标题",
  fill: "#303133",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif",
  fontSize: 14,
  fontWeight: "600"
})
listItemActiveSubTitle=I(listItemActiveContent, {
  type: "text",
  content: "副标题",
  fill: "#909399",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif",
  fontSize: 12,
  fontWeight: "normal"
})
```

---

## 树组件（层级大纲）

### Tree/Container
```javascript
tree=I(parent, {
  type: "frame",
  name: "Tree/Container",
  reusable: true,
  width: "fill_container",
  layout: "vertical",
  gap: 6,
  fill: "transparent"
})
```

### Tree/Node (Collapsed)
```javascript
treeNode=I(parent, {
  type: "frame",
  name: "Tree/Node",
  reusable: true,
  width: "fill_container",
  height: 40,
  layout: "horizontal",
  gap: 8,
  padding: [0, 12],
  alignItems: "center",
  fill: "#FFFFFF",
  stroke: { align: "inside", thickness: 1, fill: "#EBEEF5" },
  cornerRadius: 6
})
treeNodeChevron=I(treeNode, {
  type: "icon_font",
  iconFontFamily: "Material Symbols Rounded",
  iconFontName: "chevron_right",
  fontSize: 18,
  width: 18,
  height: 18,
  fill: "#909399"
})
treeNodeTitle=I(treeNode, {
  type: "text",
  content: "节点标题",
  fontSize: 14,
  fontWeight: 400,
  fill: "#303133",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"
})
```

### Tree/Node (Expanded)
```javascript
treeNodeExpanded=I(parent, {
  type: "frame",
  name: "Tree/NodeExpanded",
  reusable: true,
  width: "fill_container",
  height: 40,
  layout: "horizontal",
  gap: 8,
  padding: [0, 12],
  alignItems: "center",
  fill: "#FFFFFF",
  stroke: { align: "inside", thickness: 1, fill: "#EBEEF5" },
  cornerRadius: 6
})
treeNodeExpandedChevron=I(treeNodeExpanded, {
  type: "icon_font",
  iconFontFamily: "Material Symbols Rounded",
  iconFontName: "expand_more",
  fontSize: 18,
  width: 18,
  height: 18,
  fill: "#909399"
})
treeNodeExpandedTitle=I(treeNodeExpanded, {
  type: "text",
  content: "节点标题",
  fontSize: 14,
  fontWeight: 400,
  fill: "#303133",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"
})
```

### Drag/Handle
```javascript
dragHandle=I(parent, {
  type: "frame",
  name: "Drag/Handle",
  reusable: true,
  width: 20,
  height: 20,
  layout: "vertical",
  alignItems: "center",
  justifyContent: "center",
  fill: "transparent",
  cornerRadius: 4
})
I(dragHandle, {
  type: "icon_font",
  iconFontFamily: "Material Symbols Rounded",
  iconFontName: "drag_indicator",
  fontSize: 18,
  width: 18,
  height: 18,
  fill: "#C0C4CC"
})
```

---

## 表格组件

### Data Table Header
```javascript
tableHeader=I(parent, {
  type: "frame",
  name: "Table/Header",
  reusable: true,
  width: "fill_container",
  height: 51,
  layout: "horizontal",
  padding: [10, 0],
  alignItems: "center",
  fill: "#EBEDF3",
  stroke: { align: "inside", thickness: 1, fill: "#EBEEF5" }
})
headerText=I(tableHeader, {
  type: "text",
  content: "列名",
  fontSize: 14,
  fontWeight: 700,
  fill: "#606266",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"
})
```

### Data Table Header (Sortable)
```javascript
tableHeaderSort=I(parent, {
  type: "frame",
  name: "Table/HeaderSort",
  reusable: true,
  width: "fill_container",
  height: 51,
  layout: "horizontal",
  padding: [10, 0],
  alignItems: "center",
  gap: 4,
  fill: "#EBEDF3",
  stroke: { align: "inside", thickness: 1, fill: "#EBEEF5" }
})
headerSortText=I(tableHeaderSort, {
  type: "text",
  content: "可排序列名",
  fontSize: 14,
  fontWeight: 700,
  fill: "#606266",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"
})
headerSortIcon=I(tableHeaderSort, {
  type: "icon_font",
  iconFontFamily: "Material Symbols Rounded",
  iconFontName: "sort",
  fontSize: 18,
  width: 18,
  height: 18,
  fill: "#606266"
})
```
激活态（默认排序列）：将 `headerSortIcon.fill` 设为 `#303133`。

### Data Table Row (Odd)
```javascript
tableRow=I(parent, {
  type: "frame",
  name: "Table/Row",
  reusable: true,
  width: "fill_container",
  height: 44,
  layout: "horizontal",
  padding: [10, 0],
  alignItems: "center",
  fill: "#FFFFFF",
  stroke: { align: "inside", thickness: 1, fill: "#EBEEF5" }
})
rowText=I(tableRow, {
  type: "text",
  content: "内容",
  fontSize: 14,
  fontWeight: 400,
  fill: "#606266",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"
})
```

### Data Table Row (Even)
```javascript
tableRowEven=I(parent, {
  type: "frame",
  name: "Table/RowEven",
  reusable: true,
  width: "fill_container",
  height: 44,
  layout: "horizontal",
  padding: [10, 0],
  alignItems: "center",
  fill: "#F8F8FB",
  stroke: { align: "inside", thickness: 1, fill: "#EBEEF5" }
})
rowTextEven=I(tableRowEven, {
  type: "text",
  content: "内容",
  fontSize: 14,
  fontWeight: 400,
  fill: "#606266",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"
})
```

### Data Table Cell (Default)
```javascript
tableCell=I(parent, {
  type: "frame",
  name: "Table/Cell",
  reusable: true,
  width: 160,
  height: 44,
  layout: "horizontal",
  padding: [0, 16],
  alignItems: "center",
  fill: "transparent"
})
tableCellText=I(tableCell, {
  type: "text",
  content: "内容",
  fontSize: 14,
  fontWeight: 400,
  fill: "#606266",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"
})
```

### Data Table Cell (Center)
```javascript
tableCellCenter=I(parent, {
  type: "frame",
  name: "Table/CellCenter",
  reusable: true,
  width: 120,
  height: 44,
  layout: "horizontal",
  padding: [0, 16],
  alignItems: "center",
  justifyContent: "center",
  fill: "transparent"
})
tableCellCenterText=I(tableCellCenter, {
  type: "text",
  content: "内容",
  fontSize: 14,
  fontWeight: 400,
  fill: "#606266",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"
})
```

### Data Table Cell (Serial No.)
```javascript
tableSerialCell=I(parent, {
  type: "frame",
  name: "Table/SerialCell",
  reusable: true,
  width: 56,
  height: 44,
  layout: "horizontal",
  alignItems: "center",
  justifyContent: "center",
  fill: "transparent"
})
tableSerialText=I(tableSerialCell, {
  type: "text",
  content: "1",
  fontSize: 14,
  fontWeight: 400,
  fill: "#606266",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"
})
```

### Data Table Cell Content (Label Tags)
```javascript
tableLabelList=I(parent, {
  type: "frame",
  name: "Table/LabelList",
  reusable: true,
  layout: "horizontal",
  gap: 4,
  alignItems: "center",
  fill: "transparent"
})

tableLabelTag=I(tableLabelList, {
  type: "frame",
  name: "Table/LabelTag",
  reusable: true,
  height: 22,
  layout: "horizontal",
  padding: [2, 8],
  alignItems: "center",
  justifyContent: "center",
  fill: "#F5F7FA",
  stroke: { thickness: 1, fill: "#E4E7ED" },
  cornerRadius: 4
})
tableLabelTagText=I(tableLabelTag, {
  type: "text",
  content: "手机号",
  fontSize: 12,
  fontWeight: 400,
  fill: "#606266",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"
})
```

### Data Table Operation Cell
```javascript
tableOpCell=I(parent, {
  type: "frame",
  name: "Table/OpCell",
  reusable: true,
  width: 64,
  height: 44,
  layout: "horizontal",
  alignItems: "center",
  justifyContent: "center",
  fill: "transparent"
})
```

### Table Operation Icon
```javascript
tableOpIcon=I(parent, {
  type: "frame",
  name: "Table/OpIcon",
  reusable: true,
  width: 18,
  height: 22,
  layout: "vertical",
  alignItems: "center",
  justifyContent: "center",
  fill: "transparent",
  cornerRadius: 4
})
tableOpIconGlyph=I(tableOpIcon, {
  type: "icon_font",
  iconFontFamily: "Material Symbols Rounded",
  iconFontName: "more_horiz",
  fontSize: 16,
  width: 16,
  height: 16,
  fill: "#606266"
})
```

---

## 分页组件

### Pagination Bar
```javascript
paginationBar=I(parent, {
  type: "frame",
  name: "Pagination/Bar",
  reusable: true,
  width: "fill_container",
  height: 56,
  layout: "horizontal",
  padding: [0, 16],
  alignItems: "center",
  justifyContent: "flex_end",
  fill: "transparent"
})
```

### Pagination (Full)
```javascript
pagination=I(parent, {
  type: "frame",
  name: "Pagination",
  reusable: true,
  layout: "horizontal",
  gap: 16,
  alignItems: "center"
})

// Total Count
paginationTotal=I(pagination, {
  type: "text",
  content: "共 400 条",
  fontSize: 13,
  fontWeight: 400,
  fill: "#606266",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"
})

// Sizes Select
paginationSizes=I(pagination, {
  type: "frame",
  width: 100,
  height: 28,
  layout: "horizontal",
  padding: [0, 8],
  alignItems: "center",
  justifyContent: "space_between",
  fill: "#FFFFFF",
  stroke: { thickness: 1, fill: "#DCDFE6" },
  cornerRadius: 4
})
paginationSizesText=I(paginationSizes, {
  type: "text",
  content: "10条/页",
  fontSize: 13,
  fill: "#606266",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"
})
paginationSizesIcon=I(paginationSizes, {
  type: "icon_font",
  iconFontFamily: "Material Symbols Rounded",
  iconFontName: "expand_more",
  fontSize: 16,
  width: 16,
  height: 16,
  fill: "#C0C4CC"
})

// Pager Container
paginationPager=I(pagination, {
  type: "frame",
  layout: "horizontal",
  gap: 8,
  alignItems: "center"
})

// Prev Button
pageArrow=I(paginationPager, {
  type: "frame",
  width: 28,
  height: 28,
  alignItems: "center",
  justifyContent: "center",
  fill: "#FFFFFF",
  cornerRadius: 2
})
pageArrowIcon=I(pageArrow, {
  type: "icon_font",
  iconFontFamily: "Material Symbols Rounded",
  iconFontName: "chevron_left",
  fontSize: 20,
  width: 20,
  height: 20,
  fill: "#606266"
})

// Page Number (Active)
pageItemActive=I(paginationPager, {
  type: "frame",
  width: 28,
  height: 28,
  alignItems: "center",
  justifyContent: "center",
  fill: "#FFCB33",
  cornerRadius: 2
})
pageTextActive=I(pageItemActive, {
  type: "text",
  content: "1",
  fill: "#000000",
  fontSize: 13,
  fontWeight: 400,
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"
})

// Page Number (Default)
pageItem=I(paginationPager, {
  type: "frame",
  width: 28,
  height: 28,
  alignItems: "center",
  justifyContent: "center",
  fill: "#FFFFFF",
  cornerRadius: 2
})
pageText=I(pageItem, {
  type: "text",
  content: "2",
  fill: "#606266",
  fontSize: 13,
  fontWeight: 400,
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"
})

// Next Button
pageArrowRight=I(paginationPager, {
  type: "frame",
  width: 28,
  height: 28,
  alignItems: "center",
  justifyContent: "center",
  fill: "#FFFFFF",
  cornerRadius: 2
})
pageArrowRightIcon=I(pageArrowRight, {
  type: "icon_font",
  iconFontFamily: "Material Symbols Rounded",
  iconFontName: "chevron_right",
  fontSize: 20,
  width: 20,
  height: 20,
  fill: "#606266"
})

// Jumper
paginationJumper=I(pagination, {
  type: "frame",
  layout: "horizontal",
  gap: 8,
  alignItems: "center"
})
paginationJumperText=I(paginationJumper, {
  type: "text",
  content: "前往",
  fontSize: 13,
  fill: "#606266",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"
})
paginationJumperInput=I(paginationJumper, {
  type: "frame",
  width: 48,
  height: 28,
  alignItems: "center",
  justifyContent: "center",
  fill: "#FFFFFF",
  stroke: { thickness: 1, fill: "#DCDFE6" },
  cornerRadius: 4
})
paginationJumperInputText=I(paginationJumperInput, {
  type: "text",
  content: "1",
  fontSize: 13,
  fill: "#606266",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"
})
paginationJumperTextEnd=I(paginationJumper, {
  type: "text",
  content: "页",
  fontSize: 13,
  fill: "#606266",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"
})
```

---

## 卡片组件

### Standard Card
```javascript
card=I(parent, {
  type: "frame",
  name: "Card",
  reusable: true,
  width: "fill_container",
  layout: "vertical",
  padding: 16,
  gap: 12,
  fill: "#FFFFFF",
  stroke: { thickness: 1, fill: "#DCDFE6" },
  cornerRadius: 12,
  effect: {type: "shadow", shadowType: "outer", color: "#0000000A", blur: 4, offset: {x: 0, y: 2}}
})
cardTitle=I(card, {
  type: "text",
  name: "CardTitle",
  content: "Card Title",
  fontSize: 18,
  fontWeight: 600,
  fill: "#303133",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"
})
cardContent=I(card, {
  type: "text",
  name: "CardContent",
  content: "Card content goes here...",
  fontSize: 14,
  fill: "#606266",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif",
  lineHeight: 1.5
})
```

---

## 详情与进度

### Descriptions/List
```javascript
descriptions=I(parent, {
  type: "frame",
  name: "Descriptions/List",
  reusable: true,
  width: "fill_container",
  layout: "vertical",
  gap: 10,
  fill: "transparent"
})
descRow=I(descriptions, {
  type: "frame",
  name: "Descriptions/Row",
  width: "fill_container",
  height: 24,
  layout: "horizontal",
  gap: 12,
  alignItems: "center",
  fill: "transparent"
})
descLabel=I(descRow, {
  type: "text",
  content: "字段",
  fontSize: 13,
  fontWeight: 500,
  fill: "#909399",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"
})
descValue=I(descRow, {
  type: "text",
  content: "值",
  fontSize: 13,
  fontWeight: 400,
  fill: "#303133",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"
})
```

### Progress/Bar
```javascript
progress=I(parent, {
  type: "frame",
  name: "Progress/Bar",
  reusable: true,
  width: "fill_container",
  height: 8,
  fill: "#EBEEF5",
  cornerRadius: 9999
})
I(progress, {
  type: "frame",
  name: "Progress/Fill",
  width: "60%",
  height: "fill_container",
  fill: "#FFCB33",
  cornerRadius: 9999
})
```

