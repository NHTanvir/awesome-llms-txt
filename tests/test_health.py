from __future__ import annotations

import json
from pathlib import Path

import pytest
from conftest import GOOD, SITE, answers, site, write
from health import NO_ANSWER, NO_HOST, Page, check_site, main, with_history

NOW = ["--now", "2026-12-23"]
ENTRY = {"slug": "example.com", **SITE}


def test_valid_file() -> None:
    fetch = answers(last_modified="Tue, 01 Dec 2026 00:00:00 GMT")
    assert check_site(ENTRY, fetch) == {
        "size_bytes": len(GOOD),
        "last_modified": "Tue, 01 Dec 2026 00:00:00 GMT",
        "link_count": 3,
        "state": "ok",
    }


def test_markdown_type_passes_and_html_content_type_fails() -> None:
    assert check_site(ENTRY, answers(content_type="text/markdown"))["state"] == "ok"
    for bad in ("text/html; charset=utf-8", "application/octet-stream", ""):
        result = check_site(ENTRY, answers(content_type=bad))
        assert result["state"] == "invalid" and "content type is" in result["note"]


@pytest.mark.parametrize("status", [NO_ANSWER, 403, 429, 500, 503])
def test_timeout_gives_unknown_not_broken(status: int) -> None:
    assert check_site(ENTRY, answers(status=status))["state"] == "unknown"


@pytest.mark.parametrize("status", [NO_HOST, 404, 410])
def test_missing_file_is_broken(status: int) -> None:
    assert check_site(ENTRY, answers(status=status))["state"] == "broken"


def test_redirects() -> None:
    same = answers(url="https://www.example.com/docs/llms.txt")
    assert check_site(ENTRY, same)["state"] == "ok"
    away = check_site(ENTRY, answers(url="https://example.org/llms.txt"))
    assert away["state"] == "invalid" and away["note"] == "redirects to example.org"


def test_file_that_breaks_the_format_is_invalid() -> None:
    result = check_site(ENTRY, answers("Hello\n"))
    assert result["state"] == "invalid"
    assert "not an H1" in result["note"] and "0 file-list links" in result["note"]


def test_bad_weeks_are_counted_and_unknown_keeps_the_count() -> None:
    first = with_history({"state": "invalid"}, {})
    assert first["bad_runs"] == 1
    assert with_history({"state": "broken"}, first)["bad_runs"] == 2
    assert with_history({"state": "unknown"}, first)["bad_runs"] == 1
    assert with_history({"state": "ok"}, first) == {"state": "ok"}
    assert with_history({"state": "unknown"}, {}) == {"state": "unknown"}


def test_removal_after_two_bad_weeks(repo: Path) -> None:
    report = repo / "report.md"
    args = [*NOW, "--report", str(report)]
    assert main(args, repo, answers("Hello\n")) == 1
    assert "Remove these entries" not in report.read_text()
    assert main(args, repo, answers("Hello\n")) == 1
    assert "- [ ] entries/example.com.toml (bad in 2 checks in a row)" in report.read_text()
    assert main(args, repo, answers()) == 0
    assert report.read_text() == "All entries are healthy (checked 2026-12-23).\n"


def test_health_file_holds_sites_and_tools(repo: Path) -> None:
    def fetch(url: str) -> Page:
        return answers()(url) if url.endswith("llms.txt") else Page(404, url)

    assert main(NOW, repo, fetch) == 1
    saved = json.loads((repo / "data" / "health.json").read_text())
    assert saved["checked"] == "2026-12-23"
    assert saved["sites"]["example.com"]["state"] == "ok"
    assert saved["tools"]["example-generator"]["state"] == "broken"


def test_pr_mode_checks_one_file_and_never_writes(repo: Path) -> None:
    base = "https://new.example.net"
    write(repo, "entries/example.net", site(site=base, llms_txt_url=f"{base}/llms.txt"))
    calls = []

    def fetch(url: str) -> Page:
        calls.append(url)
        return answers()(url)

    assert main(["entries/example.net.toml"], repo, fetch) == 0
    assert calls == ["https://new.example.net/llms.txt"]
    assert main(["entries/example.net.toml"], repo, answers("Hello\n")) == 1
    assert main(["entries/example.net.toml"], repo, answers(status=503)) == 0, "only a warning"
    assert not (repo / "data" / "health.json").exists()
