"""Parser for the llms.txt format, spec v2.1 (https://llmstxt.org, read 2026-12-23).

Usage: python scripts/llmstxt.py FILE [URL]     (print what a local file contains)
"""

from __future__ import annotations

import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from urllib.parse import urljoin

SPEC_VERSION = "2.1"
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})")
HEADING = re.compile(r"^ {0,3}(#{1,6})(?:[ \t]+(.*?))?(?:[ \t]+#+)?[ \t]*$")
BASE_URL = re.compile(r"^Base URL:[ \t]*<?(https?://[^\s>]+)>?[ \t]*$", re.IGNORECASE)
LINK_ITEM = re.compile(
    r"^\s*[-*+][ \t]+"
    r"\[((?:\\.|[^\[\]\\]|\[[^\[\]]*\])+)\]"
    r"\((<[^<>]+>|(?:[^()\s]|\([^()\s]*\))+)(?:[ \t]+(?:\"[^\"]*\"|'[^']*'))?\)"
    r"[ \t]*(?::[ \t]*(.*))?$"
)


@dataclass(frozen=True)
class Link:
    name: str
    url: str
    notes: str
    section: str


@dataclass
class LlmsTxt:
    """What a file contains. `titles` holds every H1; a valid file has exactly one."""

    titles: list[str] = field(default_factory=list)
    starts_with_title: bool = False
    summary: str = ""
    base_url: str = ""
    sections: list[str] = field(default_factory=list)
    links: list[Link] = field(default_factory=list)


def _unescape(text: str) -> str:
    return re.sub(r"\\([\[\]()\\`*_])", r"\1", text).strip()


def _content_lines(text: str) -> list[str]:
    """Lines outside fenced code blocks; code lines become empty."""
    lines, fence = [], ""
    for line in text.splitlines():
        match = FENCE.match(line)
        if fence:
            if match and match.group(1).startswith(fence) and not line.strip(" `~"):
                fence = ""
            lines.append("")
        elif match:
            fence = match.group(1)
            lines.append("")
        else:
            lines.append(line)
    return lines


def _summary(lines: list[str]) -> str:
    """The first blockquote before any H2."""
    quote: list[str] = []
    for line in lines:
        if line.lstrip().startswith(">"):
            quote.append(line.lstrip()[1:].strip())
        elif quote or line.startswith("## "):
            break
    return " ".join(filter(None, quote))


def parse(text: str, url: str) -> LlmsTxt:
    """Parse the text of an llms.txt file that was fetched from `url`."""
    result = LlmsTxt()
    text = text.removeprefix("\ufeff")
    lines = _content_lines(text)
    first = next((line for line in text.splitlines() if line.strip()), "")
    opening = HEADING.match(first)
    result.starts_with_title = bool(
        opening and len(opening.group(1)) == 1 and (opening.group(2) or "").strip()
    )
    result.summary = _summary(lines)
    raw: list[tuple[str, str, str, str]] = []
    for line in lines:
        heading = HEADING.match(line)
        title = (heading.group(2) or "").strip() if heading else ""
        if heading and len(heading.group(1)) == 1:
            result.titles.append(title)
        elif heading and len(heading.group(1)) == 2:
            result.sections.append(title)
        elif not result.sections:
            base = BASE_URL.match(line.strip())
            if base and not result.base_url:
                result.base_url = base.group(1).rstrip("/") + "/"
        elif item := LINK_ITEM.match(line):
            raw.append((item.group(1), item.group(2), item.group(3) or "", result.sections[-1]))
    base_url = result.base_url or url
    result.links = [
        Link(_unescape(name), urljoin(base_url, target.strip("<>")), notes.strip(), section)
        for name, target, notes, section in raw
    ]
    return result


def problems(parsed: LlmsTxt, min_links: int = 3) -> list[str]:
    """Why a file is not valid. The link minimum is a rule of this list, not of the spec."""
    found = []
    if not parsed.starts_with_title:
        found.append("the first non-empty line is not an H1 ('# Name')")
    if len(parsed.titles) > 1:
        found.append(f"{len(parsed.titles)} H1 headings; the spec allows one")
    if len(parsed.links) < min_links:
        found.append(
            f"{len(parsed.links)} file-list links ('- [name](url): notes' below an H2); "
            f"this list needs {min_links}"
        )
    return found


def main(argv: list[str]) -> int:
    path = Path(argv[0])
    url = argv[1] if len(argv) > 1 else "https://example.com/llms.txt"
    parsed = parse(path.read_text(encoding="utf-8"), url)
    print(f"title: {', '.join(parsed.titles) or '-'}")
    print(f"summary: {parsed.summary or '-'}")
    print(f"sections: {len(parsed.sections)}, links: {len(parsed.links)}")
    for problem in problems(parsed):
        print(f"problem: {problem}")
    return 1 if problems(parsed) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
