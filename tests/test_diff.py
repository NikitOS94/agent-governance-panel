import csv

from agp import diff


def test_normalise_strips_boilerplate(fixture_text):
    paras = diff.normalise(fixture_text("tos_v1.html"))
    joined = "\n".join(paras)
    assert paras[0] == "Terms of Service"
    for junk in ("Wayback toolbar", "tracking", "cookies", "Sign in", "All rights reserved", ".x{"):
        assert junk not in joined
    assert any("robot, spider, scraper" in p for p in paras)


def test_normalise_plain_and_markdown():
    md = "# Terms\n\n**Bots** are not allowed.\n\n\nSkip to main content\n"
    assert diff.normalise(md) == ["Terms", "Bots are not allowed."]


def test_keyword_hits_categories():
    hits = diff.keyword_hits("No AI agent, bot or scraper may train models on your behalf.")
    assert {"ai", "agent", "automation", "scraping"} <= set(hits)
    assert "agent" in hits["agent"] and "on your behalf" in hits["agent"]


def test_keyword_hits_avoid_false_positives():
    assert diff.keyword_hits("We said goodbye to the bottle of wine in Spain.") == {}
    assert "ai" not in diff.keyword_hits("contact us at mail@example.ai or say ai")
    assert "ai" in diff.keyword_hits("Our AI tools")


def test_diff_versions_detects_change_add_and_edit(fixture_text):
    old = diff.normalise(fixture_text("tos_v1.html"))
    new = diff.normalise(fixture_text("tos_v2.html"))
    changes = diff.diff_versions(old, new)
    kinds = {(c.kind, (c.new or c.old)[:22]) for c in changes}
    assert ("changed", "You may not access the") in kinds
    assert ("added", "Content on the Service") in kinds
    assert ("changed", "Last updated: 20 Janua") in kinds
    assert len(changes) == 4  # unchanged paragraphs are not reported
    assert any(c.kind == "changed" and "12%" in c.new for c in changes)


def test_change_rows_keep_only_flagged(fixture_text):
    rows = diff.change_rows(fixture_text("tos_v1.html"), fixture_text("tos_v2.html"),
                            platform="example", old_date="2024-03-01", new_date="2026-01-20")
    texts = [r["new_text"] for r in rows]
    assert any("AI agent" in t for t in texts)
    assert any("train artificial intelligence" in t for t in texts)
    assert not any("commission" in t for t in texts)  # fee change is not flagged
    agent_row = next(r for r in rows if "AI agent" in r["new_text"])
    assert agent_row["change"] == "changed"
    assert "{+" in agent_row["inline_diff"] and "buy-for-me" in agent_row["terms"]
    assert agent_row["permission"] == ""  # left for the human coder

    all_rows = diff.change_rows(fixture_text("tos_v1.html"), fixture_text("tos_v2.html"), flagged_only=False)
    assert len(all_rows) > len(rows)


def test_diff_series_and_csv(fixture_text, tmp_path):
    rows = diff.diff_series(
        [("2026-01-20", fixture_text("tos_v2.html")), ("2024-03-01", fixture_text("tos_v1.html"))],
        platform="example", doc_type="terms",
    )
    assert rows[0]["change"] == "baseline" and rows[0]["new_date"] == "2024-03-01"
    out = diff.write_csv(rows, tmp_path / "flagged.csv")
    with out.open(encoding="utf-8") as fh:
        read = list(csv.DictReader(fh))
    assert list(read[0].keys()) == diff.CSV_COLUMNS and len(read) == len(rows)


def test_inline_diff():
    assert diff.inline_diff("a b c", "a x c") == "a [-b-] {+x+} c"


def test_cli(tmp_path, fixture_text, capsys):
    a, b = tmp_path / "2024-03-01.html", tmp_path / "2026-01-20.html"
    a.write_text(fixture_text("tos_v1.html"))
    b.write_text(fixture_text("tos_v2.html"))
    assert diff.main([str(a), str(b), "-o", str(tmp_path / "c.csv")]) == 0
    assert "change(s) written" in capsys.readouterr().out
