from __future__ import annotations

import json
from pathlib import Path

import pytest
from common import ROOT, load_folder
from conftest import SITE, TOOL, site, tool, write
from llmstxt import parse, problems
from render import main, outputs, site_item, size_text, tool_item

HEALTH: dict[str, object] = {
    "checked": "2026-12-23",
    "sites": {"example.com": {"state": "ok", "size_bytes": 12345, "link_count": 40}},
    "tools": {},
}
EMPTY: dict[str, object] = {"checked": None, "sites": {}, "tools": {}}


def test_site_item() -> None:
    entry = {"slug": "example.com", **site(llms_full_txt_url="https://docs.example.com/f.txt")}
    assert site_item(entry, HEALTH) == (
        "- [Example Docs](https://docs.example.com) - API reference and guides for the Example "
        "payments SDK. [llms.txt](https://docs.example.com/llms.txt), 12 KB, 40 links, "
        "[llms-full.txt](https://docs.example.com/f.txt)."
    )
    bad = {**HEALTH, "sites": {"example.com": {"state": "invalid"}}}
    assert site_item({**entry, "maintainer": True}, bad).endswith("**invalid**, (maintainer).")


def test_unknown_is_not_shown_as_a_fault() -> None:
    entry = {"slug": "example.com", **SITE}
    line = site_item(entry, {**HEALTH, "sites": {"example.com": {"state": "unknown"}}})
    assert "unknown" not in line


def test_tool_item() -> None:
    assert tool_item({"slug": "t", **TOOL}, EMPTY).endswith("Markdown files. Open source.")
    closed = {"slug": "t", **tool(open_source=False)}
    assert tool_item(closed, EMPTY).endswith("Closed source.")


@pytest.mark.parametrize(
    ("size", "text"), [(632, "632 bytes"), (12345, "12 KB"), (2_340_000, "2.3 MB")]
)
def test_size_text(size: int, text: str) -> None:
    assert size_text(size) == text


def test_own_llms_txt_passes_our_check() -> None:
    text = outputs(ROOT)[ROOT / "llms.txt"]
    parsed = parse(text, "https://example.com/llms.txt")
    assert problems(parsed) == []
    assert len(parsed.links) == len(load_folder("entries")) + len(load_folder("tools"))


def test_readme_sections(repo: Path) -> None:
    readme = outputs(repo)[repo / "README.md"]
    assert "**1 site and 1 tool**." in readme
    assert "- [Tools for llms.txt](#tools-for-llmstxt)" in readme
    assert readme.index("## Developer Tools") < readme.index("### Generators")
    assert "### Validators" not in readme


def test_sites_json(repo: Path) -> None:
    (repo / "data" / "health.json").write_text(json.dumps(HEALTH))
    data = json.loads(outputs(repo)[repo / "data" / "sites.json"])
    row = data["sites"][0]
    assert (row["domain"], row["health"], row["size_bytes"]) == ("example.com", "ok", 12345)
    assert row["llms_full_txt_url"] is None and row["checked"] == "2026-12-23"


def test_sites_page_and_guides(repo: Path) -> None:
    files = outputs(repo)
    page = files[repo / "docs" / "sites-with-llms-txt.md"]
    assert "| [Example Docs](https://docs.example.com/llms.txt) | docs |" in page
    assert "Edit that file" in files[repo / "docs" / "what-is-llms-txt.md"]


def test_check_flag(repo: Path) -> None:
    assert main([], repo) == 0 and main(["--check"], repo) == 0
    write(repo, "entries/example.com", site(blurb="Guides."))
    assert main(["--check"], repo) == 1
