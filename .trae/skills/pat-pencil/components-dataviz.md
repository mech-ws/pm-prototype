# 数据可视化（大屏）组件模板

用于管理后台/可视化大屏的图表容器、KPI、图例与交互状态层（参考线/轴/十字线/Tooltip）。本文件只描述 Pencil 设计组件模板，不涉及前端代码生成。

## 快速检索
- 直接搜索组件 ID：`DataViz/Screen` `DataViz/ChartCard` `DataViz/KPI` `DataViz/Grid` `DataViz/Axes` `DataViz/Tooltip`
- 搜索关键词：大屏 / KPI / 图表卡 / 图例 / 网格 / 坐标轴 / 十字线 / tooltip

## 索引
| 组件 | 关键词 | 用途 |
|---|---|---|
| DataViz/Screen | 大屏 / 1920 / dark | 大屏画布 |
| DataViz/ChartCard | 图表卡 / 口径 / 图例 | 图表容器（标题/单位/图表区/图例） |
| DataViz/LegendItem | 图例 / legend | 图例项（色块+名称） |
| DataViz/KPI | KPI / 指标卡 / trend | 指标卡（含迷你趋势占位） |
| DataViz/Grid | 网格 / 参考线 | 图表背景参考线层 |
| DataViz/Axes | 坐标轴 / axis / 刻度 | 轴与刻度文案层 |
| DataViz/Crosshair | 十字线 / crosshair | Hover 高亮辅助层（状态层） |
| DataViz/Tooltip | tooltip / 提示框 | Hover 提示框（状态层） |
| DataViz/Marker | 标注点 / 异常点 | 关键点/异常点标注 |

---

## DataViz/Screen (1920 Dark)
```javascript
screen=I(document, {
  type: "frame",
  name: "DataViz/Screen",
  reusable: true,
  width: 1920,
  height: 1080,
  fill: "#09090B",
  layout: "vertical",
  padding: 32,
  gap: 24
})
```

## DataViz/Chart Card（大屏图表容器）
```javascript
chartCard=I(parent, {
  type: "frame",
  name: "DataViz/ChartCard",
  reusable: true,
  width: 560,
  height: 360,
  layout: "vertical",
  padding: 16,
  gap: 12,
  fill: "#18181B",
  stroke: { thickness: 1, fill: "#27272A" },
  cornerRadius: 12
})

chartHeader=I(chartCard, {
  type: "frame",
  name: "DataViz/ChartHeader",
  width: "fill_container",
  height: 48,
  layout: "horizontal",
  alignItems: "center",
  justifyContent: "space_between",
  gap: 12
})

chartTitle=I(chartHeader, {
  type: "text",
  content: "图表标题",
  fontSize: 16,
  fontWeight: 600,
  fill: "#FAFAFA",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"
})

chartMeta=I(chartHeader, {
  type: "text",
  content: "单位：次｜近 24h",
  fontSize: 12,
  fontWeight: 400,
  fill: "#A1A1AA",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"
})

chartBody=I(chartCard, {
  type: "frame",
  name: "DataViz/ChartBody",
  width: "fill_container",
  height: "fill_container",
  layout: "vertical",
  gap: 8,
  padding: 0
})

chartCanvas=I(chartBody, {
  type: "frame",
  name: "DataViz/Canvas",
  width: "fill_container",
  height: "fill_container",
  fill: "#18181B",
  stroke: { thickness: 1, fill: "#27272A" },
  cornerRadius: 8
})

chartLegend=I(chartBody, {
  type: "frame",
  name: "DataViz/Legend",
  width: "fill_container",
  height: 24,
  layout: "horizontal",
  gap: 12,
  alignItems: "center"
})
```

## DataViz/Legend（图例项）
```javascript
legendItem=I(parent, {
  type: "frame",
  name: "DataViz/LegendItem",
  reusable: true,
  height: 20,
  layout: "horizontal",
  gap: 8,
  alignItems: "center"
})

legendSwatch=I(legendItem, {
  type: "rectangle",
  width: 10,
  height: 10,
  fill: "#1677FF",
  cornerRadius: 2
})

legendLabel=I(legendItem, {
  type: "text",
  content: "系列 A",
  fontSize: 12,
  fontWeight: 400,
  fill: "#A1A1AA",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"
})
```

## DataViz/KPI Card（指标卡 + 迷你趋势占位）
```javascript
kpiCard=I(parent, {
  type: "frame",
  name: "DataViz/KPI",
  reusable: true,
  width: 360,
  height: 140,
  layout: "vertical",
  padding: 16,
  gap: 10,
  fill: "#18181B",
  stroke: { thickness: 1, fill: "#27272A" },
  cornerRadius: 12
})

kpiTop=I(kpiCard, {
  type: "frame",
  width: "fill_container",
  height: 52,
  layout: "horizontal",
  justifyContent: "space_between",
  alignItems: "center"
})

kpiLabel=I(kpiTop, {
  type: "text",
  content: "KPI 名称",
  fontSize: 12,
  fontWeight: 500,
  fill: "#A1A1AA",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"
})

kpiValue=I(kpiTop, {
  type: "text",
  content: "12,345",
  fontSize: 28,
  fontWeight: 700,
  fill: "#FAFAFA",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"
})

kpiTrend=I(kpiCard, {
  type: "frame",
  name: "DataViz/SparklinePlaceholder",
  width: "fill_container",
  height: 46,
  fill: "#0B1220",
  stroke: { thickness: 1, fill: "#1F2937" },
  cornerRadius: 8
})

kpiNote=I(kpiCard, {
  type: "text",
  content: "环比 +3.2%｜口径：去重",
  fontSize: 12,
  fontWeight: 400,
  fill: "#A1A1AA",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"
})
```

## DataViz/Grid Overlay（网格参考线层）
```javascript
grid=I(parent, {
  type: "frame",
  name: "DataViz/Grid",
  reusable: true,
  width: "fill_container",
  height: "fill_container",
  layout: "vertical",
  gap: 0
})

gridLineTop=I(grid, { type: "rectangle", width: "fill_container", height: 1, fill: "#27272A" })
gridRow1=I(grid, { type: "frame", width: "fill_container", height: "fill_container", layout: "horizontal", gap: 0 })
gridRow2=I(grid, { type: "frame", width: "fill_container", height: "fill_container", layout: "horizontal", gap: 0 })
gridRow3=I(grid, { type: "frame", width: "fill_container", height: "fill_container", layout: "horizontal", gap: 0 })
gridLineBottom=I(grid, { type: "rectangle", width: "fill_container", height: 1, fill: "#27272A" })

gridV1=I(gridRow1, { type: "rectangle", width: "fill_container", height: "fill_container", fill: "#00000000", stroke: { thickness: 1, fill: "#27272A" } })
gridV2=I(gridRow1, { type: "rectangle", width: "fill_container", height: "fill_container", fill: "#00000000", stroke: { thickness: 1, fill: "#27272A" } })
gridV3=I(gridRow1, { type: "rectangle", width: "fill_container", height: "fill_container", fill: "#00000000", stroke: { thickness: 1, fill: "#27272A" } })
gridV4=I(gridRow1, { type: "rectangle", width: "fill_container", height: "fill_container", fill: "#00000000", stroke: { thickness: 1, fill: "#27272A" } })
```

## DataViz/Axes（坐标轴与刻度层）
```javascript
axes=I(parent, {
  type: "frame",
  name: "DataViz/Axes",
  reusable: true,
  width: "fill_container",
  height: 48,
  layout: "horizontal",
  gap: 12,
  alignItems: "end"
})

yAxis=I(axes, {
  type: "frame",
  name: "DataViz/YAxis",
  width: 44,
  height: "fill_container",
  layout: "vertical",
  justifyContent: "space_between"
})

y0=I(yAxis, { type: "text", content: "100", fontSize: 10, fontWeight: 400, fill: "#A1A1AA", fontFamily: "\"Microsoft Yahei\", Arial, sans-serif" })
y1=I(yAxis, { type: "text", content: "75", fontSize: 10, fontWeight: 400, fill: "#A1A1AA", fontFamily: "\"Microsoft Yahei\", Arial, sans-serif" })
y2=I(yAxis, { type: "text", content: "50", fontSize: 10, fontWeight: 400, fill: "#A1A1AA", fontFamily: "\"Microsoft Yahei\", Arial, sans-serif" })
y3=I(yAxis, { type: "text", content: "25", fontSize: 10, fontWeight: 400, fill: "#A1A1AA", fontFamily: "\"Microsoft Yahei\", Arial, sans-serif" })
y4=I(yAxis, { type: "text", content: "0", fontSize: 10, fontWeight: 400, fill: "#A1A1AA", fontFamily: "\"Microsoft Yahei\", Arial, sans-serif" })

xAxis=I(axes, {
  type: "frame",
  name: "DataViz/XAxis",
  width: "fill_container",
  height: 20,
  layout: "horizontal",
  justifyContent: "space_between",
  alignItems: "center"
})

x0=I(xAxis, { type: "text", content: "00:00", fontSize: 10, fontWeight: 400, fill: "#A1A1AA", fontFamily: "\"Microsoft Yahei\", Arial, sans-serif" })
x1=I(xAxis, { type: "text", content: "06:00", fontSize: 10, fontWeight: 400, fill: "#A1A1AA", fontFamily: "\"Microsoft Yahei\", Arial, sans-serif" })
x2=I(xAxis, { type: "text", content: "12:00", fontSize: 10, fontWeight: 400, fill: "#A1A1AA", fontFamily: "\"Microsoft Yahei\", Arial, sans-serif" })
x3=I(xAxis, { type: "text", content: "18:00", fontSize: 10, fontWeight: 400, fill: "#A1A1AA", fontFamily: "\"Microsoft Yahei\", Arial, sans-serif" })
x4=I(xAxis, { type: "text", content: "24:00", fontSize: 10, fontWeight: 400, fill: "#A1A1AA", fontFamily: "\"Microsoft Yahei\", Arial, sans-serif" })
```

## DataViz/Crosshair（十字线：状态层）
```javascript
crosshair=I(parent, {
  type: "frame",
  name: "DataViz/Crosshair",
  reusable: true,
  enabled: false,
  width: "fill_container",
  height: "fill_container"
})

crosshairV=I(crosshair, { type: "rectangle", width: 1, height: "fill_container", fill: "#A1A1AA" })
crosshairH=I(crosshair, { type: "rectangle", width: "fill_container", height: 1, fill: "#A1A1AA" })
```

## DataViz/Tooltip（提示框：状态层）
```javascript
tooltip=I(parent, {
  type: "frame",
  name: "DataViz/Tooltip",
  reusable: true,
  enabled: false,
  width: 180,
  height: "fit_content",
  layout: "vertical",
  padding: 12,
  gap: 10,
  fill: "#0B1220",
  stroke: { thickness: 1, fill: "#1F2937" },
  cornerRadius: 10
})

tipTitle=I(tooltip, { type: "text", content: "12:00", fontSize: 12, fontWeight: 600, fill: "#FAFAFA", fontFamily: "\"Microsoft Yahei\", Arial, sans-serif" })

tipRow=I(tooltip, {
  type: "frame",
  width: "fill_container",
  height: 18,
  layout: "horizontal",
  gap: 8,
  alignItems: "center",
  justifyContent: "space_between"
})

tipLeft=I(tipRow, { type: "frame", layout: "horizontal", gap: 8, alignItems: "center" })
tipDot=I(tipLeft, { type: "rectangle", width: 8, height: 8, fill: "#1677FF", cornerRadius: 9999 })
tipName=I(tipLeft, { type: "text", content: "系列 A", fontSize: 12, fontWeight: 400, fill: "#A1A1AA", fontFamily: "\"Microsoft Yahei\", Arial, sans-serif" })
tipValue=I(tipRow, { type: "text", content: "123", fontSize: 12, fontWeight: 600, fill: "#FAFAFA", fontFamily: "\"Microsoft Yahei\", Arial, sans-serif" })
```

## DataViz/Marker（关键点/异常点标注）
```javascript
marker=I(parent, { type: "frame", name: "DataViz/Marker", reusable: true, width: 12, height: 12 })
markerDot=I(marker, { type: "ellipse", width: 10, height: 10, fill: "#F56C6C" })
```

## 组合示例：Chart Card + 参考线 + 轴 + 状态层
前提：当前文件已存在 reusable 组件绑定（`grid`/`axes`/`crosshair`/`tooltip`），然后将它们插入到 `DataViz/ChartCard` 的图表区域中。

```javascript
chartCard=I(parent, { type: "ref", ref: "chartCard" })
chartCanvas=I(chartCard, { type: "frame", width: 520, height: 220 })

gridLayer=I(chartCanvas, { type: "ref", ref: "grid", width: "fill_container", height: "fill_container" })
axesLayer=I(chartCard, { type: "ref", ref: "axes", width: "fill_container" })
crosshairLayer=I(chartCanvas, { type: "ref", ref: "crosshair", enabled: true, width: "fill_container", height: "fill_container" })
tooltipLayer=I(chartCard, { type: "ref", ref: "tooltip", enabled: true })
```

