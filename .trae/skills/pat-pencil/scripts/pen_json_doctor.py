import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any, Dict, List, Set, Tuple


def _read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def _write_text(path: Path, text: str) -> None:
    path.write_text(text, encoding="utf-8")


def _dump_json(obj: Any, indent: int | None) -> str:
    return json.dumps(obj, ensure_ascii=False, indent=indent) + "\n"


def _remove_trailing_commas(text: str) -> Tuple[str, int]:
    out: List[str] = []
    in_str = False
    escape = False
    removed = 0
    n = len(text)
    i = 0
    while i < n:
        ch = text[i]
        if in_str:
            out.append(ch)
            if escape:
                escape = False
            elif ch == "\\":
                escape = True
            elif ch == '"':
                in_str = False
            i += 1
            continue

        if ch == '"':
            in_str = True
            out.append(ch)
            i += 1
            continue

        if ch == ",":
            j = i + 1
            while j < n and text[j] in " \t\r\n":
                j += 1
            if j < n and text[j] in "}]":
                removed += 1
                i += 1
                continue

        out.append(ch)
        i += 1

    return "".join(out), removed


def _raw_decode_first(text: str) -> Tuple[Any, int]:
    dec = json.JSONDecoder()
    obj, end = dec.raw_decode(text)
    return obj, end


def _raw_decode_trailing_values(text: str, start: int) -> List[Any]:
    dec = json.JSONDecoder()
    extras: List[Any] = []
    i = start
    n = len(text)
    while i < n:
        while i < n and text[i] in " \t\r\n,":
            i += 1
        if i >= n:
            break
        try:
            v, end = dec.raw_decode(text, i)
        except json.JSONDecodeError:
            break
        extras.append(v)
        i = end
    return extras


def _print_json_error_context(text: str, err: json.JSONDecodeError) -> None:
    line = err.lineno
    col = err.colno
    lines = text.splitlines()
    start = max(1, line - 2)
    end = min(len(lines), line + 2)
    print(f"ERROR: {err.msg} (line {line}, col {col}, pos {err.pos})", file=sys.stderr)
    for ln in range(start, end + 1):
        prefix = ">>" if ln == line else "  "
        content = lines[ln - 1]
        print(f"{prefix} {ln:5d} | {content}", file=sys.stderr)
        if ln == line:
            caret = " " * (col + 8)
            print(f"{'  ':2s}{caret}^", file=sys.stderr)


def _walk_nodes(node: Any) -> List[Dict[str, Any]]:
    out: List[Dict[str, Any]] = []
    if isinstance(node, dict) and "type" in node and "id" in node:
        out.append(node)
        children = node.get("children")
        if isinstance(children, list):
            for c in children:
                out.extend(_walk_nodes(c))
    elif isinstance(node, list):
        for c in node:
            out.extend(_walk_nodes(c))
    return out


def cmd_lint(path: Path) -> int:
    text = _read_text(path)
    try:
        obj = json.loads(text)
    except json.JSONDecodeError as e:
        _print_json_error_context(text, e)
        return 1

    if not isinstance(obj, dict):
        print("ERROR: root must be a JSON object", file=sys.stderr)
        return 1

    if "version" not in obj:
        print("ERROR: missing root.version", file=sys.stderr)
        return 1

    children = obj.get("children")
    if not isinstance(children, list):
        print("ERROR: root.children must be an array", file=sys.stderr)
        return 1

    nodes = _walk_nodes(children)
    ids: Set[str] = set()
    dup: List[str] = []
    placeholder: List[str] = []
    text_no_fill: List[str] = []
    frame_bad_size: List[str] = []

    for n in nodes:
        nid = n.get("id")
        if isinstance(nid, str):
            if nid in ids:
                dup.append(nid)
            ids.add(nid)
        if n.get("placeholder") is True:
            if isinstance(nid, str):
                placeholder.append(nid)

        if n.get("type") == "text":
            fill = n.get("fill")
            if fill is None or (isinstance(fill, str) and fill.strip() == ""):
                if isinstance(nid, str):
                    text_no_fill.append(nid)

        if n.get("type") == "frame":
            w = n.get("width")
            h = n.get("height")
            if w in (None, 0) or h in (None, 0):
                if isinstance(nid, str):
                    frame_bad_size.append(nid)

    if dup:
        print("ERROR: duplicate node ids:", file=sys.stderr)
        for d in sorted(set(dup)):
            print(f"- {d}", file=sys.stderr)
        return 1

    if frame_bad_size:
        print("WARN: frames with missing/zero width or height:", file=sys.stderr)
        for d in frame_bad_size[:20]:
            print(f"- {d}", file=sys.stderr)

    if text_no_fill:
        print("WARN: text nodes without fill (may be invisible):", file=sys.stderr)
        for d in text_no_fill[:20]:
            print(f"- {d}", file=sys.stderr)

    if placeholder:
        print("WARN: placeholder flag still present:", file=sys.stderr)
        for d in placeholder[:20]:
            print(f"- {d}", file=sys.stderr)

    print("OK")
    return 0


def cmd_validate(path: Path) -> int:
    text = _read_text(path)
    try:
        json.loads(text)
    except json.JSONDecodeError as e:
        _print_json_error_context(text, e)
        return 1
    print("OK")
    return 0


def cmd_repair(path: Path, in_place: bool, indent: int | None) -> int:
    original = _read_text(path)

    text, removed = _remove_trailing_commas(original)
    fixed_any = removed > 0

    try:
        obj = json.loads(text)
        repaired = _dump_json(obj, indent=indent)
        if in_place:
            _write_text(path, repaired)
        else:
            sys.stdout.write(repaired)
        if fixed_any:
            print(f"Repaired: removed_trailing_commas={removed}", file=sys.stderr)
        else:
            print("No repair needed.", file=sys.stderr)
        return 0
    except json.JSONDecodeError as e:
        if e.msg != "Extra data":
            _print_json_error_context(text, e)
            return 1

    try:
        root, end = _raw_decode_first(text)
    except json.JSONDecodeError as e:
        _print_json_error_context(text, e)
        return 1

    extras = _raw_decode_trailing_values(text, end)

    merged = 0
    if isinstance(root, dict) and isinstance(root.get("children"), list):
        for v in extras:
            if isinstance(v, dict) and v.get("type") == "frame":
                root["children"].append(v)
                merged += 1

    repaired = _dump_json(root, indent=indent)
    if in_place:
        _write_text(path, repaired)
    else:
        sys.stdout.write(repaired)

    trailing_preview = text[end : min(len(text), end + 80)].replace("\n", "\\n")
    print(
        f"Repaired: removed_trailing_commas={removed}, merged_extra_frames={merged}, "
        f"trailing_preview={trailing_preview!r}",
        file=sys.stderr,
    )
    return 0


def cmd_format(path: Path, in_place: bool, indent: int) -> int:
    text = _read_text(path)
    try:
        obj = json.loads(text)
    except json.JSONDecodeError as e:
        _print_json_error_context(text, e)
        return 1
    formatted = _dump_json(obj, indent=indent)
    if in_place:
        _write_text(path, formatted)
    else:
        sys.stdout.write(formatted)
    print("OK", file=sys.stderr)
    return 0


def main(argv: List[str]) -> int:
    parser = argparse.ArgumentParser(prog="pen_json_doctor", add_help=True)
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_validate = sub.add_parser("validate")
    p_validate.add_argument("path")

    p_lint = sub.add_parser("lint")
    p_lint.add_argument("path")

    p_repair = sub.add_parser("repair")
    p_repair.add_argument("path")
    p_repair.add_argument("--in-place", action="store_true", default=False)
    p_repair.add_argument("--indent", type=int, default=2)
    p_repair.add_argument("--minify", action="store_true", default=False)

    p_format = sub.add_parser("format")
    p_format.add_argument("path")
    p_format.add_argument("--in-place", action="store_true", default=False)
    p_format.add_argument("--indent", type=int, default=2)

    args = parser.parse_args(argv)
    path = Path(args.path)
    if not path.exists():
        print(f"ERROR: file not found: {path}", file=sys.stderr)
        return 2

    if args.cmd == "validate":
        return cmd_validate(path)
    if args.cmd == "lint":
        return cmd_lint(path)
    if args.cmd == "format":
        return cmd_format(path, in_place=args.in_place, indent=args.indent)
    if args.cmd == "repair":
        indent = None if args.minify else args.indent
        return cmd_repair(path, in_place=args.in_place, indent=indent)
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
