#!/usr/bin/env python3
"""Validate the task-intake OpenCode skill package.

This check uses only the Python standard library so it can run in CI and locally
without installing dependencies.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / "task-intake"
SKILL_MD = SKILL_DIR / "SKILL.md"
INDEX_JSON = ROOT / "index.json"


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


def main() -> None:
    if not SKILL_MD.is_file():
        fail(f"Missing {SKILL_MD.relative_to(ROOT)}")

    text = SKILL_MD.read_text(encoding="utf-8")
    match = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n", text, re.DOTALL)
    if not match:
        fail("SKILL.md must start with valid YAML frontmatter")

    frontmatter = match.group(1)
    for field in ("name", "description"):
        if not re.search(rf"(?m)^{field}\s*:", frontmatter):
            fail(f"SKILL.md frontmatter is missing {field!r}")

    if not re.search(r"(?m)^metadata:\s*$", frontmatter) or not re.search(
        r"(?m)^\s+version\s*:", frontmatter
    ):
        fail("SKILL.md frontmatter should include metadata.version")

    if not INDEX_JSON.is_file():
        fail("Missing index.json")

    try:
        catalog = json.loads(INDEX_JSON.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        fail(f"index.json is not valid JSON: {exc}")

    skills = catalog.get("skills")
    if not isinstance(skills, list) or not skills:
        fail("index.json must contain a non-empty skills array")

    entry = next((item for item in skills if item.get("name") == "task-intake"), None)
    if entry is None:
        fail("index.json must contain the task-intake skill entry")

    listed_files = entry.get("files")
    if not isinstance(listed_files, list) or not listed_files:
        fail("task-intake index entry must contain a files array")

    actual_files = sorted(
        path.relative_to(SKILL_DIR).as_posix()
        for path in SKILL_DIR.rglob("*")
        if path.is_file()
    )
    listed_set = set(listed_files)
    actual_set = set(actual_files)

    missing_files = sorted(listed_set - actual_set)
    unlisted_files = sorted(actual_set - listed_set)

    if missing_files:
        fail("index.json lists missing files: " + ", ".join(missing_files))
    if unlisted_files:
        fail("index.json is missing files: " + ", ".join(unlisted_files))

    referenced_paths = re.findall(
        r"`((?:references|templates)/[A-Za-z0-9_./-]+)`", text
    )
    for relative_path in referenced_paths:
        if not (SKILL_DIR / relative_path).is_file():
            fail(f"SKILL.md references missing file: {relative_path}")

    for relative_path in actual_files:
        content = (SKILL_DIR / relative_path).read_text(
            encoding="utf-8", errors="ignore"
        )
        if "C:\\Users\\alkha" in content or "C:/Users/alkha" in content:
            fail(f"Personal Windows path found in {relative_path}")

    if not (ROOT / "LICENSE").is_file():
        fail("Repository root LICENSE is missing")
    if not (SKILL_DIR / "LICENSE").is_file():
        fail("task-intake/LICENSE is missing for standalone skill copies")

    version = entry.get("version", "unknown")
    print(
        f"OK: task-intake v{version} is valid; "
        f"{len(actual_files)} files checked."
    )


if __name__ == "__main__":
    main()
