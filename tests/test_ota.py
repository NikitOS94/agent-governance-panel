import json

import pytest

from agp import ota
from agp.http import PoliteClient
from tests.conftest import FakeRaw, FakeSession

COMMITS = r"api\.github\.com/repos/OpenTermsArchive/contrib-versions/commits"


@pytest.fixture
def ota_routes(fixture_text):
    return {
        COMMITS: [FakeRaw(200, fixture_text("ota_commits.json")), FakeRaw(200, "[]")],
        r"raw\.githubusercontent\.com/OpenTermsArchive/contrib-versions/aaaa": FakeRaw(
            200, "# Terms\n\nYou may not use any robot or scraper."
        ),
        r"raw\.githubusercontent\.com/OpenTermsArchive/contrib-versions/bbbb": FakeRaw(
            200, "# Terms\n\nYou may not use any robot, scraper or AI agent."
        ),
        r"contents/declarations": FakeRaw(200, json.dumps([
            {"name": "Example.json"}, {"name": "Example.history.json"}, {"name": "Other.json"}
        ])),
        r"declarations/main/declarations/Example\.json": FakeRaw(200, json.dumps({
            "name": "Example", "terms": {"Terms of Service": {"fetch": "https://example.test/tos"}}
        })),
    }


def test_list_versions_sorted_and_query(make_client, ota_routes):
    client = make_client(ota_routes)
    versions = ota.list_versions("Example", since="2024-01-01", client=client)
    assert [v.sha[:4] for v in versions] == ["aaaa", "bbbb"]
    assert versions[0].date.startswith("2024-03-02")
    assert versions[0].raw_url.endswith("/aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa/Example/Terms%20of%20Service.md")
    url, headers = client.fake_session.calls[0]
    assert "path=Example%2FTerms+of+Service.md" in url and "since=2024-01-01T00%3A00%3A00Z" in url
    assert headers["Accept"] == "application/vnd.github+json"


def test_list_services_and_declaration(make_client, ota_routes):
    client = make_client(ota_routes)
    assert ota.list_services(client=client) == ["Example", "Other"]
    assert "Terms of Service" in ota.get_declaration("Example", client=client)["terms"]


def test_rate_limit_fails_gracefully(make_client, caplog):
    client = make_client({COMMITS: FakeRaw(403, '{"message": "API rate limit exceeded"}')})
    assert ota.list_versions("Example", client=client) == []
    assert "GITHUB_TOKEN" in caplog.text


def test_unreachable_fails_gracefully(make_client):
    client = make_client({COMMITS: FakeRaw(503, "")}, max_retries=1)
    assert ota.list_versions("Example", client=client) == []
    assert ota.list_services(client=client) == []
    assert ota.get_declaration("Nope", client=client) == {}


def test_unknown_service_returns_empty(make_client):
    client = make_client({COMMITS: FakeRaw(200, "[]")})
    assert ota.list_versions("NotTracked", client=client) == []


def test_download_versions(make_client, ota_routes, tmp_path):
    client = make_client(ota_routes)
    man = ota.download_versions("Example", tmp_path, client=client, extra_columns={"platform": "ex"})
    assert len(man) == 2 and (man["error"] == "").all()
    assert "AI agent" in open(man.iloc[1]["path"], encoding="utf-8").read()


def test_token_sent_only_to_github_api(monkeypatch, tmp_path, ota_routes):
    monkeypatch.setenv("GITHUB_TOKEN", "t0ken")
    client = ota.ota_client(session=FakeSession(ota_routes), sleep=lambda s: None, cache_dir=None)
    ota.download_versions("Example", tmp_path, client=client)
    for url, headers in client.session.calls:
        if "api.github.com" in url:
            assert headers.get("Authorization") == "Bearer t0ken"
        else:
            assert "Authorization" not in headers


def test_collection_api(make_client):
    client = make_client({r"api\.example\.test/version/": FakeRaw(200, json.dumps({"content": "terms text"}))})
    assert ota.fetch_from_collection_api("https://api.example.test/", "Ex", "Terms of Service", "2025-01-01", client=client) == "terms text"
    bad = make_client({}, max_retries=0, cache=False)
    assert ota.fetch_from_collection_api("https://api.example.test", "Ex", "Terms of Service", "2025-01-01", client=bad) is None
