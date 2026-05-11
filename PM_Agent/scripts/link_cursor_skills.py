"""
Link skills/* -> .cursor/skills/* so Cursor discovers project skills.
Windows: directory junction (mklink /J). POSIX: symlink.
Safe to run multiple times; skips existing links/dirs.
"""
from __future__ import annotations

import os
import subprocess
import sys


def repo_root() -> str:
    return os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))


def link_cursor_skills(root: str | None = None) -> int:
    root = root or repo_root()
    skills_dir = os.path.join(root, "skills")
    cursor_skills = os.path.join(root, ".cursor", "skills")

    if not os.path.isdir(skills_dir):
        print(f"Missing: {skills_dir}", file=sys.stderr)
        return 1

    os.makedirs(cursor_skills, exist_ok=True)

    names = sorted(
        n
        for n in os.listdir(skills_dir)
        if os.path.isdir(os.path.join(skills_dir, n))
        and os.path.isfile(os.path.join(skills_dir, n, "SKILL.md"))
    )
    if not names:
        print("No skill folders with SKILL.md found.", file=sys.stderr)
        return 1

    for name in names:
        src = os.path.join(skills_dir, name)
        dst = os.path.join(cursor_skills, name)
        if os.path.lexists(dst):
            print(f"skip (exists): {dst}")
            continue
        if os.name == "nt":
            r = subprocess.run(
                ["cmd", "/c", "mklink", "/J", dst, src],
                cwd=root,
                capture_output=True,
                text=True,
            )
            if r.returncode != 0:
                print(r.stdout or "", end="")
                print(r.stderr or "", end="", file=sys.stderr)
                return r.returncode
            print(f"junction: {name}")
        else:
            os.symlink(src, dst, target_is_directory=True)
            print(f"symlink: {name}")

    print(f"Done. Cursor skills dir: {cursor_skills}")
    return 0


def main() -> int:
    return link_cursor_skills()


if __name__ == "__main__":
    raise SystemExit(main())
