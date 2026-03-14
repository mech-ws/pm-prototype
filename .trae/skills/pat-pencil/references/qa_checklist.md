# pat-pencil QA Checklist

## Trigger And Inputs
- [ ] Only runs when the user explicitly enters `/pux`
- [ ] Stops with a clear error when `PRD/prd.md` is missing
- [ ] Reads `PRD/changes.md` when present and applies minimal incremental updates
- [ ] Writes only to the target `.pen` document

## Render Contract
- [ ] Canvas only contains end-user visible content
- [ ] Page summaries, requirement explanations, implementation constraints, permission summaries, acceptance notes, and developer comments are not drawn on canvas
- [ ] Structured options are represented as real controls rather than concatenated labels
- [ ] User hints are drawn only when PRD explicitly marks them visible and specifies a display mode
- [ ] Gaps remain in delivery output and do not appear as notes, cards, or banners on the canvas
- [ ] No default brand, system code, or prototype identity text is drawn when PRD does not define brand info

## Leakage Detection
- [ ] No visible text like `仅管理员可见`
- [ ] No visible text like `支持筛选/搜索/多选`
- [ ] No visible text like `默认按创建时间倒序`
- [ ] No visible text like `交互约束` or `列表规则`
- [ ] No visible `Prototype`, `原型`, `Demo`, `填写提示`, or role-explanation banners on final frames
- [ ] No sticky notes, gap notes, or explanatory cards remain on delivery frames

## Entry Semantics
- [ ] Multi-entry output stays split by `Page/<page_id>@<entry_id>`
- [ ] No visible admin/user entry switcher is drawn in shell or page body
- [ ] Admin and user content are not mixed on the same visible screen

## Demo Quality
- [ ] Key pages can be reviewed as realistic demo screens
- [ ] Empty, error, disabled, and loading states are present where required by PRD
- [ ] Same fields, buttons, and status labels stay consistent across pages

## DSRA Regression
- [ ] Re-run with current `PRD/prd.md`
- [ ] Compare `dashboard`, `report_list`, `report_detail`, and `task_fill`
- [ ] Confirm no explanatory text pollution
- [ ] Confirm there is no shell brand placeholder or default helper copy
