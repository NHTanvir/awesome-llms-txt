"""Shared loading and domain helpers for validate.py, pr_check.py, render.py and health.py."""

from __future__ import annotations

import json
import re
import tomllib
from functools import lru_cache
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent.parent
KINDS = ("docs", "product", "blog", "tool")
TOOL_KINDS = ("generator", "validator", "cms-plugin", "library")
SITE_REQUIRED = ("name", "site", "llms_txt_url", "category", "kind", "blurb")
SITE_OPTIONAL = ("llms_full_txt_url", "maintainer")
TOOL_REQUIRED = ("name", "url", "kind", "blurb", "open_source")
TOOL_OPTIONAL = ("maintainer",)
GENERATED = ("README.md", "llms.txt", "data/sites.json", "data/health.json")
GENERATED_DIRS = ("docs/",)
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
Json = dict[str, Any]


def is_generated(path: str) -> bool:
    return path in GENERATED or path.startswith(GENERATED_DIRS)


def host_of(url: str) -> str:
    return (urlsplit(url).hostname or "").lower().rstrip(".")


@lru_cache(maxsize=4)
def _suffix_rules(path: Path) -> tuple[frozenset[str], frozenset[str], frozenset[str]]:
    """(plain, wildcard, exception) rules of the ICANN and private sections."""
    plain, wild, exceptions = set(), set(), set()
    for line in path.read_text(encoding="utf-8").splitlines():
        rule = line.split()[0] if line.strip() and not line.startswith("//") else ""
        if rule.startswith("!"):
            exceptions.add(rule[1:])
        elif rule.startswith("*."):
            wild.add(rule[2:])
        elif rule:
            plain.add(rule)
    return frozenset(plain), frozenset(wild), frozenset(exceptions)


def registrable_domain(host: str, root: Path = ROOT) -> str:
    """The public suffix plus one label; "" when the host is itself a public suffix."""
    plain, wild, exceptions = _suffix_rules(root / "data" / "public_suffix_list.dat")
    labels = host.lower().rstrip(".").split(".")
    size = 1
    for i in range(len(labels)):
        name, parent = ".".join(labels[i:]), ".".join(labels[i + 1 :])
        if name in exceptions:
            size = len(labels) - i - 1
            break
        if name in plain or parent in wild:
            size = len(labels) - i
            break
    return ".".join(labels[-size - 1 :]) if len(labels) > size else ""


def read_entry(path: Path) -> tuple[Json | None, str | None]:
    label = f"{path.parent.name}/{path.name}"
    try:
        data = tomllib.loads(path.read_text(encoding="utf-8"))
    except tomllib.TOMLDecodeError as exc:
        return None, f"{label}: not valid TOML ({exc})"
    except UnicodeDecodeError:
        return None, f"{label}: not UTF-8 text"
    return {**data, "slug": path.name.removesuffix(".toml")}, None


def load_folder(folder: str, root: Path = ROOT) -> list[Json]:
    """Every entry of `entries` or `tools`, sorted by file name."""
    items = []
    for path in sorted((root / folder).glob("*.toml")):
        entry, error = read_entry(path)
        if entry is None:
            raise ValueError(error)
        items.append(entry)
    return items


def load_categories(root: Path = ROOT) -> list[Json]:
    data = tomllib.loads((root / "data" / "categories.toml").read_text(encoding="utf-8"))
    return list(data["category"])


def load_blocked(root: Path = ROOT) -> set[str]:
    lines = (root / "data" / "blocked_domains.txt").read_text(encoding="utf-8").splitlines()
    return {line.strip().lower() for line in lines if line.strip() and not line.startswith("#")}


def is_blocked(host: str, blocked: set[str]) -> bool:
    return any(host == domain or host.endswith(f".{domain}") for domain in blocked)


def load_health(root: Path = ROOT) -> Json:
    path = root / "data" / "health.json"
    if not path.exists():
        return {"checked": None, "sites": {}, "tools": {}}
    data: Json = json.loads(path.read_text(encoding="utf-8"))
    return data
