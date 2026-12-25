from __future__ import annotations

import pytest
from conftest import FIXTURES
from llmstxt import main, parse, problems

URL = "https://example.com/llms.txt"


def fixture(name: str) -> str:
    return (FIXTURES / name).read_text(encoding="utf-8")


def test_mock_example_from_the_spec() -> None:
    parsed = parse(fixture("spec-mock.txt"), URL)
    assert parsed.titles == ["Title"] and parsed.starts_with_title
    assert parsed.summary == "Optional description goes here"
    assert parsed.sections == ["Section name", "External resources"]
    assert [(link.name, link.url, link.notes) for link in parsed.links] == [
        ("Link title", "https://example.com/docs/page.md", "Optional link details"),
        ("External title", "https://other.example/guide.md", ""),
    ]


def test_fasthtml_example_from_the_spec_is_valid() -> None:
    parsed = parse(fixture("spec-fasthtml.txt"), "https://www.fastht.ml/docs/llms.txt")
    assert problems(parsed) == []
    assert len(parsed.links) == 4, "the two notes before the first H2 are not links"
    assert parsed.links[0].url == (
        "https://www.fastht.ml/docs/tutorials/quickstart_for_web_devs.md"
    )
    assert parsed.links[3].section == "Reference"


def test_base_url_resolves_relative_links() -> None:
    body = "# T\n\nBase URL: https://example.com/docs\n\n## S\n\n- [A](a.md)\n- [B](/b.md)\n"
    assert [link.url for link in parse(body, URL).links] == [
        "https://example.com/docs/a.md",
        "https://example.com/b.md",
    ]
    without = "# T\n\n## S\n\n- [A](a.md)\n"
    assert parse(without, "https://x.org/guide/llms.txt").links[0].url == "https://x.org/guide/a.md"


@pytest.mark.parametrize(
    ("body", "ok"),
    [
        ("# Name\n", True),
        ("\ufeff# Name\n", True),
        ("\n\n# Name\n", True),
        ("Text\n\n# Name\n", False),
        ("---\ntitle: x\n---\n\n# Name\n", False),
        ("<!-- built --># Name\n", False),
        ("#Name\n", False),
        ("#\n", False),
        ("## Name\n", False),
        ("```\n# Name\n```\n", False),
        ("", False),
    ],
)
def test_h1_required_on_first_non_empty_line(body: str, ok: bool) -> None:
    found = problems(parse(body, URL), min_links=0)
    assert (found == []) is ok


def test_second_h1_fails_but_code_blocks_do_not_count() -> None:
    assert "2 H1 headings" in problems(parse("# A\n\n# B\n", URL), 0)[0]
    for fence in ("```", "~~~~"):
        body = f"# A\n\n{fence}sh\n# a comment\n- [x](y)\n{fence}\n"
        assert problems(parse(body, URL), 0) == []


def test_only_links_below_an_h2_count() -> None:
    items = "- [A](a)\n- [B](b)\n- [C](c)\n"
    assert "0 file-list links" in problems(parse(f"# T\n\n{items}", URL))[0]
    assert "0 file-list links" in problems(parse(f"# T\n\n### Sub\n\n{items}", URL))[0]
    assert problems(parse(f"# T\n\n## S\n\n{items}", URL)) == []
    assert "2 file-list links" in problems(parse("# T\n\n## S\n\n- [A](a)\n- [B](b)\n", URL))[0]


@pytest.mark.parametrize(
    ("line", "expected"),
    [
        ("- [A](a.md): notes: more", ("A", "https://example.com/a.md", "notes: more")),
        ("* [A](a.md)", ("A", "https://example.com/a.md", "")),
        ("  - [A [b]](a.md)", ("A [b]", "https://example.com/a.md", "")),
        (r"- [A \[b\]](a.md)", ("A [b]", "https://example.com/a.md", "")),
        ("- [A](a_(b).md)", ("A", "https://example.com/a_(b).md", "")),
        ('- [A](a.md "title"): n', ("A", "https://example.com/a.md", "n")),
        ("- [A](<a.md>)", ("A", "https://example.com/a.md", "")),
    ],
)
def test_link_forms(line: str, expected: tuple[str, str, str]) -> None:
    link = parse(f"# T\n\n## S\n\n{line}\n", URL).links[0]
    assert (link.name, link.url, link.notes) == expected


@pytest.mark.parametrize(
    "line",
    ["- A: https://x.org", "- [A](a.md) - notes", "[A](a.md)", "- **[A](a.md)**", "1. [A](a)"],
)
def test_other_forms_are_not_file_list_links(line: str) -> None:
    assert parse(f"# T\n\n## S\n\n{line}\n", URL).links == []


def test_summary_may_span_lines_and_h1_may_have_closing_marks() -> None:
    parsed = parse("# T ##\n\n> One\n> two\n\nText\n\n> Not this\n", URL)
    assert parsed.titles == ["T"] and parsed.summary == "One two"


def test_main(capsys: pytest.CaptureFixture[str]) -> None:
    assert main([str(FIXTURES / "spec-fasthtml.txt")]) == 0
    assert main([str(FIXTURES / "spec-mock.txt")]) == 1
    assert "problem: 2 file-list links" in capsys.readouterr().out
