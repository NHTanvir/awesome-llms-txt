"""Validate entries/*.toml and tools/*.toml without network access.

Usage: python scripts/validate.py                         (every file)
       python scripts/validate.py entries/a.com.toml      (only these files, duplicates against all)
Exit 1 and print each problem if any file fails.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

from common import (
    KINDS,
    ROOT,
    SITE_OPTIONAL,
    SITE_REQUIRED,
    SLUG,
    TOOL_KINDS,
    TOOL_OPTIONAL,
    TOOL_REQUIRED,
    Json,
    host_of,
    is_blocked,
    load_blocked,
    load_categories,
    read_entry,
    registrable_domain,
)

MAX_BLURB = 160
BOOLEANS = ("maintainer", "open_source")
SALES_WORDS = re.compile(
    r"#\s?1\b|\b(best|ultimate|leading|world[- ]class|revolutionary|game[- ]chang\w+|"
    r"cutting[- ]edge|blazing\w*|must[- ]have|unrivall?ed)\b",
    re.IGNORECASE,
)


def _check_fields(
    label: str, entry: Json, required: tuple[str, ...], optional: tuple[str, ...]
) -> list[str]:
    fields = {key: value for key, value in entry.items() if key != "slug"}
    problems = [f"{label}: missing required field '{key}'" for key in required if key not in fields]
    unknown = set(fields) - set(required) - set(optional)
    if unknown:
        problems.append(f"{label}: unknown field(s) {', '.join(sorted(unknown))}")
    for key, value in fields.items():
        if key in BOOLEANS and not isinstance(value, bool):
            problems.append(f"{label}: '{key}' must be true or false")
        elif key in required and key not in BOOLEANS and not (isinstance(value, str) and value):
            problems.append(f"{label}: '{key}' must be a non-empty string")
        elif key == "llms_full_txt_url" and not isinstance(value, str):
            problems.append(f"{label}: '{key}' must be a string")
    return problems


def _check_url(label: str, key: str, url: str, blocked: set[str]) -> list[str]:
    host = host_of(url)
    if not url.startswith("https://") or "." not in host or " " in url:
        return [f"{label}: '{key}' must be an https URL"]
    if "?" in url or "#" in url:
        return [f"{label}: '{key}' must have no query string or fragment"]
    if is_blocked(host, blocked):
        return [f"{label}: '{host}' is a shortener, preview or shared host; use your own domain"]
    return []


def _check_blurb(label: str, name: str, blurb: str) -> list[str]:
    problems = []
    if not re.match(r"^[A-Z0-9]", blurb) and not blurb.startswith(name):
        problems.append(f"{label}: blurb must start with a capital letter or a digit")
    if not blurb.endswith("."):
        problems.append(f"{label}: blurb must be one sentence that ends with a period")
    if len(blurb) > MAX_BLURB:
        problems.append(f"{label}: blurb is {len(blurb)} characters; the limit is {MAX_BLURB}")
    if "://" in blurb or "](" in blurb or "`" in blurb:
        problems.append(f"{label}: blurb must be plain text without links or code")
    sales = SALES_WORDS.search(blurb)
    if sales:
        problems.append(f"{label}: blurb is marketing copy; remove '{sales.group(0)}'")
    if re.match(rf"{re.escape(name)}(?=[\s.,!?:-])", blurb, re.IGNORECASE):
        problems.append(f"{label}: blurb must not start with the name '{name}'")
    return problems


def check_site(entry: Json, categories: set[str], blocked: set[str], root: Path) -> list[str]:
    label = f"entries/{entry['slug']}.toml"
    problems = _check_fields(label, entry, SITE_REQUIRED, SITE_OPTIONAL)
    if problems:
        return problems
    urls = {key: entry.get(key, "") for key in ("site", "llms_txt_url", "llms_full_txt_url")}
    for key, url in urls.items():
        if url:
            problems += _check_url(label, key, url, blocked)
    if problems:
        return problems
    domain = registrable_domain(host_of(entry["site"]), root)
    if entry["slug"] != domain:
        problems.append(f"{label}: rename the file to entries/{domain}.toml, the site's own domain")
    for key in ("llms_txt_url", "llms_full_txt_url"):
        if urls[key] and registrable_domain(host_of(urls[key]), root) != domain:
            problems.append(f"{label}: '{key}' must be on the same domain as 'site' ({domain})")
    if not entry["llms_txt_url"].endswith("/llms.txt"):
        problems.append(f"{label}: 'llms_txt_url' must end with /llms.txt")
    if entry["category"] not in categories:
        problems.append(f"{label}: category must be one of {', '.join(sorted(categories))}")
    if entry["kind"] not in KINDS:
        problems.append(f"{label}: kind must be one of {', '.join(KINDS)}")
    return problems + _check_blurb(label, entry["name"], entry["blurb"])


def check_tool(entry: Json, blocked: set[str]) -> list[str]:
    label = f"tools/{entry['slug']}.toml"
    problems = _check_fields(label, entry, TOOL_REQUIRED, TOOL_OPTIONAL)
    if problems:
        return problems
    if not SLUG.fullmatch(entry["slug"]):
        problems.append(f"{label}: file name must use lowercase letters, digits and hyphens")
    if entry["kind"] not in TOOL_KINDS:
        problems.append(f"{label}: kind must be one of {', '.join(TOOL_KINDS)}")
    problems += _check_url(label, "url", entry["url"], blocked)
    return problems + _check_blurb(label, entry["name"], entry["blurb"])


def _key(entry: Json, folder: str, root: Path) -> str:
    """What must be unique: the site's registrable domain, or the tool's address."""
    url = str(entry.get("site" if folder == "entries" else "url", ""))
    if folder == "entries":
        return registrable_domain(host_of(url), root)
    return url.lower().removeprefix("https://").removeprefix("www.").rstrip("/")


def validate(root: Path = ROOT, only: set[str] | None = None) -> list[str]:
    """Check every file, or only the paths in `only` (duplicates are checked against all)."""
    categories = {str(c["id"]) for c in load_categories(root)}
    blocked = load_blocked(root)
    problems: list[str] = []
    for folder in ("entries", "tools"):
        seen: dict[str, str] = {}
        for path in sorted((root / folder).glob("*.toml")):
            name = f"{folder}/{path.name}"
            selected = only is None or name in only
            entry, error = read_entry(path)
            if entry is None:
                problems += [str(error)] if selected else []
                continue
            if selected and folder == "entries":
                problems += check_site(entry, categories, blocked, root)
            elif selected:
                problems += check_tool(entry, blocked)
            key = _key(entry, folder, root)
            other = seen.setdefault(key, name) if key else name
            if other != name and (selected or other in (only or ())):
                new, old = (name, other) if selected else (other, name)
                problems.append(f"{new}: {key} is already listed in {old}; edit that file instead")
    return problems


def main(argv: list[str], root: Path = ROOT) -> int:
    only = {arg.removeprefix("./") for arg in argv} or None
    missing = [arg for arg in sorted(only or ()) if not (root / arg).exists()]
    if missing:
        print("\n".join(f"{arg}: file not found" for arg in missing))
        return 1
    problems = validate(root, only)
    for problem in problems:
        print(problem)
    total = sum(1 for folder in ("entries", "tools") for _ in (root / folder).glob("*.toml"))
    print(f"{len(only) if only else total} files checked, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
