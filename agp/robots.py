"""Parse robots.txt snapshots and extract rules for AI crawlers and agents.

Parsing follows RFC 9309 (Robots Exclusion Protocol):

- one or more consecutive ``User-agent`` lines open a group, and the rules
  that follow apply to every agent in it;
- groups naming the same agent are merged;
- a crawler obeys the group that names its product token (matched without
  regard to case); if none does, it falls back to the ``*`` group;
- an empty ``Disallow:`` allows everything.

On top of the standard, Cloudflare-style ``Content-Signal`` lines
(e.g. ``Content-Signal: search=yes, ai-train=no``) are captured, because
they express AI-specific preferences that plain Allow/Disallow cannot.

Two tidy outputs are produced:

``rules_table``    one row per (platform, date, agent, rule)
``summary_table``  one row per (platform, date, agent) with a scope label:
                   ``full_block`` (Disallow: /), ``block_with_exceptions``
                   (Disallow: / plus Allow carve-outs), ``partial_block``
                   (some paths disallowed), ``allowed``, ``no_rules``
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Iterable

import pandas as pd

# Product token -> (operator, purpose). Purpose is a hint for mapping a
# crawler to the codebook's roles:
#   training     -> SUBSTITUTE (model training corpora)
#   search       -> SUBSTITUTE (AI search / answer indexes)
#   user_fetch   -> PROXY (fetches a page because a user asked an assistant)
#   search_index -> classic web search (baseline, not an AI agent)
#   control      -> opt-out token without its own crawler (e.g. Google-Extended)
KNOWN_AGENTS: dict[str, tuple[str, str]] = {
    "GPTBot": ("OpenAI", "training"),
    "OAI-SearchBot": ("OpenAI", "search"),
    "ChatGPT-User": ("OpenAI", "user_fetch"),
    "ChatGPT Agent": ("OpenAI", "user_fetch"),
    "ClaudeBot": ("Anthropic", "training"),
    "Claude-SearchBot": ("Anthropic", "search"),
    "Claude-User": ("Anthropic", "user_fetch"),
    "anthropic-ai": ("Anthropic", "training"),
    "Claude-Web": ("Anthropic", "user_fetch"),
    "PerplexityBot": ("Perplexity", "search"),
    "Perplexity-User": ("Perplexity", "user_fetch"),
    "Google-Extended": ("Google", "control"),
    "Google-CloudVertexBot": ("Google", "training"),
    "Googlebot": ("Google", "search_index"),
    "Bingbot": ("Microsoft", "search_index"),
    "Applebot": ("Apple", "search_index"),
    "Applebot-Extended": ("Apple", "control"),
    "Meta-ExternalAgent": ("Meta", "training"),
    "Meta-ExternalFetcher": ("Meta", "user_fetch"),
    "FacebookBot": ("Meta", "training"),
    "CCBot": ("Common Crawl", "training"),
    "Bytespider": ("ByteDance", "training"),
    "Amazonbot": ("Amazon", "search"),
    "DuckAssistBot": ("DuckDuckGo", "search"),
    "MistralAI-User": ("Mistral", "user_fetch"),
    "cohere-ai": ("Cohere", "training"),
    "Diffbot": ("Diffbot", "training"),
    "YouBot": ("You.com", "search"),
    "Timpibot": ("Timpi", "training"),
    "omgili": ("Webz.io", "training"),
}

_LINE_RE = re.compile(r"^\s*([A-Za-z-]+)\s*:\s*(.*?)\s*$")


@dataclass
class Group:
    agents: list[str] = field(default_factory=list)
    rules: list[tuple[str, str]] = field(default_factory=list)  # (allow|disallow, path)
    crawl_delay: str | None = None


@dataclass
class RobotsFile:
    groups: list[Group]
    sitemaps: list[str]
    content_signals: list[str]
    looks_like_html: bool = False

    def group_for(self, agent: str) -> tuple[str, list[tuple[str, str]], str | None]:
        """Return (match, rules, crawl_delay) for ``agent``.

        ``match`` is ``"explicit"`` if a group names the agent, ``"wildcard"``
        if the ``*`` group applies, and ``"none"`` if neither exists.
        """
        token = agent.lower()
        explicit = [g for g in self.groups if token in (a.lower() for a in g.agents)]
        if explicit:
            rules = [r for g in explicit for r in g.rules]
            delay = next((g.crawl_delay for g in explicit if g.crawl_delay), None)
            return "explicit", rules, delay
        star = [g for g in self.groups if "*" in g.agents]
        if star:
            rules = [r for g in star for r in g.rules]
            delay = next((g.crawl_delay for g in star if g.crawl_delay), None)
            return "wildcard", rules, delay
        return "none", [], None

    def named_agents(self) -> list[str]:
        seen: dict[str, None] = {}
        for g in self.groups:
            for a in g.agents:
                if a != "*":
                    seen.setdefault(a, None)
        return list(seen)


def parse_robots(text: str) -> RobotsFile:
    """Parse robots.txt text into groups (RFC 9309 grouping rules)."""
    groups: list[Group] = []
    sitemaps: list[str] = []
    signals: list[str] = []
    current: Group | None = None
    last_was_agent = False
    head = text.lstrip()[:200].lower()
    looks_like_html = head.startswith("<!doctype html") or head.startswith("<html")

    for raw_line in text.splitlines():
        line = raw_line.split("#", 1)[0].strip().lstrip("﻿")
        if not line:
            continue
        m = _LINE_RE.match(line)
        if not m:
            continue
        key, value = m.group(1).lower(), m.group(2)
        if key == "user-agent":
            if current is None or not last_was_agent:
                current = Group()
                groups.append(current)
            current.agents.append(value.strip())
            last_was_agent = True
            continue
        last_was_agent = False
        if key == "sitemap":
            sitemaps.append(value)
        elif key == "content-signal":
            signals.append(value)
        elif current is None:
            continue  # rule before any user-agent line: ignored per RFC 9309
        elif key in ("allow", "disallow"):
            current.rules.append((key, value))
        elif key == "crawl-delay":
            current.crawl_delay = value
    return RobotsFile(groups, sitemaps, signals, looks_like_html)


def classify_scope(rules: list[tuple[str, str]]) -> str:
    """Summarise a rule list as a scope label (see module docstring)."""
    if not rules:
        return "no_rules"
    disallows = [p for k, p in rules if k == "disallow" and p]
    allows = [p for k, p in rules if k == "allow" and p]
    if not disallows:
        return "allowed"
    root = ("/", "/*")
    if any(p in root for p in disallows):
        if any(p in root for p in allows):
            # Allow: / and Disallow: / are equally specific; RFC 9309 says the
            # allow rule wins, so only the longer disallow paths bite.
            return "partial_block" if any(p not in root for p in disallows) else "allowed"
        # Root blocked; any Allow lines are carve-outs from a site-wide block.
        return "full_block" if not allows else "block_with_exceptions"
    return "partial_block"


def agent_rules(
    text: str,
    platform: str = "",
    date: str = "",
    agents: Iterable[str] | None = None,
    source_url: str = "",
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Return ``(rules_table, summary_table)`` for one robots.txt snapshot.

    ``agents`` defaults to :data:`KNOWN_AGENTS` plus any other agent named in
    the file, so newly appearing crawlers are not missed.
    """
    parsed = parse_robots(text)
    wanted = list(agents) if agents is not None else list(KNOWN_AGENTS)
    lower_wanted = {a.lower() for a in wanted}
    if agents is None:
        wanted += [a for a in parsed.named_agents() if a.lower() not in lower_wanted]

    rule_rows, summary_rows = [], []
    signals = " | ".join(parsed.content_signals)
    for agent in wanted:
        match, rules, delay = parsed.group_for(agent)
        operator, purpose = KNOWN_AGENTS.get(agent, ("", "unknown"))
        base = {"platform": platform, "date": date, "agent": agent}
        for directive, path in rules:
            rule_rows.append(
                {**base, "match": match, "directive": directive, "path": path}
            )
        summary_rows.append(
            {
                **base,
                "operator": operator,
                "purpose": purpose,
                "match": match,
                "scope": classify_scope(rules),
                "n_disallow": sum(1 for k, p in rules if k == "disallow" and p),
                "n_allow": sum(1 for k, p in rules if k == "allow" and p),
                "root_disallowed": any(k == "disallow" and p in ("/", "/*") for k, p in rules),
                "crawl_delay": delay or "",
                "content_signal": signals,
                "html_not_robots": parsed.looks_like_html,
                "source_url": source_url,
            }
        )
    rules_cols = ["platform", "date", "agent", "match", "directive", "path"]
    return (
        pd.DataFrame(rule_rows, columns=rules_cols),
        pd.DataFrame(summary_rows),
    )


def panel_from_snapshots(
    snapshots: Iterable[tuple[str, str, str, str]],
    agents: Iterable[str] | None = None,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Build tables from many ``(platform, date, text, source_url)`` tuples."""
    agent_list = list(agents) if agents is not None else None
    rules, summaries = [], []
    for platform, date, text, source in snapshots:
        r, s = agent_rules(text, platform, date, agent_list, source)
        rules.append(r)
        summaries.append(s)
    if not rules:
        return pd.DataFrame(), pd.DataFrame()
    return pd.concat(rules, ignore_index=True), pd.concat(summaries, ignore_index=True)


def main(argv: list[str] | None = None) -> int:
    """``python -m agp.robots robots.txt [--platform reddit --date 2026-10-01]``"""
    import argparse
    import sys
    from pathlib import Path

    ap = argparse.ArgumentParser(description=main.__doc__)
    ap.add_argument("path", help="robots.txt file")
    ap.add_argument("--platform", default="")
    ap.add_argument("--date", default="")
    ap.add_argument("--rules", action="store_true", help="print rule rows instead of summary")
    ap.add_argument("--only-named", action="store_true", help="hide agents falling back to '*'")
    args = ap.parse_args(argv)
    rules, summary = agent_rules(Path(args.path).read_text("utf-8", errors="replace"), args.platform, args.date)
    out = rules if args.rules else summary
    if args.only_named and not args.rules:
        out = out[out["match"] == "explicit"]
    out.to_csv(sys.stdout, index=False)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
