from __future__ import annotations

import pytest
from common import is_blocked, registrable_domain


@pytest.mark.parametrize(
    ("host", "expected"),
    [
        ("example.com", "example.com"),
        ("docs.example.com", "example.com"),
        ("WWW.Example.co.uk", "example.co.uk"),
        ("someone.github.io", "someone.github.io"),
        ("blog.someone.github.io", "someone.github.io"),
        ("storybook.js.org", "storybook.js.org"),
        ("github.io", ""),
        ("co.uk", ""),
        ("shop.example.ck", "shop.example.ck"),
        ("a.shop.example.ck", "shop.example.ck"),
        ("www.ck", "www.ck"),
        ("x.city.kawasaki.jp", "city.kawasaki.jp"),
        ("a.b.c.kawasaki.jp", "b.c.kawasaki.jp"),
        ("example.unknowntld", "example.unknowntld"),
    ],
)
def test_registrable_domain(host: str, expected: str) -> None:
    assert registrable_domain(host) == expected


def test_blocked_hosts_match_subdomains_only() -> None:
    assert is_blocked("app.vercel.app", {"vercel.app"}) and is_blocked("bit.ly", {"bit.ly"})
    assert not is_blocked("notbit.ly", {"bit.ly"})
