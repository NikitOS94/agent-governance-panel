import pytest

from agp import robots


@pytest.fixture
def tables(fixture_text):
    return robots.agent_rules(fixture_text("robots_example.txt"), "example", "2026-10-01")


def _scope(summary, agent):
    return summary.loc[summary["agent"] == agent].iloc[0]


def test_grouped_user_agents_share_rules(tables):
    _, s = tables
    for agent in ("ClaudeBot", "anthropic-ai", "CCBot"):
        row = _scope(s, agent)
        assert row["match"] == "explicit" and row["scope"] == "full_block"


def test_groups_for_same_agent_are_merged(tables):
    rules, s = tables
    gpt = rules[rules["agent"] == "GPTBot"]
    assert set(zip(gpt["directive"], gpt["path"])) == {("disallow", "/"), ("allow", "/about")}
    assert _scope(s, "GPTBot")["scope"] == "block_with_exceptions"


def test_partial_block_for_user_fetcher(tables):
    _, s = tables
    row = _scope(s, "ChatGPT-User")
    assert row["scope"] == "partial_block" and row["n_disallow"] == 3 and not row["root_disallowed"]


def test_agent_matching_is_case_insensitive_and_crawl_delay(tables):
    _, s = tables
    row = _scope(s, "Googlebot")  # file says 'googlebot'
    assert row["match"] == "explicit" and row["scope"] == "partial_block" and row["crawl_delay"] == "1"


def test_empty_disallow_means_allowed(tables):
    _, s = tables
    assert _scope(s, "Applebot-Extended")["scope"] == "allowed"


def test_unlisted_agents_fall_back_to_wildcard(tables):
    _, s = tables
    row = _scope(s, "OAI-SearchBot")
    assert row["match"] == "wildcard" and row["scope"] == "partial_block"
    assert row["operator"] == "OpenAI" and row["purpose"] == "search"


def test_unknown_named_agents_are_included(tables):
    _, s = tables
    row = _scope(s, "NewAIBot")
    assert row["purpose"] == "unknown" and row["match"] == "explicit"


def test_content_signal_captured(tables):
    _, s = tables
    assert (s["content_signal"] == "search=yes, ai-train=no").all()


def test_permissive_file(fixture_text):
    _, s = robots.agent_rules(fixture_text("robots_permissive.txt"), agents=["GPTBot", "ClaudeBot"])
    assert list(s["scope"]) == ["allowed", "allowed"]
    assert list(s["match"]) == ["wildcard", "wildcard"]


def test_no_rules_and_html_detection():
    _, s = robots.agent_rules("<!DOCTYPE html><html><body>Not found</body></html>", agents=["GPTBot"])
    row = s.iloc[0]
    assert row["match"] == "none" and row["scope"] == "no_rules" and row["html_not_robots"]


@pytest.mark.parametrize(
    "rules,expected",
    [
        ([], "no_rules"),
        ([("disallow", "")], "allowed"),
        ([("disallow", "/")], "full_block"),
        ([("disallow", "/*")], "full_block"),
        ([("disallow", "/"), ("allow", "/")], "allowed"),
        ([("disallow", "/"), ("allow", "/help")], "block_with_exceptions"),
        ([("disallow", "/cart")], "partial_block"),
    ],
)
def test_classify_scope(rules, expected):
    assert robots.classify_scope(rules) == expected


def test_panel_from_snapshots_stacks_dates(fixture_text):
    snaps = [
        ("example", "2024-03-20", fixture_text("robots_permissive.txt"), "u1"),
        ("example", "2024-11-15", fixture_text("robots_example.txt"), "u2"),
    ]
    _, s = robots.panel_from_snapshots(snaps, agents=["GPTBot"])
    assert list(zip(s["date"], s["scope"])) == [("2024-03-20", "allowed"), ("2024-11-15", "block_with_exceptions")]


def test_cli(tmp_path, fixture_text, capsys):
    p = tmp_path / "robots.txt"
    p.write_text(fixture_text("robots_example.txt"))
    assert robots.main([str(p), "--platform", "example", "--only-named"]) == 0
    out = capsys.readouterr().out
    assert "ClaudeBot" in out and "OAI-SearchBot" not in out
