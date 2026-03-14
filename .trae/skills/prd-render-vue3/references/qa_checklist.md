# prd-render-vue3 QA Checklist

## Trigger And Inputs
- [ ] Only runs when the user explicitly enters `/vue3`
- [ ] Stops with a clear error when `PRD/prd.md` is missing
- [ ] Reads `PRD/changes.md` when present and applies minimal incremental updates
- [ ] Writes output to `Prototype/vue3-app`

## Render Contract
- [ ] UI only contains end-user visible content
- [ ] Page summaries, requirement explanations, implementation constraints, permission summaries, acceptance notes, and developer comments are not rendered
- [ ] Select, radio, checkbox, and status controls use structured options instead of concatenated text
- [ ] User hints are rendered only when PRD explicitly marks them visible and specifies a display mode
- [ ] Gaps are emitted in delivery output but do not appear in the formal UI
- [ ] No default brand, system code, or prototype identity text is rendered when PRD does not define brand info

## Leakage Detection
- [ ] No visible text like `仅管理员可见`
- [ ] No visible text like `支持筛选/搜索/多选`
- [ ] No visible text like `默认按创建时间倒序`
- [ ] No section titles like `交互约束` or `列表规则`
- [ ] No visible `Prototype`, `原型`, `Demo`, `填写提示`, or role-explanation banners in the final UI
- [ ] No unauthorized `PageSection.description` or equivalent helper blocks remain in source pages

## Entry Semantics
- [ ] Admin prototype only exposes `/admin/...` routes and admin navigation
- [ ] User prototype only exposes `/user/...` routes and user navigation
- [ ] No visible admin/user entry switcher is rendered in the shell or page body

## Demo Quality
- [ ] Pages can be opened and clicked through as a realistic demo
- [ ] Empty, error, disabled, and loading states are present where required by PRD
- [ ] Mock data is sufficient to support tables, detail views, and key flows
- [ ] Same fields, buttons, and status labels stay consistent across pages

## DSRA Regression
- [ ] Re-run with current `PRD/prd.md`
- [ ] Compare `dashboard`, `report_list`, `report_detail`, and `task_fill`
- [ ] Confirm no explanatory text pollution
- [ ] Confirm admin and user content are not mixed on the same visible screen
- [ ] Confirm there is no shell brand placeholder, eyebrow text, or default page helper copy
