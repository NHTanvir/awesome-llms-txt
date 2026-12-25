"""Check what a pull request changes: generated files are off limits, one entry is validated.

Usage: python scripts/pr_check.py --base origin/develop                    (exit 1 on problems)
       python scripts/pr_check.py --base origin/develop --outputs FILE     (write step outputs)
"""

from __future__ import annotations

import os
import re
import subprocess
import sys
from pathlib import Path

from common import ROOT, is_generated
from validate import validate

CODE_PATHS = ("scripts/", "tests/", ".github/", "pyproject.toml", "uv.lock")
ENTRY = re.compile(r"(entries|tools)/[^/]+\.toml", re.DOTALL)
SAFE_ENTRY = re.compile(r"(entries|tools)/[a-z0-9.-]+\.toml")
Change = tuple[str, str]


def changed_files(base: str, root: Path = ROOT) -> list[Change]:
    """(status letter, path) for each file the PR changes compared with the merge base."""
    out = subprocess.run(
        ["git", "diff", "-z", "--name-status", "--no-renames", f"{base}...HEAD"],
        cwd=root,
        check=True,
        capture_output=True,
        text=True,
    ).stdout
    fields = out.split("\0")[:-1]
    return [(status[0], path) for status, path in zip(fields[::2], fields[1::2], strict=True)]


def is_entry(path: str) -> bool:
    return ENTRY.fullmatch(path) is not None


def code_changed(changes: list[Change]) -> bool:
    return any(path.startswith(CODE_PATHS) for _, path in changes)


def changed_entries(changes: list[Change]) -> list[str]:
    return [path for status, path in changes if is_entry(path) and status != "D"]


def check_pr(changes: list[Change], root: Path = ROOT) -> list[str]:
    problems = [
        f"{path} is generated after merge; remove your change to it and add only one file "
        "under entries/ or tools/"
        for _, path in changes
        if is_generated(path)
    ]
    entries = [path for _, path in changes if is_entry(path)]
    if entries:
        others = [p for _, p in changes if not is_entry(p) and not is_generated(p)]
        if others:
            problems.append(
                "an entry PR adds or edits one file and nothing else; also changed: "
                + ", ".join(others)
            )
        if len(entries) > 1:
            problems.append(
                f"one entry per PR; this PR changes {len(entries)} files: " + ", ".join(entries)
            )
    added = set(changed_entries(changes))
    if added:
        problems += validate(root, added)
    return problems


def main(argv: list[str], root: Path = ROOT) -> int:
    base = argv[argv.index("--base") + 1] if "--base" in argv else "origin/develop"
    changes = changed_files(base, root)
    if "--outputs" in argv:
        with open(argv[argv.index("--outputs") + 1], "a", encoding="utf-8") as out:
            out.write(f"code={'true' if code_changed(changes) else 'false'}\n")
            safe = [path for path in changed_entries(changes) if SAFE_ENTRY.fullmatch(path)]
            out.write(f"entries={' '.join(safe)}\n")
        return 0
    problems = check_pr(changes, root)
    prefix = "::error::" if os.environ.get("GITHUB_ACTIONS") == "true" else ""
    for problem in problems:
        print(f"{prefix}{problem}")
    print(f"{len(changes)} changed files, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
