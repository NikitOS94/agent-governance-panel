from pathlib import Path

import pytest

from agp import collect, wayback
from agp.config import DOC_TYPES, load_platforms, urls_to_verify
from agp.http import PoliteClient
from tests.conftest import FakeRaw, FakeSession

ROOT = Path(__file__).resolve().parent.parent


def test_platforms_yaml_has_20_pilot_platforms():
    plats = load_platforms(ROOT / "platforms.yaml")
    assert len(plats) == 20
    for p in plats.values():
        assert p.owner and p.docs("terms") and p.docs("robots"), p.id
        for d in p.documents:
            assert d.url.startswith("https://") and d.doc_type in DOC_TYPES
        for d in p.docs("robots"):
            assert d.url.endswith("/robots.txt")


def test_verify_flags_are_loaded():
    plats = load_platforms(ROOT / "platforms.yaml")
    assert urls_to_verify(plats)
    assert not any(d.verify for d in plats["reddit"].docs("robots"))


def test_dry_run_lists_urls(capsys):
    assert collect.main(["--platform", "reddit", "--dry-run"]) == 0
    out = capsys.readouterr().out
    assert "https://www.reddit.com/robots.txt" in out and "[verify]" in out


def test_unknown_platform_errors():
    with pytest.raises(SystemExit):
        collect.main(["--platform", "myspace", "--dry-run"])


def test_collect_platform_end_to_end_offline(tmp_path, fixture_text):
    cfg = tmp_path / "platforms.yaml"
    cfg.write_text(
        """
platforms:
  example:
    name: Example
    owner: Example Inc.
    sector: marketplace
    terms: https://www.example-market.test/terms
    robots: https://www.example-market.test/robots.txt
    open_terms_archive: {service: Example, collection: contrib}
"""
    )
    cdx_robots = fixture_text("cdx_response.json")
    cdx_terms = cdx_robots.replace("robots.txt", "terms").replace("text/plain", "text/html")
    routes = {
        r"web\.archive\.org/robots\.txt": FakeRaw(200, "User-agent: *\nDisallow: /save/\n"),
        r"/cdx/.*robots\.txt": FakeRaw(200, cdx_robots),
        r"/cdx/.*terms": FakeRaw(200, cdx_terms),
        r"/web/2024032\d+id_/.*robots": FakeRaw(200, fixture_text("robots_permissive.txt")),
        r"/web/\d+id_/.*robots": FakeRaw(200, fixture_text("robots_example.txt")),
        r"/web/2024\d+id_/.*terms": FakeRaw(200, fixture_text("tos_v1.html")),
        r"/web/2025\d+id_/.*terms": FakeRaw(200, fixture_text("tos_v2.html")),
        r"api\.github\.com": FakeRaw(403, "rate limited"),  # OTA must fail gracefully
    }
    client = PoliteClient(session=FakeSession(routes), sleep=lambda s: None, cache_dir=tmp_path / "c",
                          robots_hosts=("web.archive.org",))
    ota_http = PoliteClient(session=FakeSession(routes), sleep=lambda s: None, cache_dir=None)
    res = collect.collect_platform(
        "example", since="2024-01-01", until="2025-12-31", freq="6M", out_dir=tmp_path / "out",
        doc_types=list(DOC_TYPES), use_ota=True, ota_types=["Terms of Service"], config=str(cfg),
        client=client, ota_http=ota_http,
    )
    out = tmp_path / "out" / "example"
    for name in ("wayback_manifest.csv", "robots_rules.csv", "robots_summary.csv", "flagged_changes.csv"):
        assert (out / name).exists(), name
    s = res["robots_summary"]
    gpt = s[s["agent"] == "GPTBot"].sort_values("date")
    assert list(gpt["scope"]) == ["allowed", "block_with_exceptions", "block_with_exceptions"]
    flagged = res["flagged_changes"]
    assert (flagged["change"] == "changed").any()
    assert flagged["new_text"].str.contains("AI agent").any()
    assert res["ota_manifest"].empty  # OTA failed gracefully


def test_freq_validated_before_network():
    with pytest.raises(ValueError):
        collect.main(["--platform", "reddit", "--freq", "5M", "--dry-run"])


@pytest.mark.parametrize(
    "display,pid",
    [
        ("Meta (Facebook/Instagram/WhatsApp)", "meta"),
        ("Financial Times", "ft"),
        ("The Guardian", "guardian"),
        ("Booking.com", "booking"),
        ("Google Search", "google_search"),
        ("eBay", "ebay"),
        ("Twitter", "x"),
        ("Some New Site", "somenewsite"),
    ],
)
def test_canonical_platform_aliases(display, pid):
    from agp.config import canonical_platform

    assert canonical_platform(display) == pid


def test_reliability_aligns_display_names(tmp_path):
    from agp import reliability

    a, b = tmp_path / "a.csv", tmp_path / "b.csv"
    a.write_text("platform,role,permission\nMeta,proxy,block\nThe Guardian,SUBSTITUTE,open\n")
    b.write_text("platform,role,permission\nMeta (Facebook/Instagram/WhatsApp),PROXY,block\nguardian,substitute,licence\n")
    r = reliability.report([a, b], "permission")
    assert r["units"] == 2 and r["pairable_units"] == 2
