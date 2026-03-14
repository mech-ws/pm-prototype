# 组件模板：导航与页面

## 导航组件

### Desktop Header
```javascript
header=I(parent, {
  type: "frame",
  name: "Header",
  reusable: true,
  width: "fill_container",
  height: 64,
  layout: "horizontal",
  padding: [0, 24],
  gap: 24,
  alignItems: "center",
  justifyContent: "space_between",
  fill: "#FFFFFF",
  stroke: { thickness: 1, fill: "#DCDFE6" }
})
logo=I(header, {
  type: "text",
  content: "Logo",
  fontSize: 20,
  fontWeight: 700,
  fill: "#303133",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"
})
```

---

## 页面模板

### Desktop Page (1440px)
```javascript
page=I(document, {
  type: "frame",
  name: "Desktop Page",
  x: 0,
  y: 0,
  width: 1440,
  height: 900,
  fill: "#F0F2F5",
  layout: "vertical",
  padding: 0,
  gap: 0
})
```

### Large Desktop Page (1920px)
```javascript
pageLg=I(document, {
  type: "frame",
  name: "Large Desktop Page",
  x: 0,
  y: 0,
  width: 1920,
  height: 1080,
  fill: "#F0F2F5",
  layout: "vertical",
  padding: 0,
  gap: 0
})
```

