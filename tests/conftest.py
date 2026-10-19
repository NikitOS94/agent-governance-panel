"""Shared offline fixtures. No test in this suite touches the network:
``FakeSession`` serves canned responses and a guard fails any real request."""

from __future__ import annotations

import re
from pathlib import Path

import pytest
import requests

from agp.http import PoliteClient

FIXTURES = Path(__file__).parent / "fixtures"


class FakeRaw:
    def __init__(self, status_code: int, content: bytes | str, headers: dict | None = None):
        self.status_code = status_code
        self.content = content.encode("utf-8") if isinstance(content, str) else content
        self.headers = headers or {}


class FakeSession:
    """Routes GET requests to canned responses by regex.

    ``routes`` maps a regex to a response or to a list of responses (served
    in order, the last one repeated). Unmatched URLs return 404.
    """

    def __init__(self, routes: dict[str, object] | None = None):
        self.routes = dict(routes or {})
        self.calls: list[tuple[str, dict]] = []

    def get(self, url, headers=None, timeout=None):
        self.calls.append((url, dict(headers or {})))
        for pattern, resp in self.routes.items():
            if re.search(pattern, url):
                if isinstance(resp, list):
                    item = resp.pop(0) if len(resp) > 1 else resp[0]
                else:
                    item = resp
                if isinstance(item, Exception):
                    raise item
                return item
        return FakeRaw(404, "not found")


@pytest.fixture(autouse=True)
def no_network(monkeypatch):
    def blocked(*args, **kwargs):  # pragma: no cover - only hit on a bug
        raise AssertionError("a test tried to use the real network")

    monkeypatch.setattr(requests.Session, "request", blocked)
    monkeypatch.setattr(requests.Session, "get", blocked)


@pytest.fixture
def fixture_text():
    return lambda name: (FIXTURES / name).read_text("utf-8")


@pytest.fixture
def make_client(tmp_path):
    """Factory: PoliteClient with a fake session, no real sleeping."""

    def factory(routes, *, cache=True, robots_hosts=(), **kwargs):
        session = FakeSession(routes)
        sleeps: list[float] = []
        # frozen clock unless a test supplies one: rate-limit waits are then
        # deterministic (min_interval after every request to the same host)
        kwargs.setdefault("clock", lambda: 0.0)
        kwargs.setdefault("min_interval", 0.0)
        client = PoliteClient(
            session=session,
            sleep=sleeps.append,
            cache_dir=tmp_path / "cache" if cache else None,
            robots_hosts=robots_hosts,
            **kwargs,
        )
        client.fake_session = session  # type: ignore[attr-defined]
        client.sleeps = sleeps  # type: ignore[attr-defined]
        return client

    return factory
