import argparse
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, Iterable, List, Sequence, Set


HEX_PATTERN = re.compile(r"#[0-9A-Fa-f]{6,8}")
REUSABLE_PATTERN = re.compile(r"reusable\s*:\s*true")
NAME_PATTERN = re.compile(r'name\s*:\s*"([^"]+)"')
COMPONENT_INDEX_LINK_PATTERN = re.compile(r"\((components-[^)]+\.md)\)")


@dataclass(frozen=True)
class ReusableHit:
    file: str
    component: str
    line: int


def _read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def _read_lines(path: Path) -> List[str]:
    return _read_text(path).splitlines()


def _iter_component_template_files(root: Path) -> List[Path]:
    return sorted(root.glob("components-*.md"))


def _find_reusable_names(files: Sequence[Path]) -> List[ReusableHit]:
    hits: List[ReusableHit] = []
    for f in files:
        lines = _read_lines(f)
        for i, ln in enumerate(lines):
            if not REUSABLE_PATTERN.search(ln):
                continue
            start = max(0, i - 25)
            name = None
            for j in range(i, start - 1, -1):
                m = NAME_PATTERN.search(lines[j])
                if m:
                    name = m.group(1)
                    break
            if name:
                hits.append(ReusableHit(file=f.name, component=name, line=i + 1))
    return hits


def _print_duplicate_reusable(hits: Sequence[ReusableHit]) -> None:
    grouped: Dict[str, List[ReusableHit]] = {}
    for h in hits:
        grouped.setdefault(h.component, []).append(h)

    dups = {k: v for k, v in grouped.items() if len(v) > 1}
    if not dups:
        print("OK: No duplicate reusable component names.")
        return

    print("WARN: Duplicate reusable component names found:")
    for name in sorted(dups.keys()):
        refs = dups[name]
        print(f"- {name} (count={len(refs)})")
        for r in sorted(refs, key=lambda x: (x.file, x.line)):
            print(f"  - {r.file}:{r.line}")


def _extract_index_files(index_md: str) -> List[str]:
    files = [m.group(1) for m in COMPONENT_INDEX_LINK_PATTERN.finditer(index_md)]
    return sorted(set(files))


def _print_missing_index_files(root: Path) -> None:
    index_path = root / "components.md"
    index_md = _read_text(index_path)
    rels = _extract_index_files(index_md)
    missing = [r for r in rels if not (root / r).exists()]
    if not missing:
        print("OK: All indexed component template files exist.")
        return

    print("WARN: Index points to missing component template files:")
    for r in missing:
        print(f"- {r}")


def _hex_from_obj(obj: Any) -> Iterable[str]:
    if obj is None:
        return []
    if isinstance(obj, str):
        return [m.group(0) for m in HEX_PATTERN.finditer(obj)]
    if isinstance(obj, dict):
        out: List[str] = []
        for v in obj.values():
            out.extend(list(_hex_from_obj(v)))
        return out
    if isinstance(obj, list):
        out = []
        for v in obj:
            out.extend(list(_hex_from_obj(v)))
        return out
    return []


def _print_unknown_hex(root: Path, template_files: Sequence[Path]) -> None:
    tokens_path = root / "design-tokens.json"
    tokens_obj = json.loads(_read_text(tokens_path))
    token_hex: Set[str] = set(_hex_from_obj(tokens_obj))
    allow_hex = {"#00000000"}

    unknown_by_file: Dict[str, Set[str]] = {}
    for f in template_files:
        raw = _read_text(f)
        found = {m.group(0) for m in HEX_PATTERN.finditer(raw)}
        unknown = {h for h in found if h not in token_hex and h not in allow_hex}
        if unknown:
            unknown_by_file[f.name] = unknown

    if not unknown_by_file:
        print("OK: No unknown hex colors found in component templates.")
        return

    print("WARN: Hex colors not found in design-tokens.json:")
    for fn in sorted(unknown_by_file.keys()):
        hexes = sorted(unknown_by_file[fn])
        print(f"- {fn}: {len(hexes)} ({', '.join(hexes)})")


def _print_destructive_red_misuse(template_files: Sequence[Path]) -> None:
    red = "#F56C6C"
    findings: List[Dict[str, str | int]] = []
    for f in template_files:
        lines = _read_lines(f)
        for i, ln in enumerate(lines):
            if red not in ln:
                continue
            context_start = max(0, i - 8)
            context = "\n".join(lines[context_start : i + 1])
            if re.search(r'name\s*:\s*"Button/', context) or re.search(r'type\s*:\s*"icon_font"', context):
                findings.append({"file": f.name, "line": i + 1, "text": ln.strip()})

    if not findings:
        print("OK: No destructive red misuse detected in buttons/icons.")
        return

    print("WARN: Possible 'destructive red' misuse in buttons/icons:")
    for item in sorted(findings, key=lambda x: (str(x["file"]), int(x["line"]))):
        print(f"- {item['file']}:{item['line']} {item['text']}")


def main(argv: List[str]) -> int:
    parser = argparse.ArgumentParser(prog="maintainer_checks", add_help=True)
    parser.add_argument("--root", default=None)
    args = parser.parse_args(argv)

    root = Path(args.root).resolve() if args.root else (Path(__file__).resolve().parent.parent)
    template_files = _iter_component_template_files(root)
    if not template_files:
        print(f"ERROR: no components-*.md found under: {root}", file=sys.stderr)
        return 2

    hits = _find_reusable_names(template_files)
    _print_duplicate_reusable(hits)
    _print_missing_index_files(root)
    _print_unknown_hex(root, template_files)
    _print_destructive_red_misuse(template_files)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
