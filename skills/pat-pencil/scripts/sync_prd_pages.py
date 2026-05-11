import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any, Dict, List, Tuple


def _read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def _write_text(path: Path, text: str) -> None:
    path.write_text(text, encoding="utf-8")


def _extract_nav_json_from_prd(md: str) -> Dict[str, Any]:
    anchor = md.find("## 5. 导航与页面清单")
    if anchor != -1:
        md = md[anchor:]
    blocks = re.findall(r"```json\s*([\s\S]*?)\s*```", md, flags=re.MULTILINE)
    for b in blocks:
        b = b.strip()
        try:
            obj = json.loads(b)
        except json.JSONDecodeError:
            continue
        if isinstance(obj, dict) and "pages" in obj and "entries" in obj:
            return obj
    raise SystemExit("ERROR: cannot find navigation JSON block with entries/pages in PRD markdown")


def _make_basic_page_frame(
    frame_id: str,
    frame_name: str,
    title: str,
    subtitle_lines: List[str],
    x: int,
    y: int,
    width: int,
    height: int,
    tokens: Dict[str, str],
) -> Dict[str, Any]:
    return {
        "type": "frame",
        "id": frame_id,
        "x": x,
        "y": y,
        "name": frame_name,
        "width": width,
        "height": height,
        "fill": tokens["background"],
        "children": [
            {
                "type": "frame",
                "id": f"{frame_id}_sidebar",
                "name": "Sidebar",
                "width": 240,
                "height": "fill_container",
                "fill": tokens["menu_bg"],
                "layout": "vertical",
                "gap": 12,
                "padding": 24,
                "children": [
                    {
                        "type": "text",
                        "id": f"{frame_id}_brand",
                        "name": "Brand",
                        "fill": tokens["menu_text"],
                        "content": tokens["brand_text"],
                        "fontFamily": tokens["font_sans"],
                        "fontSize": tokens["text_xl"],
                        "fontWeight": "700",
                    },
                ],
            },
            {
                "type": "frame",
                "id": f"{frame_id}_main",
                "name": "Main",
                "width": "fill_container",
                "height": "fill_container",
                "layout": "vertical",
                "gap": 16,
                "padding": 24,
                "children": [
                    {
                        "type": "frame",
                        "id": f"{frame_id}_header",
                        "name": "Header",
                        "width": "fill_container",
                        "height": 56,
                        "fill": tokens["card"],
                        "cornerRadius": 12,
                        "stroke": {"align": "inside", "thickness": 1, "fill": tokens["border"]},
                        "padding": 16,
                        "justifyContent": "space_between",
                        "alignItems": "center",
                        "children": [
                            {
                                "type": "text",
                                "id": f"{frame_id}_title",
                                "fill": tokens["foreground"],
                                "content": title,
                                "fontFamily": tokens["font_sans"],
                                "fontSize": tokens["text_lg"],
                                "fontWeight": "700",
                            }
                        ],
                    },
                    {
                        "type": "frame",
                        "id": f"{frame_id}_content",
                        "name": "Content",
                        "width": "fill_container",
                        "height": "fill_container",
                        "fill": tokens["card"],
                        "cornerRadius": 12,
                        "stroke": {"align": "inside", "thickness": 1, "fill": tokens["border"]},
                        "layout": "vertical",
                        "gap": 10,
                        "padding": 16,
                        "children": [
                            {
                                "type": "note",
                                "id": f"{frame_id}_subtitle",
                                "content": "\n".join(subtitle_lines) if subtitle_lines else "（占位）",
                                "fontFamily": tokens["font_sans"],
                                "fontSize": tokens["text_base"],
                                "fontWeight": "600",
                                "width": "fill_container",
                                "height": "fit_content(96)",
                            }
                        ],
                    },
                ],
            },
        ],
    }


def main(argv: List[str]) -> int:
    ap = argparse.ArgumentParser(prog="sync_prd_pages")
    ap.add_argument("--prd", required=True)
    ap.add_argument("--pen", required=True)
    ap.add_argument("--brand", default="Brand")
    ap.add_argument("--start-x", type=int, default=None)
    ap.add_argument("--step-x", type=int, default=1500)
    ap.add_argument("--width", type=int, default=1440)
    ap.add_argument("--height", type=int, default=900)
    ap.add_argument("--in-place", action="store_true", default=False)
    args = ap.parse_args(argv)

    prd_path = Path(args.prd)
    pen_path = Path(args.pen)
    prd = _read_text(prd_path)
    nav = _extract_nav_json_from_prd(prd)

    pen_obj = json.loads(_read_text(pen_path))
    if not isinstance(pen_obj, dict):
        raise SystemExit("ERROR: pen root is not an object")
    children = pen_obj.setdefault("children", [])
    if not isinstance(children, list):
        raise SystemExit("ERROR: pen children is not a list")

    existing = {c.get("id") for c in children if isinstance(c, dict)}
    frames = [c for c in children if isinstance(c, dict) and c.get("type") == "frame"]
    max_x = max([int(f.get("x", 0)) for f in frames], default=0)

    x = args.start_x if args.start_x is not None else max_x + args.step_x

    tokens = {
        "background": "$--background",
        "card": "$--card",
        "border": "$--border",
        "foreground": "$--foreground",
        "muted_foreground": "$--muted-foreground",
        "menu_bg": "$--menu-bg",
        "menu_text": "$--menu-text",
        "font_sans": "$--font-sans",
        "text_base": "$--text-base",
        "text_lg": "$--text-lg",
        "text_xl": "$--text-xl",
        "brand_text": str(args.brand),
    }

    created: List[str] = []
    for p in nav.get("pages", []):
        if not isinstance(p, dict):
            continue
        page_id = p.get("page_id")
        page_name = p.get("page_name") or page_id
        entry_ids = p.get("entry_ids") or []
        entry_points = p.get("entry_points") or []
        if not page_id or not isinstance(entry_ids, list):
            continue

        def subtitle() -> List[str]:
            lines = []
            if isinstance(entry_points, list) and entry_points:
                lines.append("入口点：")
                for ep in entry_points[:6]:
                    lines.append(f"- {ep}")
            return lines

        if len(entry_ids) > 1:
            for eid in entry_ids:
                if not isinstance(eid, str):
                    continue
                fid = f"page_{page_id}_{eid}"
                fname = f"Page/{page_id}@{eid}"
                if fid in existing:
                    continue
                frame = _make_basic_page_frame(
                    frame_id=fid,
                    frame_name=fname,
                    title=str(page_name),
                    subtitle_lines=subtitle(),
                    x=x,
                    y=0,
                    width=args.width,
                    height=args.height,
                    tokens=tokens,
                )
                children.append(frame)
                existing.add(fid)
                created.append(fid)
                x += args.step_x
        else:
            fid = f"page_{page_id}"
            fname = f"Page/{page_id}"
            if fid in existing:
                continue
            frame = _make_basic_page_frame(
                frame_id=fid,
                frame_name=fname,
                title=str(page_name),
                subtitle_lines=subtitle(),
                x=x,
                y=0,
                width=args.width,
                height=args.height,
                tokens=tokens,
            )
            children.append(frame)
            existing.add(fid)
            created.append(fid)
            x += args.step_x

    out = json.dumps(pen_obj, ensure_ascii=False, indent=2) + "\n"
    if args.in_place:
        _write_text(pen_path, out)
    else:
        sys.stdout.write(out)

    print(f"OK: created_frames={len(created)}", file=sys.stderr)
    for fid in created:
        print(f"- {fid}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
