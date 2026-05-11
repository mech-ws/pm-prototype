# 组件模板：状态规范

## 状态规范

### 默认选中状态 (Selection)
使用主题色作为选中状态的标识。列表项选中态使用左侧主题色竖线（见 List/ItemActive）。

```javascript
// 下划线选中标识（适用于页签/切换类）
selectedItem=I(parent, {
  type: "frame",
  fill: "transparent",
  layout: "vertical",
  width: "fit_content"
})
selectedItemContent=I(selectedItem, {
  type: "frame",
  width: "fill_container",
  height: "fit_content",
  fill: "transparent",
  padding: [10, 16],
  alignItems: "center"
})
selectedItemUnderline=I(selectedItem, {
  type: "rectangle",
  width: "fill_container",
  height: 2,
  fill: "#FFCB33" // 使用 Primary Color
})
```

### Data Table Cell (Select)
```javascript
tableSelectCell=I(parent, {
  type: "frame",
  name: "Table/SelectCell",
  reusable: true,
  width: 44,
  height: 44,
  layout: "vertical",
  alignItems: "center",
  justifyContent: "center",
  fill: "transparent"
})
tableSelectBox=I(tableSelectCell, {
  type: "frame",
  width: 14,
  height: 14,
  fill: "#FFFFFF",
  stroke: { thickness: 1, fill: "#DCDFE6" },
  cornerRadius: 2
})
```

### Data Table Cell (Select Checked)
```javascript
tableSelectCellChecked=I(parent, {
  type: "frame",
  name: "Table/SelectCellChecked",
  reusable: true,
  width: 44,
  height: 44,
  layout: "vertical",
  alignItems: "center",
  justifyContent: "center",
  fill: "transparent"
})
tableSelectBoxChecked=I(tableSelectCellChecked, {
  type: "frame",
  width: 14,
  height: 14,
  fill: "#FFCB33",
  stroke: { thickness: 1, fill: "#FFCB33" },
  cornerRadius: 2,
  layout: "vertical",
  alignItems: "center",
  justifyContent: "center"
})
tableSelectCheckGlyph=I(tableSelectBoxChecked, {
  type: "icon_font",
  iconFontFamily: "Material Symbols Rounded",
  iconFontName: "check",
  fontSize: 12,
  width: 12,
  height: 12,
  fill: "#000000"
})
```

### Data Table Cell (Expand Collapsed)
```javascript
tableExpandCell=I(parent, {
  type: "frame",
  name: "Table/ExpandCell",
  reusable: true,
  width: 44,
  height: 44,
  layout: "vertical",
  alignItems: "center",
  justifyContent: "center",
  fill: "transparent"
})
tableExpandIcon=I(tableExpandCell, {
  type: "icon_font",
  iconFontFamily: "Material Symbols Rounded",
  iconFontName: "chevron_right",
  fontSize: 18,
  width: 18,
  height: 18,
  fill: "#909399"
})
```

### Data Table Cell (Expand Expanded)
```javascript
tableExpandCellExpanded=I(parent, {
  type: "frame",
  name: "Table/ExpandCellExpanded",
  reusable: true,
  width: 44,
  height: 44,
  layout: "vertical",
  alignItems: "center",
  justifyContent: "center",
  fill: "transparent"
})
tableExpandIconExpanded=I(tableExpandCellExpanded, {
  type: "icon_font",
  iconFontFamily: "Material Symbols Rounded",
  iconFontName: "expand_more",
  fontSize: 18,
  width: 18,
  height: 18,
  fill: "#909399"
})
```

### Data Table Variant (No Expand, No Select)
```javascript
tableA=I(parent, {type: "frame", name: "Table/VariantA", reusable: true, width: "fill_container", layout: "vertical"})
tableAHeader=I(tableA, {type: "ref", ref: "tableHeader"})
tableARow=I(tableA, {type: "ref", ref: "tableRow"})
cellA1=I(tableAHeader, {type: "ref", ref: "tableCell", width: 160})
U(cellA1, {name: "TableA/HeaderCell1"})
cellA1Text=I(cellA1, {type: "text", content: "列名", fontSize: 14, fontWeight: 700, fill: "#606266", fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"})
cellA2=I(tableARow, {type: "ref", ref: "tableCell", width: 160})
U(cellA2, {name: "TableA/Cell1"})
cellA2Text=I(cellA2, {type: "text", content: "内容", fontSize: 14, fontWeight: 400, fill: "#606266", fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"})
```

### Data Table Variant (No Expand, With Select)
```javascript
tableB=I(parent, {type: "frame", name: "Table/VariantB", reusable: true, width: "fill_container", layout: "vertical"})
tableBHeader=I(tableB, {type: "ref", ref: "tableHeader"})
tableBRow=I(tableB, {type: "ref", ref: "tableRow"})
headerSelect=I(tableBHeader, {type: "ref", ref: "tableSelectCell"})
U(headerSelect, {name: "TableB/HeaderSelect"})
rowSelect=I(tableBRow, {type: "ref", ref: "tableSelectCell"})
U(rowSelect, {name: "TableB/RowSelect"})
headerB1=I(tableBHeader, {type: "ref", ref: "tableCell", width: 160})
U(headerB1, {name: "TableB/HeaderCell1"})
headerB1Text=I(headerB1, {type: "text", content: "列名", fontSize: 14, fontWeight: 700, fill: "#606266", fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"})
rowB1=I(tableBRow, {type: "ref", ref: "tableCell", width: 160})
U(rowB1, {name: "TableB/Cell1"})
rowB1Text=I(rowB1, {type: "text", content: "内容", fontSize: 14, fontWeight: 400, fill: "#606266", fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"})
```

### Data Table Variant (With Expand, No Select)
```javascript
tableC=I(parent, {type: "frame", name: "Table/VariantC", reusable: true, width: "fill_container", layout: "vertical"})
tableCHeader=I(tableC, {type: "ref", ref: "tableHeader"})
tableCRow=I(tableC, {type: "ref", ref: "tableRow"})
headerExpand=I(tableCHeader, {type: "ref", ref: "tableExpandCell"})
U(headerExpand, {name: "TableC/HeaderExpand"})
rowExpand=I(tableCRow, {type: "ref", ref: "tableExpandCell"})
U(rowExpand, {name: "TableC/RowExpand"})
headerC1=I(tableCHeader, {type: "ref", ref: "tableCell", width: 160})
U(headerC1, {name: "TableC/HeaderCell1"})
headerC1Text=I(headerC1, {type: "text", content: "列名", fontSize: 14, fontWeight: 700, fill: "#606266", fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"})
rowC1=I(tableCRow, {type: "ref", ref: "tableCell", width: 160})
U(rowC1, {name: "TableC/Cell1"})
rowC1Text=I(rowC1, {type: "text", content: "内容", fontSize: 14, fontWeight: 400, fill: "#606266", fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"})
```

### Data Table Variant (With Expand, With Select)
```javascript
tableD=I(parent, {type: "frame", name: "Table/VariantD", reusable: true, width: "fill_container", layout: "vertical"})
tableDHeader=I(tableD, {type: "ref", ref: "tableHeader"})
tableDRow=I(tableD, {type: "ref", ref: "tableRow"})
headerExpandD=I(tableDHeader, {type: "ref", ref: "tableExpandCell"})
U(headerExpandD, {name: "TableD/HeaderExpand"})
headerSelectD=I(tableDHeader, {type: "ref", ref: "tableSelectCell"})
U(headerSelectD, {name: "TableD/HeaderSelect"})
rowExpandD=I(tableDRow, {type: "ref", ref: "tableExpandCell"})
U(rowExpandD, {name: "TableD/RowExpand"})
rowSelectD=I(tableDRow, {type: "ref", ref: "tableSelectCell"})
U(rowSelectD, {name: "TableD/RowSelect"})
headerD1=I(tableDHeader, {type: "ref", ref: "tableCell", width: 160})
U(headerD1, {name: "TableD/HeaderCell1"})
headerD1Text=I(headerD1, {type: "text", content: "列名", fontSize: 14, fontWeight: 700, fill: "#606266", fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"})
rowD1=I(tableDRow, {type: "ref", ref: "tableCell", width: 160})
U(rowD1, {name: "TableD/Cell1"})
rowD1Text=I(rowD1, {type: "text", content: "内容", fontSize: 14, fontWeight: 400, fill: "#606266", fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"})
```

