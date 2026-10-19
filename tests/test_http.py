import pytest
import requests

from agp.http import DisallowedByRobots, FetchError, build_url
from tests.conftest import FakeRaw


def test_build_url_is_stable_and_drops_none():
    assert build_url("https://x.test/a", {"b": 2, "a": 1, "c": None}) == "https://x.test/a?a=1&b=2"


def test_retries_on_503_then_succeeds(make_client):
    client = make_client({r"x\.test": [FakeRaw(503, ""), FakeRaw(503, ""), FakeRaw(200, "ok")]}, backoff=1.0)
    resp = client.get("https://x.test/page")
    assert resp.text == "ok"
    assert client.request_count == 3
    assert client.sleeps[:2] == [1.0, 2.0]  # exponential backoff


def test_honours_retry_after(make_client):
    client = make_client({r"x\.test": [FakeRaw(429, "", {"Retry-After": "30"}), FakeRaw(200, "ok")]}, backoff=1.0)
    client.get("https://x.test/page")
    assert 30.0 in client.sleeps


def test_gives_up_after_max_retries(make_client):
    client = make_client({r"x\.test": FakeRaw(500, "")}, max_retries=2)
    with pytest.raises(FetchError):
        client.get("https://x.test/page")
    assert client.request_count == 3


def test_connection_errors_are_retried(make_client):
    client = make_client({r"x\.test": [requests.ConnectionError("down"), FakeRaw(200, "ok")]})
    assert client.get("https://x.test/page").text == "ok"


def test_cache_avoids_second_request(make_client):
    client = make_client({r"x\.test": FakeRaw(200, "cached body")})
    first = client.get("https://x.test/page", {"q": 1})
    second = client.get("https://x.test/page", {"q": 1})
    assert not first.from_cache and second.from_cache
    assert second.text == "cached body"
    assert client.request_count == 1


def test_errors_are_not_cached(make_client):
    client = make_client({r"x\.test": [FakeRaw(404, ""), FakeRaw(200, "now here")]})
    assert client.get("https://x.test/p").status_code == 404
    assert client.get("https://x.test/p").text == "now here"


def test_rate_limit_waits_between_requests(make_client):
    t = [0.0]
    client = make_client({r"x\.test": FakeRaw(200, "ok")}, cache=False, min_interval=2.0, clock=lambda: t[0])
    client.get("https://x.test/1")
    t[0] = 0.5
    client.get("https://x.test/2")
    assert client.sleeps == [pytest.approx(1.5)]


def test_robots_of_archive_is_respected(make_client):
    client = make_client(
        {
            r"x\.test/robots\.txt": FakeRaw(200, "User-agent: *\nDisallow: /private\n"),
            r"x\.test": FakeRaw(200, "ok"),
        },
        robots_hosts=("x.test",),
    )
    assert client.get("https://x.test/public").text == "ok"
    with pytest.raises(DisallowedByRobots):
        client.get("https://x.test/private/page")


def test_user_agent_identifies_research_project(make_client):
    client = make_client({r"x\.test": FakeRaw(200, "ok")})
    client.get("https://x.test/")
    ua = client.fake_session.calls[0][1]["User-Agent"]
    assert "agent-governance-panel" in ua and "research" in ua
