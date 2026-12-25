from __future__ import annotations

import subprocess
from pathlib import Path

import pytest
from conftest import site, write
from pr_check import check_pr, code_changed, main

NEW = site(name="New", site="https://new.org", llms_txt_url="https://new.org/llms.txt")


def test_valid_one_file_pr_passes(repo: Path) -> None:
    write(repo, "entries/new.org", NEW)
    assert check_pr([("A", "entries/new.org.toml")], repo) == []
    assert check_pr([("M", "tools/example-generator.toml")], repo) == []


@pytest.mark.parametrize(
    "path", ["README.md", "llms.txt", "data/sites.json", "data/health.json", "docs/what.md"]
)
def test_pr_touching_generated_file_fails(repo: Path, path: str) -> None:
    write(repo, "entries/new.org", NEW)
    problems = check_pr([("A", "entries/new.org.toml"), ("M", path)], repo)
    assert len(problems) == 1 and problems[0].startswith(f"{path} is generated after merge")


def test_one_entry_and_nothing_else(repo: Path) -> None:
    two = [("M", "entries/example.com.toml"), ("M", "tools/example-generator.toml")]
    assert check_pr(two, repo)[0].startswith("one entry per PR; this PR changes 2 files")
    mixed = [("M", "entries/example.com.toml"), ("M", "data/categories.toml")]
    assert "also changed: data/categories.toml" in check_pr(mixed, repo)[0]


def test_code_changed() -> None:
    assert code_changed([("M", "scripts/health.py")]) and code_changed([("M", "uv.lock")])
    assert not code_changed([("A", "entries/x.com.toml")])


def _git(repo: Path, *args: str) -> None:
    identity = ["-c", "user.name=t", "-c", "user.email=t@example.com"]
    subprocess.run(["git", *identity, *args], cwd=repo, check=True, capture_output=True)


def test_main_against_git_base(repo: Path) -> None:
    _git(repo, "init", "-b", "develop")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-m", "base")
    _git(repo, "checkout", "-b", "pr")
    write(repo, "entries/new.org", NEW)
    _git(repo, "add", "-A")
    _git(repo, "commit", "-m", "add")
    assert main(["--base", "develop"], repo) == 0
    write(repo, "entries/$(id)", NEW)
    _git(repo, "add", "-A")
    _git(repo, "commit", "-m", "odd name")
    assert main(["--base", "develop"], repo) == 1
    out = repo / "outputs"
    assert main(["--base", "develop", "--outputs", str(out)], repo) == 0
    assert out.read_text() == "code=false\nentries=entries/new.org.toml\n"
