"""One-shot local setup: Working Spec + Cursor skill links."""
from __future__ import annotations

import argparse
import os
import shutil
import sys

from link_cursor_skills import link_cursor_skills, repo_root


def ensure_working_spec(root: str, force: bool = False) -> int:
    template = os.path.join(root, "PM_Agent", "state", "working_spec.template.json")
    target = os.path.join(root, "PM_Agent", "state", "working_spec.json")

    if not os.path.isfile(template):
        print(f"Missing: {template}", file=sys.stderr)
        return 1

    existed = os.path.isfile(target)
    if existed and not force:
        print(f"skip (exists): {target}")
        return 0

    shutil.copy2(template, target)
    action = "recreated" if existed else "created"
    print(f"{action}: {target}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Initialize PM Prototype local state for Cursor."
    )
    parser.add_argument(
        "--force-spec",
        action="store_true",
        help="Overwrite PM_Agent/state/working_spec.json from template.",
    )
    args = parser.parse_args()

    root = repo_root()
    code = ensure_working_spec(root, force=args.force_spec)
    if code != 0:
        return code

    code = link_cursor_skills(root)
    if code != 0:
        return code

    print()
    print("Ready. Next: open QUICKSTART.md and send a /talk message in Cursor Agent.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
