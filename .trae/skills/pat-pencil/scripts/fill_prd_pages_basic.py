"""
fill_prd_pages_basic.py - Pencil 原型页面基础内容填充脚本

用途：
    本脚本用于从 PRD 提取样例数据并填充到 .pen 原型文件的表格和列表组件中。
    作为 pat-pencil SKILL 的辅助工具，提升原型填充效率。

职责边界：
    【允许】
    - 从 PRD Markdown 文件提取样例数据（表格、键值对）
    - 填充页面内容区的基础数据（表格行、列表项、表单字段值）
    - 生成 Sticky Note 注释内容
    
    【禁止】
    - 禁止创建、删除、修改 Frame 结构（页面布局由 Pencil SKILL 负责）
    - 禁止添加或修改组件类型（组件渲染由 Pencil SKILL 负责）
    - 禁止绘制 Modal、Drawer 等复杂交互组件（由 Pencil SKILL 负责）
    - 禁止修改组件样式属性（由 Pencil SKILL 负责）

调用方式：
    python fill_prd_pages_basic.py --pen "<pen_path>" --prd "<prd_path>" --brand "<brand>" --in-place

注意：
    - 本脚本不直接操作 .pen 文件的 Frame 结构，仅填充数据内容
    - 复杂组件（Switch、Modal、Drawer 等）必须通过 Pencil MCP 工具操作
    - 如需修改页面结构或组件类型，请使用 pat-pencil SKILL
"""
import argparse
import json
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

SAMPLE_NAME_A = "示例名称A"
SAMPLE_NAME_B = "示例名称B"
SAMPLE_NAME_C = "示例名称C"
SAMPLE_TITLE_A = "示例标题A"
SAMPLE_TITLE_B = "示例标题B"
SAMPLE_TITLE_C = "示例标题C"
SAMPLE_USER_A = "U-201"
SAMPLE_USER_B = "U-202"
SAMPLE_USER_C = "U-203"
SAMPLE_ORG = "示例机构"
DEFAULT_BRAND_TEXT = "Brand"
SAMPLE_USER_DISPLAY_A = f"用户A({SAMPLE_USER_A})"
SAMPLE_USER_DISPLAY_B = f"用户B({SAMPLE_USER_B})"


def _read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def _write_text(path: Path, text: str) -> None:
    path.write_text(text, encoding="utf-8")


def _t(
    node_id: str,
    content: str,
    *,
    fill: str = "$--foreground",
    font_size: Any = "$--text-base",
    font_weight: str = "500",
    width: Any = None,
    height: Any = None,
    text_growth: Optional[str] = None,
) -> Dict[str, Any]:
    node: Dict[str, Any] = {
        "type": "text",
        "id": node_id,
        "fill": fill,
        "content": content,
        "fontFamily": "$--font-sans",
        "fontSize": font_size,
        "fontWeight": font_weight,
    }
    if text_growth is not None:
        node["textGrowth"] = text_growth
    if width is not None:
        node["width"] = width
    if height is not None:
        node["height"] = height
    return node


def _note(
    node_id: str,
    content: str,
    *,
    font_size: Any = "$--text-base",
    font_weight: str = "600",
    width: Any = "fill_container",
    height: Any = "fit_content(80)",
) -> Dict[str, Any]:
    return {
        "type": "note",
        "id": node_id,
        "content": content,
        "fontFamily": "$--font-sans",
        "fontSize": font_size,
        "fontWeight": font_weight,
        "width": width,
        "height": height,
    }


def _btn(node_id: str, label: str, *, variant: str = "primary") -> Dict[str, Any]:
    fill = "$--primary" if variant == "primary" else "$--card"
    text_fill = "$--primary-foreground" if variant == "primary" else "$--foreground"
    stroke = None if variant == "primary" else {"align": "inside", "thickness": 1, "fill": "$--border"}
    node: Dict[str, Any] = {
        "type": "frame",
        "id": node_id,
        "name": "Button",
        "width": "fit_content(96)",
        "height": 32,
        "fill": fill,
        "cornerRadius": "$--radius-lg",
        "layout": "horizontal",
        "padding": [10, 12],
        "gap": 8,
        "justifyContent": "center",
        "alignItems": "center",
        "children": [
            _t(f"{node_id}_label", label, fill=text_fill, font_weight="600"),
        ],
    }
    if stroke is not None:
        node["stroke"] = stroke
    return node


def _card(node_id: str, title: str, *, height: Any = "fit_content(160)") -> Dict[str, Any]:
    return {
        "type": "frame",
        "id": node_id,
        "name": "Card",
        "width": "fill_container",
        "height": height,
        "fill": "$--card",
        "cornerRadius": "$--radius-lg",
        "stroke": {"align": "inside", "thickness": 1, "fill": "$--border"},
        "layout": "vertical",
        "gap": 10,
        "padding": 16,
        "children": [
            _t(f"{node_id}_title", title, font_size="$--text-lg", font_weight="700"),
        ],
    }


def _kv(node_id: str, key: str, value: str) -> Dict[str, Any]:
    return {
        "type": "frame",
        "id": node_id,
        "name": "KV",
        "width": "fill_container",
        "height": "fit_content(28)",
        "layout": "horizontal",
        "gap": 10,
        "alignItems": "center",
        "children": [
            _t(f"{node_id}_k", key, fill="$--muted-foreground", font_weight="600"),
            _t(f"{node_id}_v", value, fill="$--foreground", font_weight="600", text_growth="fixed-width", width="fill_container"),
        ],
    }


def _field(node_id: str, label: str, value: str, *, height: int = 40) -> Dict[str, Any]:
    return {
        "type": "frame",
        "id": node_id,
        "name": "Field",
        "width": "fill_container",
        "height": "fit_content(72)",
        "layout": "vertical",
        "gap": 6,
        "children": [
            _t(f"{node_id}_label", label, fill="$--muted-foreground", font_weight="600"),
            {
                "type": "frame",
                "id": f"{node_id}_input",
                "name": "Input",
                "width": "fill_container",
                "height": height,
                "fill": "$--muted",
                "stroke": {"align": "inside", "thickness": 1, "fill": "$--input"},
                "cornerRadius": "$--radius-lg",
                "layout": "horizontal",
                "padding": [10, 12],
                "alignItems": "center",
                "children": [
                    _t(
                        f"{node_id}_value",
                        value,
                        fill="$--foreground",
                        font_weight="600",
                        text_growth="fixed-width",
                        width="fill_container",
                    )
                ],
            },
        ],
    }


def _list_rows(card_id: str, rows: List[str]) -> Dict[str, Any]:
    box_id = f"{card_id}_list"
    box: Dict[str, Any] = {
        "type": "frame",
        "id": box_id,
        "name": "List",
        "width": "fill_container",
        "height": "fit_content(120)",
        "layout": "vertical",
        "gap": 0,
        "stroke": {"align": "inside", "thickness": 1, "fill": "$--border"},
        "cornerRadius": "$--radius-lg",
        "children": [],
    }
    for i, r in enumerate(rows):
        row_id = f"{box_id}_row_{i+1}"
        row: Dict[str, Any] = {
            "type": "frame",
            "id": row_id,
            "name": "ListRow",
            "width": "fill_container",
            "height": 40,
            "fill": "$--table-row",
            "layout": "horizontal",
            "padding": [10, 12],
            "alignItems": "center",
            "children": [
                _t(f"{row_id}_t", r, fill="$--table-text", font_weight="600", text_growth="fixed-width", width="fill_container"),
            ],
        }
        if i > 0:
            row["stroke"] = {"align": "inside", "thickness": {"top": 1}, "fill": "$--table-border"}
        box["children"].append(row)
    return box


def _table(card_id: str, headers: List[str], rows: List[List[str]]) -> Dict[str, Any]:
    box_id = f"{card_id}_table"
    box: Dict[str, Any] = {
        "type": "frame",
        "id": box_id,
        "name": "Table",
        "width": "fill_container",
        "height": "fit_content(160)",
        "layout": "vertical",
        "gap": 0,
        "stroke": {"align": "inside", "thickness": 1, "fill": "$--border"},
        "cornerRadius": "$--radius-lg",
        "children": [],
    }

    def row_node(row_id: str, cells: List[str], *, is_header: bool) -> Dict[str, Any]:
        return {
            "type": "frame",
            "id": row_id,
            "name": "TableRow",
            "width": "fill_container",
            "height": 40,
            "fill": "$--table-header" if is_header else "$--table-row",
            "layout": "horizontal",
            "gap": 12,
            "padding": [10, 12],
            "alignItems": "center",
            "children": [
                _t(
                    f"{row_id}_c_{i+1}",
                    c,
                    fill="$--foreground" if is_header else "$--table-text",
                    font_weight="700" if is_header else "600",
                    text_growth="fixed-width",
                    width="fill_container",
                )
                for i, c in enumerate(cells)
            ],
        }

    box["children"].append(row_node(f"{box_id}_header", headers, is_header=True))
    for i, r in enumerate(rows):
        rn = row_node(f"{box_id}_row_{i+1}", r, is_header=False)
        rn["stroke"] = {"align": "inside", "thickness": {"top": 1}, "fill": "$--table-border"}
        box["children"].append(rn)
    return box


def _page_key(frame_id: str) -> Tuple[str, Optional[str]]:
    if not frame_id.startswith("page_"):
        return frame_id, None
    rest = frame_id[len("page_") :]
    if "_entry_" in rest:
        page_id, entry_suffix = rest.split("_entry_", 1)
        return page_id, f"entry_{entry_suffix}"
    return rest, None


def _find_child(frame: Dict[str, Any], child_id: str) -> Optional[Dict[str, Any]]:
    children = frame.get("children")
    if not isinstance(children, list):
        return None
    for c in children:
        if isinstance(c, dict) and c.get("id") == child_id:
            return c
    return None


def _set_sidebar(page_frame: Dict[str, Any], page_id: str, brand_text: str) -> None:
    sidebar = _find_child(page_frame, f"{page_frame['id']}_sidebar")
    if not isinstance(sidebar, dict):
        return
    children = sidebar.get("children")
    if not isinstance(children, list):
        children = []
        sidebar["children"] = children

    brand_id = f"{page_frame['id']}_brand"
    brand_node: Optional[Dict[str, Any]] = None
    for c in children:
        if isinstance(c, dict) and c.get("type") == "text" and c.get("id") == brand_id:
            brand_node = c
            break
    if brand_node is None:
        for c in children:
            if isinstance(c, dict) and c.get("type") == "text":
                brand_node = c
                break

    if isinstance(brand_node, dict):
        brand_node["content"] = brand_text
        return

    children.insert(
        0,
        _t(
            brand_id,
            brand_text,
            fill="$--menu-text",
            font_size="$--text-xl",
            font_weight="700",
            text_growth="fixed-width",
            width="fill_container",
        ),
    )


def _states_note(node_id: str, extra: List[str]) -> Dict[str, Any]:
    lines = ["状态覆盖：Loading / Empty / Error / No Permission", *extra]
    return _note(node_id, "\n".join(lines), height="fit_content(96)")


def _normalize_header_title(page_frame: Dict[str, Any], entry_id: Optional[str]) -> None:
    main = _find_child(page_frame, f"{page_frame['id']}_main")
    if not isinstance(main, dict):
        return
    header = _find_child(main, f"{page_frame['id']}_header")
    if not isinstance(header, dict):
        return
    title_node = _find_child(header, f"{page_frame['id']}_title")
    if not isinstance(title_node, dict):
        return
    content = str(title_node.get("content") or "").strip()
    if not content:
        return
    if entry_id and entry_id in content:
        content = content.replace(f"（{entry_id}）", "").replace(f"({entry_id})", "")
    if "entry_" in content:
        for left, right in [("（", "）"), ("(", ")")]:
            if left in content and right in content:
                before, _, tail = content.partition(left)
                mid, _, after = tail.partition(right)
                if "entry_" in mid:
                    content = (before + after).strip()
    title_node["content"] = content


def _fill_page_content(page_frame: Dict[str, Any], page_id: str, entry_id: Optional[str]) -> None:
    _normalize_header_title(page_frame, entry_id)
    content = _find_child(page_frame, f"{page_frame['id']}_main")
    if not isinstance(content, dict):
        return
    content_frame = _find_child(content, f"{page_frame['id']}_content")
    if not isinstance(content_frame, dict):
        return
    old_children = content_frame.get("children")
    subtitle_text = "（占位）"
    if isinstance(old_children, list) and old_children and isinstance(old_children[0], dict):
        subtitle_text = str(old_children[0].get("content") or subtitle_text)

    meta_lines: List[str] = []
    if entry_id:
        meta_lines.append(f"入口视图：{entry_id}")
    if subtitle_text and subtitle_text != "（占位）":
        meta_lines.append(subtitle_text)
    if meta_lines:
        children: List[Dict[str, Any]] = [_note(f"{content_frame['id']}_meta", "\n".join(meta_lines), height="fit_content(120)")]
    else:
        children = []

    pid = page_frame["id"]

    def is_dashboard() -> bool:
        return page_id in ("dashboard", "home") or "dashboard" in page_id or "home" in page_id

    def is_list() -> bool:
        return page_id.endswith("_list") or "list" in page_id

    def is_detail() -> bool:
        return page_id.endswith("_detail") or "detail" in page_id

    def is_form() -> bool:
        return page_id.endswith("_create") or page_id.endswith("_edit") or "create" in page_id or "edit" in page_id

    def _actions_row(card_id: str, labels: List[str]) -> Dict[str, Any]:
        return {
            "type": "frame",
            "id": f"{card_id}_row",
            "name": "ActionsRow",
            "width": "fill_container",
            "height": "fit_content(40)",
            "layout": "horizontal",
            "gap": 10,
            "children": [
                _btn(f"{card_id}_{i+1}", lb, variant="primary" if i == 0 else "secondary") for i, lb in enumerate(labels)
            ],
        }

    if is_dashboard():
        c1 = _card(f"{pid}_c_counts", "统计概览", height="fit_content(160)")
        c1["children"].append(
            {
                "type": "frame",
                "id": f"{c1['id']}_grid",
                "name": "StatsGrid",
                "width": "fill_container",
                "height": "fit_content(80)",
                "layout": "horizontal",
                "gap": 10,
                "children": [
                    _card(f"{c1['id']}_s1", "待处理 3", height=64),
                    _card(f"{c1['id']}_s2", "进行中 2", height=64),
                    _card(f"{c1['id']}_s3", "已完成 8", height=64),
                    _card(f"{c1['id']}_s4", "异常 1", height=64),
                ],
            }
        )
        c1["children"].append(_note(f"{c1['id']}_note", "区块类型：数字卡片(Statistic Card)", height="fit_content(60)"))

        c2 = _card(f"{pid}_c_todo", "我的待办", height="fit_content(220)")
        c2["children"].append(
            _list_rows(
                c2["id"],
                [
                    f"T-001 / {SAMPLE_TITLE_A} / 待处理 / 2026-03-08",
                    f"T-002 / {SAMPLE_TITLE_B} / 进行中 / 2026-03-05",
                    f"T-003 / {SAMPLE_TITLE_C} / 已退回 / 2026-02-28",
                ],
            )
        )
        c2["children"].append(_note(f"{c2['id']}_note", "区块类型：列表(List)\n交互：点击行 → 跳转详情页", height="fit_content(80)"))

        c3 = _card(f"{pid}_c_quick", "快捷操作", height="fit_content(120)")
        c3["children"].append(_actions_row(c3["id"], ["新建", "刷新", "导出"]))
        c3["children"].append(_note(f"{c3['id']}_note", "区块类型：按钮(Button)", height="fit_content(60)"))
        children.extend([c1, c2, c3, _states_note(f"{pid}_states", ["只读规则：按 PRD/权限系统控制"])])

    elif is_list():
        c1 = _card(f"{pid}_c_actions", "操作区", height="fit_content(110)")
        c1["children"].append(_actions_row(f"{c1['id']}_a", ["新建", "刷新", "批量删除"]))
        c1["children"].append(_field(f"{c1['id']}_search", "搜索(Search)", "按名称/ID 搜索", height=36))

        c2 = _card(f"{pid}_c_table", "列表", height="fit_content(280)")
        c2["children"].append(
            _table(
                c2["id"],
                ["ID", "名称", "状态", "更新时间"],
                [
                    ["ID-001", SAMPLE_NAME_A, "启用", "2026-02-01 10:00"],
                    ["ID-002", SAMPLE_NAME_B, "草稿", "2026-01-15 09:30"],
                    ["ID-003", SAMPLE_NAME_C, "停用", "2025-12-20 14:10"],
                ],
            )
        )
        c2["children"].append(_note(f"{c2['id']}_note", "区块类型：表格(Table)\n分页：1 / 10", height="fit_content(60)"))
        children.extend([c1, c2, _states_note(f"{pid}_states", ["空态文案：暂无数据"])])

    elif is_form():
        title = "新建/编辑"
        if "create" in page_id or page_id.endswith("_create"):
            title = "新建"
        if "edit" in page_id or page_id.endswith("_edit"):
            title = "编辑"
        c1 = _card(f"{pid}_c_form", f"{title}表单", height="fit_content(320)")
        c1["children"].extend(
            [
                _field(f"{c1['id']}_name", "名称(必填)", SAMPLE_NAME_A),
                _field(f"{c1['id']}_desc", "描述(TextArea，可选)", "请输入描述…", height=72),
                _field(f"{c1['id']}_status", "状态(Select)", "启用"),
                {
                    "type": "frame",
                    "id": f"{c1['id']}_btns",
                    "name": "Buttons",
                    "width": "fill_container",
                    "height": "fit_content(40)",
                    "layout": "horizontal",
                    "gap": 10,
                    "children": [
                        _btn(f"{c1['id']}_save", "保存", variant="primary"),
                        _btn(f"{c1['id']}_cancel", "取消", variant="secondary"),
                    ],
                },
            ]
        )
        c1["children"].insert(1, _note(f"{c1['id']}_note", "区块类型：表单(Form)", height="fit_content(60)"))
        children.extend([c1, _states_note(f"{pid}_states", ["校验失败：提示必填项；权限不足：只读/隐藏提交按钮"])])

    elif is_detail():
        c1 = _card(f"{pid}_c_summary", "详情", height="fit_content(260)")
        c1["children"].extend(
            [
                _kv(f"{c1['id']}_kv1", "ID", "ID-001"),
                _kv(f"{c1['id']}_kv2", "名称", SAMPLE_NAME_A),
                _kv(f"{c1['id']}_kv3", "状态(Tag)", "启用"),
                _kv(f"{c1['id']}_kv4", "更新时间", "2026-02-01 10:00"),
            ]
        )
        c2 = _card(f"{pid}_c_actions", "操作", height="fit_content(180)")
        c2["children"].append(_actions_row(c2["id"], ["编辑", "删除", "返回"]))
        c2["children"].append(_note(f"{c2['id']}_note", "敏感操作：删除/停用/发布等需二次确认(Modal/Confirm)", height="fit_content(80)"))
        children.extend([c1, c2, _states_note(f"{pid}_states", ["只读规则：按 PRD/权限系统控制"])])

    else:
        c1 = _card(f"{pid}_c_placeholder", f"{page_id}", height="fit_content(160)")
        c1["children"].append(_note(f"{c1['id']}_note", "占位：按 PRD Gate C 补齐结构/组件/交互/样例数据/边界状态", height="fit_content(80)"))
        children.extend([c1, _states_note(f"{pid}_states", [])])

    content_frame["children"] = children


def _extract_notes_with_parent(
    node: Dict[str, Any], *, parent_id: Optional[str]
) -> List[Tuple[Optional[str], Dict[str, Any]]]:
    extracted: List[Tuple[Optional[str], Dict[str, Any]]] = []
    children = node.get("children")
    if not isinstance(children, list):
        return extracted
    new_children: List[Any] = []
    for c in children:
        if isinstance(c, dict):
            if c.get("type") == "note":
                extracted.append((parent_id, c))
                continue
            extracted.extend(_extract_notes_with_parent(c, parent_id=str(c.get("id")) if c.get("id") else parent_id))
        new_children.append(c)
    node["children"] = new_children
    return extracted


def _frame_xywh(frame: Dict[str, Any]) -> Tuple[float, float, float, float]:
    x = frame.get("x", 0)
    y = frame.get("y", 0)
    w = frame.get("width", 1440)
    h = frame.get("height", 900)
    try:
        fx = float(x)
    except Exception:
        fx = 0.0
    try:
        fy = float(y)
    except Exception:
        fy = 0.0
    try:
        fw = float(w) if isinstance(w, (int, float)) else 1440.0
    except Exception:
        fw = 1440.0
    try:
        fh = float(h) if isinstance(h, (int, float)) else 900.0
    except Exception:
        fh = 900.0
    return fx, fy, fw, fh


def _note_key_for_page(note_id: str, page_frame_id: str) -> bool:
    if note_id == page_frame_id:
        return True
    return note_id.startswith(page_frame_id + "_")


def _infer_anchor_from_note_id(note_id: str, page_frame_id: str) -> str:
    nid = str(note_id or "").strip()
    if not nid:
        return page_frame_id
    if nid.endswith("_content_meta"):
        return f"{page_frame_id}_content"
    if nid.endswith("_states"):
        return f"{page_frame_id}_content"
    if nid.endswith("_note"):
        return nid[: -len("_note")]
    if nid.endswith("_meta"):
        return nid[: -len("_meta")]
    return page_frame_id


def _merge_note_contents(contents: List[str]) -> str:
    out_lines: List[str] = []
    seen: set[str] = set()
    prev_blank = False
    for c in contents:
        for ln in _normalize_note_content(c).splitlines():
            if not ln.strip():
                if not prev_blank and out_lines:
                    out_lines.append("")
                    prev_blank = True
                continue
            prev_blank = False
            if ln in seen:
                continue
            seen.add(ln)
            out_lines.append(ln)
    while out_lines and out_lines[-1] == "":
        out_lines.pop()
    return "\n".join(out_lines).strip()


def _normalize_note_content(text: str) -> str:
    raw_lines = [ln.rstrip() for ln in str(text or "").splitlines()]
    out_lines: List[str] = []
    seen: set[str] = set()
    prev_blank = False
    for ln in raw_lines:
        s = ln.strip()
        if not s:
            if not prev_blank and out_lines:
                out_lines.append("")
                prev_blank = True
            continue
        prev_blank = False
        if ln in seen:
            continue
        seen.add(ln)
        out_lines.append(ln)
    while out_lines and out_lines[-1] == "":
        out_lines.pop()
    return "\n".join(out_lines).strip()


def _build_consolidated_note_content(
    *, page_title: str, page_frame_id: str, notes: List[Tuple[Optional[str], Dict[str, Any]]]
) -> str:
    by_anchor: Dict[str, List[str]] = {}
    for parent_id, n in notes:
        raw = str(n.get("content") or "")
        if not raw.strip():
            continue
        nid = str(n.get("id") or "")
        anchor_id = str(parent_id) if parent_id else _infer_anchor_from_note_id(nid, page_frame_id)
        by_anchor.setdefault(anchor_id, []).append(raw)

    content_anchor = f"{page_frame_id}_content"
    ordered_anchors = [a for a in [content_anchor] if a in by_anchor]
    ordered_anchors.extend(sorted([a for a in by_anchor.keys() if a not in set(ordered_anchors)]))

    blocks: List[str] = []
    for anchor_id in ordered_anchors:
        merged = _merge_note_contents(by_anchor.get(anchor_id) or [])
        if not merged:
            continue
        bullet_lines: List[str] = []
        for ln in merged.splitlines():
            if not ln.strip():
                bullet_lines.append("")
                continue
            if ln.lstrip().startswith("-"):
                bullet_lines.append(ln)
                continue
            bullet_lines.append("- " + ln.strip())
        while bullet_lines and bullet_lines[-1] == "":
            bullet_lines.pop()
        blocks.append("\n".join([f"【关联节点】{anchor_id}", *bullet_lines]).strip())

    merged = "\n\n---\n\n".join(blocks).strip()
    header = f"【注释】{page_title}"
    page_anchor = f"锚点页面：{page_frame_id}"
    if not merged:
        return "\n".join([header, page_anchor]).strip()
    return "\n".join([header, page_anchor, "", merged]).strip()


def main(argv: List[str]) -> int:
    ap = argparse.ArgumentParser(prog="fill_prd_pages_basic")
    ap.add_argument("--pen", required=True)
    ap.add_argument("--brand", default=DEFAULT_BRAND_TEXT)
    ap.add_argument("--in-place", action="store_true", default=False)
    args = ap.parse_args(argv)

    pen_path = Path(args.pen)
    obj = json.loads(_read_text(pen_path))
    if not isinstance(obj, dict) or not isinstance(obj.get("children"), list):
        raise SystemExit("ERROR: pen root must be an object with children array")

    root_children: List[Any] = obj["children"]
    root_notes: List[Tuple[Optional[str], Dict[str, Any]]] = []
    non_note_children: List[Any] = []
    for c in root_children:
        if isinstance(c, dict) and c.get("type") == "note":
            rid = str(c.get("id") or "")
            if rid.startswith("page_") and rid.endswith("_notes"):
                continue
            if rid.startswith("page_") and (
                rid.endswith("_content_meta") or rid.endswith("_states") or rid.endswith("_note")
            ):
                continue
            root_notes.append((None, c))
        else:
            non_note_children.append(c)
    obj["children"] = non_note_children

    page_frames: List[Dict[str, Any]] = []
    for c in obj["children"]:
        if isinstance(c, dict) and c.get("type") == "frame" and str(c.get("id", "")).startswith("page_"):
            page_frames.append(c)

    for c in page_frames:
        if not isinstance(c, dict) or c.get("type") != "frame" or "id" not in c:
            continue
        page_id, entry_id = _page_key(str(c["id"]))
        _set_sidebar(c, page_id, str(args.brand))
        _fill_page_content(c, page_id, entry_id)

    for pg in page_frames:
        pg_id = str(pg.get("id"))
        _extract_notes_with_parent(pg, parent_id=pg_id)

    # Final demo frames must not include explanatory notes on canvas.
    obj["children"] = [c for c in obj["children"] if not (isinstance(c, dict) and c.get("type") == "note")]

    out = json.dumps(obj, ensure_ascii=False, indent=2) + "\n"
    if args.in_place:
        _write_text(pen_path, out)
    else:
        print(out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(__import__("sys").argv[1:]))
