from __future__ import annotations

from pathlib import Path

import pytest
from conftest import ROOT, SITE, TOOL, site, tool, write
from validate import main, validate

E = "entries/example.com.toml"
T = "tools/example-generator.toml"


def test_seed_files_are_valid() -> None:
    assert validate(ROOT) == []


def test_fixture_files_pass(repo: Path) -> None:
    assert validate(repo) == []


@pytest.mark.parametrize("key", list(SITE))
def test_missing_required_field_fails(repo: Path, key: str) -> None:
    write(repo, "entries/example.com", {k: v for k, v in SITE.items() if k != key})
    assert validate(repo) == [f"{E}: missing required field '{key}'"]


def test_field_types(repo: Path) -> None:
    write(repo, "entries/example.com", site(rank=1, maintainer="no", blurb=""))
    assert validate(repo) == [
        f"{E}: unknown field(s) rank",
        f"{E}: 'blurb' must be a non-empty string",
        f"{E}: 'maintainer' must be true or false",
    ]
    write(repo, "entries/example.com", site(llms_full_txt_url=""))
    assert validate(repo) == []


def test_slug_must_equal_registrable_domain(repo: Path) -> None:
    (repo / E).unlink()
    for wrong in ("example", "docs.example.com", "www.example.com"):
        path = write(repo, f"entries/{wrong}", SITE)
        assert validate(repo) == [
            f"entries/{wrong}.toml: rename the file to {E}, the site's own domain"
        ]
        path.unlink()


@pytest.mark.parametrize(
    "address", ["https://www.example.com", "https://api.example.com", "https://example.com/"]
)
def test_second_entry_for_same_domain_fails(repo: Path, address: str) -> None:
    other = site(name="Other", site=address, llms_txt_url="https://example.com/llms.txt")
    write(repo, "entries/example.com.copy", other)
    problems = validate(repo, {"entries/example.com.copy.toml"})
    assert f"entries/example.com.copy.toml: example.com is already listed in {E}" in problems[-1]


def test_accounts_on_a_shared_host_are_separate_sites(repo: Path) -> None:
    for account in ("ann", "bob"):
        base = f"https://{account}.github.io"
        entry = site(name=account.title(), site=base, llms_txt_url=f"{base}/llms.txt")
        write(repo, f"entries/{account}.github.io", entry)
    assert validate(repo) == []


@pytest.mark.parametrize(
    ("changes", "message"),
    [
        ({"site": "http://docs.example.com"}, "'site' must be an https URL"),
        ({"site": "https://localhost"}, "'site' must be an https URL"),
        ({"llms_txt_url": "https://docs.example.com/llms.txt?ref=x"}, "no query string"),
        ({"llms_txt_url": "https://other.org/llms.txt"}, "must be on the same domain"),
        ({"llms_txt_url": "https://docs.example.com/llms-full.txt"}, "must end with /llms.txt"),
        ({"llms_full_txt_url": "https://cdn.example.net/llms-full.txt"}, "on the same domain"),
        ({"category": "misc"}, "category must be one of"),
        ({"kind": "shop"}, "kind must be one of docs, product, blog, tool"),
        ({"blurb": "the docs."}, "start with a capital letter"),
        ({"blurb": "The docs"}, "ends with a period"),
        ({"blurb": "D" * 160 + "."}, "161 characters; the limit is 160"),
        ({"blurb": "The world-class payments SDK."}, "marketing copy; remove 'world-class'"),
        ({"blurb": "Example Docs: the SDK."}, "must not start with the name"),
    ],
)
def test_site_rules(repo: Path, changes: dict[str, object], message: str) -> None:
    write(repo, "entries/example.com", site(**changes))
    problems = validate(repo)
    assert len(problems) == 1 and message in problems[0]


def test_preview_hosts_are_blocked(repo: Path) -> None:
    base = "https://my-app.vercel.app"
    write(repo, "entries/my-app.vercel.app", site(site=base, llms_txt_url=f"{base}/llms.txt"))
    assert "'my-app.vercel.app' is a shortener, preview or shared host" in validate(repo)[0]


def test_tool_rules(repo: Path) -> None:
    write(repo, "tools/example-generator", {k: v for k, v in TOOL.items() if k != "open_source"})
    assert validate(repo) == [f"{T}: missing required field 'open_source'"]
    write(repo, "tools/example-generator", tool(kind="website"))
    assert "kind must be one of generator, validator, cms-plugin, library" in validate(repo)[0]
    write(repo, "tools/example-generator", TOOL)
    write(repo, "tools/copy", tool(name="Copy", url="https://GitHub.com/Example/Generator/"))
    assert "already listed in tools/copy.toml" in validate(repo)[0]
    write(repo, "tools/Bad_Name", tool(url="https://example.org/x"))
    assert "file name must use lowercase" in " ".join(validate(repo, {"tools/Bad_Name.toml"}))


def test_main(repo: Path, capsys: pytest.CaptureFixture[str]) -> None:
    assert main([E], repo) == 0
    assert "1 files checked, 0 problems" in capsys.readouterr().out
    assert main(["entries/none.toml"], repo) == 1
    (repo / "entries" / "bad.toml").write_text("name = \n", encoding="utf-8")
    assert main(["entries/bad.toml"], repo) == 1
    assert "entries/bad.toml: not valid TOML" in capsys.readouterr().out
