from datetime import datetime

import pytest

from agp import wayback
from tests.conftest import FakeRaw


@pytest.fixture
def cdx_client(make_client, fixture_text):
    robots = fixture_text("robots_example.txt")
    return make_client(
        {
            r"web\.archive\.org/robots\.txt": FakeRaw(200, "User-agent: *\nDisallow: /save/\n"),
            r"/cdx/search/cdx": FakeRaw(200, fixture_text("cdx_response.json")),
            r"/web/\d+id_/": FakeRaw(200, robots, {"Content-Type": "text/plain; charset=utf-8"}),
        },
        robots_hosts=("web.archive.org",),
    )


def test_list_snapshots_parses_cdx_and_builds_query(cdx_client):
    snaps = wayback.list_snapshots("https://www.example-market.test/robots.txt", "2024-01-01", "2025-06-30", client=cdx_client)
    assert len(snaps) == 5
    assert snaps[0].timestamp == "20240105120000"
    assert snaps[0].datetime == datetime(2024, 1, 5, 12, 0)
    assert snaps[0].raw_url == "https://web.archive.org/web/20240105120000id_/https://www.example-market.test/robots.txt"
    cdx_url = next(u for u, _ in cdx_client.fake_session.calls if "/cdx/" in u)
    assert "from=20240101" in cdx_url and "to=20250630" in cdx_url
    assert "collapse=digest" in cdx_url and "filter=statuscode%3A200" in cdx_url


def test_empty_cdx_response(make_client):
    client = make_client({r"/cdx/": FakeRaw(200, "")})
    assert wayback.list_snapshots("https://a.test/", client=client) == []


@pytest.mark.parametrize(
    "freq,months", [("1M", 1), ("3M", 3), ("6M", 6), ("1Q", 3), ("1Y", 12), ("12M", 12)]
)
def test_parse_freq(freq, months):
    assert wayback.parse_freq(freq) == months


@pytest.mark.parametrize("bad", ["5M", "weekly", "0M", ""])
def test_parse_freq_rejects(bad):
    with pytest.raises(ValueError):
        wayback.parse_freq(bad)


def test_period_labels():
    d = datetime(2024, 8, 15)
    assert wayback.period_label(d, 1) == "2024-08"
    assert wayback.period_label(d, 3) == "2024Q3"
    assert wayback.period_label(d, 6) == "2024H2"
    assert wayback.period_label(d, 12) == "2024"


def test_sample_half_yearly_keeps_last_per_period(fixture_text):
    import json

    snaps = wayback.parse_cdx_json(json.loads(fixture_text("cdx_response.json")))
    sampled = wayback.sample_snapshots(snaps, "6M")
    assert [(lbl, s.timestamp) for lbl, s in sampled] == [
        ("2024H1", "20240320083000"),
        ("2024H2", "20241115090000"),
        ("2025H1", "20250210110000"),
    ]
    first = wayback.sample_snapshots(snaps, "6M", pick="first")
    assert first[0][1].timestamp == "20240105120000"


def test_download_sampled_writes_files_and_manifest(cdx_client, tmp_path):
    man = wayback.download_sampled(
        "https://www.example-market.test/robots.txt", "2024-01-01", "2025-12-31", tmp_path,
        freq="6M", client=cdx_client, extra_columns={"platform": "example"},
    )
    assert list(man["period"]) == ["2024H1", "2024H2", "2025H1"]
    assert (man["error"] == "").all()
    for p in man["path"]:
        assert "GPTBot" in open(p, encoding="utf-8").read()
    # second run: files exist, nothing re-downloaded
    before = cdx_client.request_count
    wayback.download_sampled(
        "https://www.example-market.test/robots.txt", "2024-01-01", "2025-12-31", tmp_path,
        freq="6M", client=cdx_client,
    )
    assert cdx_client.request_count == before  # CDX query served from cache too


def test_download_failure_is_recorded_not_raised(make_client, fixture_text, tmp_path):
    client = make_client(
        {r"/cdx/": FakeRaw(200, fixture_text("cdx_response.json")), r"/web/": FakeRaw(404, "")},
        max_retries=0,
    )
    man = wayback.download_sampled("https://www.example-market.test/robots.txt", None, None, tmp_path, client=client)
    assert len(man) == 3 and (man["error"] != "").all()
