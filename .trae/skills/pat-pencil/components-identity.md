# 组件模板：身份与标识

## 头像组件

### Avatar
```javascript
avatar=I(parent, {
  type: "frame",
  name: "Avatar",
  reusable: true,
  width: 40,
  height: 40,
  cornerRadius: 9999,
  fill: "#F5F7FA",
  layout: "vertical",
  alignItems: "center",
  justifyContent: "center"
})
avatarIcon=I(avatar, {
  type: "icon_font",
  iconFontFamily: "Material Symbols Rounded",
  iconFontName: "person",
  fontSize: 20,
  width: 20,
  height: 20,
  fill: "#909399"
})
```

### Avatar with Initials
```javascript
avatarInitials=I(parent, {
  type: "frame",
  name: "Avatar/Initials",
  reusable: true,
  width: 40,
  height: 40,
  cornerRadius: 9999,
  fill: "#303133",
  layout: "vertical",
  alignItems: "center",
  justifyContent: "center"
})
avatarText=I(avatarInitials, {
  type: "text",
  content: "AB",
  fontSize: 14,
  fontWeight: 500,
  fill: "#FFFFFF",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"
})
```

---

## 徽章组件

### Badge Default
```javascript
badge=I(parent, {
  type: "frame",
  name: "Badge",
  reusable: true,
  height: 22,
  layout: "horizontal",
  padding: [6, 8],
  alignItems: "center",
  justifyContent: "center",
  fill: "#F5F7FA",
  stroke: { thickness: 1, fill: "#DCDFE6" },
  cornerRadius: 6
})
badgeText=I(badge, {
  type: "text",
  content: "Badge",
  fontSize: 10,
  fontWeight: 500,
  fill: "#303133",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"
})
```

### Badge Success
```javascript
badgeSuccess=I(parent, {
  type: "frame",
  name: "Badge/Success",
  reusable: true,
  height: 22,
  layout: "horizontal",
  padding: [6, 8],
  alignItems: "center",
  justifyContent: "center",
  fill: "#52C41A",
  cornerRadius: 6
})
badgeSuccessText=I(badgeSuccess, {
  type: "text",
  content: "Success",
  fontSize: 10,
  fontWeight: 500,
  fill: "#FFFFFF",
  fontFamily: "\"Microsoft Yahei\", Arial, sans-serif"
})
```

