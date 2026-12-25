from __future__ import annotations

import json
import shutil
from collections.abc import Callable
from pathlib import Path
from typing import Any

import pytest
from health import Page

ROOT = Path(__file__).resolve().parent.parent
FIXTURES = Path(__file__).resolve().parent / "fixtures"
SITE: dict[str, object] = {
    "name": "Example Docs",
    "site": "https://docs.example.com",
    "llms_txt_url": "https://docs.example.com/llms.txt",
    "category": "coding-tools",
    "kind": "docs",
    "blurb": "API reference and guides for the Example payments SDK.",
}
TOOL: dict[str, object] = {
    "name": "Example Generator",
    "url": "https://github.com/example/generator",
    "kind": "generator",
    "open_source": True,
    "blurb": "Writes llms.txt from a folder of Markdown files.",
}
GOOD = "# Example\n\n> Summary.\n\n## Docs\n\n- [A](a.md): x\n- [B](b.md)\n- [C](c.md)\n"


def site(**overrides: object) -> dict[str, object]:
    return {**SITE, **overrides}


def tool(**overrides: object) -> dict[str, object]:
    return {**TOOL, **overrides}


def write(repo: Path, name: str, data: dict[str, object]) -> Path:
    path = repo / f"{name}.toml"
    path.write_text("".join(f"{k} = {json.dumps(v)}\n" for k, v in data.items()), encoding="utf-8")
    return path


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    ignored = shutil.ignore_patterns("health.json", "sites.json")
    shutil.copytree(ROOT / "data", tmp_path / "data", ignore=ignored)
    (tmp_path / "entries").mkdir()
    (tmp_path / "tools").mkdir()
    write(tmp_path, "entries/example.com", SITE)
    write(tmp_path, "tools/example-generator", TOOL)
    return tmp_path


def answers(body: str = GOOD, **changes: Any) -> Callable[[str], Page]:
    """A fetch function that gives the same page for every address."""

    def fetch(url: str) -> Page:
        page = Page(200, url, "text/plain; charset=utf-8", "", body.encode())
        return page._replace(**changes)

    return fetch
