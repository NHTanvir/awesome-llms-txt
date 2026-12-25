"""Fetch every llms.txt once, check it against the spec and write data/health.json.

Usage: python scripts/health.py [--no-write] [--report PATH] [--now YYYY-MM-DD]
       python scripts/health.py entries/<domain>.toml     (only these files, never writes)
Exit codes: 0 nothing to report, 1 something to report.
"""

from __future__ import annotations

import json
import sys
import urllib.error
import urllib.request
from collections.abc import Callable
from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, date, datetime
from pathlib import Path
from typing import NamedTuple

from common import ROOT, Json, host_of, load_folder, load_health, registrable_domain
from llmstxt import parse, problems

WORKERS = 24
TIMEOUT_SECONDS = 20
MAX_BYTES = 20_000_000
NO_ANSWER = 0
NO_HOST = -1
TEXT_TYPES = ("text/plain", "text/markdown")
GONE = (404, 410)
REMOVE_AFTER = 2
USER_AGENT = "awesome-llms-txt-check/0.1 (weekly llms.txt check)"


class Page(NamedTuple):
    status: int
    url: str = ""
    content_type: str = ""
    last_modified: str = ""
    body: bytes = b""


Fetch = Callable[[str], Page]


def http_fetch(url: str) -> Page:
    """GET with redirects. NO_HOST when the name does not resolve, NO_ANSWER for other failures."""
    headers = {"User-Agent": USER_AGENT, "Accept": "text/markdown, text/plain, */*;q=0.1"}
    try:
        with urllib.request.urlopen(
            urllib.request.Request(url, headers=headers), timeout=TIMEOUT_SECONDS
        ) as response:
            return Page(
                response.status,
                response.url,
                response.headers.get("Content-Type", ""),
                response.headers.get("Last-Modified", ""),
                response.read(MAX_BYTES),
            )
    except urllib.error.HTTPError as exc:
        return Page(exc.code, url)
    except urllib.error.URLError as exc:
        return Page(NO_HOST if "not known" in str(exc.reason) else NO_ANSWER, url)
    except (TimeoutError, ConnectionError, ValueError):
        return Page(NO_ANSWER, url)


def _failed(page: Page) -> Json:
    """broken only for a definite answer: 404, 410 or no such host."""
    if page.status == NO_HOST:
        return {"state": "broken", "note": "the host name does not resolve"}
    if page.status == NO_ANSWER:
        return {"state": "unknown", "note": "timeout or connection error"}
    state = "broken" if page.status in GONE else "unknown"
    return {"state": state, "note": f"HTTP {page.status}"}


def check_site(entry: Json, fetch: Fetch, root: Path = ROOT) -> Json:
    """ok, invalid (the file breaks a rule), broken (no file) or unknown (no verdict)."""
    page = fetch(entry["llms_txt_url"])
    if page.status != 200:
        return _failed(page)
    result: Json = {"size_bytes": len(page.body)}
    if page.last_modified:
        result["last_modified"] = page.last_modified
    home = registrable_domain(host_of(entry["site"]), root)
    if registrable_domain(host_of(page.url), root) != home:
        return {**result, "state": "invalid", "note": f"redirects to {host_of(page.url)}"}
    media_type = page.content_type.split(";")[0].strip().lower()
    if media_type not in TEXT_TYPES:
        note = f"content type is {media_type or 'missing'}, not text/plain or text/markdown"
        return {**result, "state": "invalid", "note": note}
    parsed = parse(page.body.decode("utf-8", errors="replace"), page.url)
    result["link_count"] = len(parsed.links)
    found = problems(parsed)
    if found:
        return {**result, "state": "invalid", "note": "; ".join(found)}
    return {**result, "state": "ok"}


def check_tool(entry: Json, fetch: Fetch) -> Json:
    page = fetch(entry["url"])
    return {"state": "ok"} if page.status == 200 else _failed(page)


def with_history(result: Json, previous: Json) -> Json:
    """Count bad weeks in a row; a week without a verdict keeps the count."""
    runs = int(previous.get("bad_runs", 0))
    if result["state"] in ("invalid", "broken"):
        return {**result, "bad_runs": runs + 1}
    return {**result, "bad_runs": runs} if result["state"] == "unknown" and runs else result


def check_all(
    sites: list[Json], tools: list[Json], fetch: Fetch, today: date, old: Json, root: Path = ROOT
) -> Json:
    with ThreadPoolExecutor(WORKERS) as pool:
        site_results = list(pool.map(lambda e: check_site(e, fetch, root), sites))
        tool_results = list(pool.map(lambda e: check_tool(e, fetch), tools))
    health: Json = {"checked": today.isoformat()}
    for key, entries, results in (("sites", sites, site_results), ("tools", tools, tool_results)):
        health[key] = {
            entry["slug"]: with_history(result, old.get(key, {}).get(entry["slug"], {}))
            for entry, result in zip(entries, results, strict=True)
        }
    return health


def report(health: Json) -> str:
    lines, remove = [], []
    for key, folder in (("sites", "entries"), ("tools", "tools")):
        for slug, info in health[key].items():
            name = f"{folder}/{slug}.toml"
            if info["state"] != "ok":
                lines.append(f"- {info['state']}: {name} ({info.get('note', '')})")
            if info.get("bad_runs", 0) >= REMOVE_AFTER:
                remove.append(f"- [ ] {name} (bad in {info['bad_runs']} checks in a row)")
    if not lines:
        return f"All entries are healthy (checked {health['checked']}).\n"
    if remove:
        lines += ["", "Remove these entries:", "", *remove]
    return "\n".join([f"llms.txt health, {health['checked']}:", "", *lines]) + "\n"


def main(argv: list[str], root: Path = ROOT, fetch: Fetch = http_fetch) -> int:
    def option(name: str) -> str | None:
        return argv[argv.index(name) + 1] if name in argv else None

    now = option("--now")
    today = date.fromisoformat(now) if now else datetime.now(UTC).date()
    only = {arg.removeprefix("./") for arg in argv if arg.endswith(".toml")}

    def selected(folder: str) -> list[Json]:
        entries = load_folder(folder, root)
        return [e for e in entries if not only or f"{folder}/{e['slug']}.toml" in only]

    old = load_health(root)
    health = check_all(selected("entries"), selected("tools"), fetch, today, old, root)
    if "--no-write" not in argv and not only:
        path = root / "data" / "health.json"
        path.write_text(json.dumps(health, indent=2) + "\n", encoding="utf-8")
    text = report(health)
    print(text, end="")
    target = option("--report")
    if target:
        Path(target).write_text(text, encoding="utf-8")
    states = {info["state"] for key in ("sites", "tools") for info in health[key].values()}
    if only:
        return 1 if states & {"invalid", "broken"} else 0
    return 0 if states <= {"ok"} else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
