"""Normalise policy texts, diff consecutive versions and flag passages for coding.

Pipeline
--------
1. :func:`normalise` turns an HTML (or Markdown/plain) document into clean
   paragraphs: drops scripts, styles, navigation, headers/footers, cookie
   banners and Wayback toolbars; collapses whitespace; removes lines that are
   pure boilerplate (e.g. "Skip to main content").
2. :func:`diff_versions` compares two normalised versions paragraph by
   paragraph with :mod:`difflib` and returns added / removed / changed
   passages.
3. :func:`flag_passages` marks passages that mention AI, agents, bots,
   automation, scraping or crawling, using the keyword lists in
   :data:`KEYWORDS` (whole-word, case-insensitive regexes).
4. :func:`diff_series_to_csv` runs 1-3 over a dated series of versions and
   writes one CSV row per flagged change, with empty columns for the human
   coder.
"""

from __future__ import annotations

import csv
import difflib
import html
import re
from dataclasses import dataclass
from html.parser import HTMLParser
from pathlib import Path
from typing import Iterable, Sequence

# --------------------------------------------------------------------------
# Keyword list. Each category maps to regex fragments matched on word
# boundaries. Keep the list in version control: changes to it change which
# passages reach human coders, so they must be reported with the data.
# --------------------------------------------------------------------------
KEYWORDS: dict[str, list[str]] = {
    "ai": [
        r"artificial intelligence", r"AI", r"A\.I\.", r"machine learning", r"ML model",
        r"generative", r"gen ?AI", r"large language models?", r"LLMs?", r"foundation models?",
        r"neural network", r"synthetic (?:media|content|voice)", r"deepfakes?",
        r"AI[- ]generated", r"model training", r"train(?:ing)? (?:of )?(?:AI|models?|algorithms?)",
    ],
    "agent": [
        r"agents?", r"agentic", r"AI assistants?", r"virtual assistants?", r"chatbots?",
        r"assistants?", r"on (?:your|a user'?s?) behalf", r"buy[- ]for[- ]me", r"computer[- ]use",
        r"autonomous",
    ],
    "automation": [
        r"automat(?:ed|ion|ically|ic)", r"bots?", r"robots?", r"scripts?", r"macros?",
        r"headless", r"programmatic(?:ally)?", r"non[- ]human", r"inauthentic",
    ],
    "scraping": [
        r"scrap(?:e|es|ed|er|ers|ing)", r"crawl(?:s|ed|er|ers|ing)?", r"spiders?",
        r"harvest(?:ing)?", r"data mining", r"text and data mining", r"TDM",
        r"extract(?:ion|ing)? (?:of )?(?:data|content)", r"robots\.txt", r"user[- ]agents?",
    ],
}
# Words in "agent" that are too generic on their own in legal text
# ("agent" as in "your agent or representative") are kept: coders decide.

_COMPILED = {
    cat: re.compile(r"(?<![\w-])(?:" + "|".join(pats) + r")(?![\w-])", re.IGNORECASE)
    for cat, pats in KEYWORDS.items()
}
# "AI" must be upper case to avoid matching e.g. "ai" in other languages / URLs.
_AI_UPPER = re.compile(r"(?<![\w-])(?:AI|A\.I\.)(?![\w-])")

_SKIP_TAGS = {"script", "style", "noscript", "nav", "header", "footer", "svg", "form", "button", "iframe", "template"}
_BLOCK_TAGS = {
    "p", "div", "section", "article", "li", "ul", "ol", "h1", "h2", "h3", "h4", "h5", "h6",
    "br", "tr", "td", "th", "table", "blockquote", "pre", "dd", "dt", "main", "aside",
}
_BOILERPLATE_ATTR = re.compile(r"cookie|consent|banner|wm-ipp|wb-autocomplete|donato|skip-?link|breadcrumb|newsletter", re.I)
_BOILERPLATE_LINES = re.compile(
    r"^(skip to (main )?content|accept( all)? cookies|cookie (settings|preferences)|"
    r"back to top|sign in|log in|sign up|menu|share|print|close|©.*|copyright ©.*|"
    r"all rights reserved\.?|was this (article|page) helpful\??|yes|no)$",
    re.IGNORECASE,
)
_WAYBACK_BLOCK = re.compile(r"<!-- BEGIN WAYBACK TOOLBAR INSERT -->.*?<!-- END WAYBACK TOOLBAR INSERT -->", re.S)


class _TextExtractor(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.parts: list[str] = []
        self._skip_depth = 0
        self._stack: list[tuple[str, bool]] = []

    def handle_starttag(self, tag, attrs):
        attr_text = " ".join(f"{k}={v}" for k, v in attrs if k in ("id", "class", "role", "aria-label") and v)
        skip = tag in _SKIP_TAGS or bool(_BOILERPLATE_ATTR.search(attr_text)) or ("role=navigation" in attr_text)
        if tag in ("br", "img", "hr", "meta", "link", "input"):
            if tag == "br":
                self.parts.append("\n")
            return
        self._stack.append((tag, skip))
        if skip:
            self._skip_depth += 1
        if tag in _BLOCK_TAGS:
            self.parts.append("\n")
        if tag == "li" and not self._skip_depth:
            self.parts.append("- ")

    def handle_endtag(self, tag):
        # pop to the matching tag (tolerates unclosed tags)
        for i in range(len(self._stack) - 1, -1, -1):
            if self._stack[i][0] == tag:
                for _, skipped in self._stack[i:]:
                    if skipped:
                        self._skip_depth -= 1
                del self._stack[i:]
                break
        if tag in _BLOCK_TAGS:
            self.parts.append("\n")

    def handle_data(self, data):
        if not self._skip_depth:
            self.parts.append(data)


def looks_like_html(text: str) -> bool:
    head = text.lstrip()[:500].lower()
    return head.startswith("<!doctype") or head.startswith("<html") or bool(re.search(r"<(body|div|p)\b", head))


def html_to_text(raw: str) -> str:
    raw = _WAYBACK_BLOCK.sub("", raw)
    parser = _TextExtractor()
    parser.feed(raw)
    parser.close()
    return html.unescape("".join(parser.parts))


def normalise(raw: str, *, is_html: bool | None = None) -> list[str]:
    """Return the document as a list of clean paragraphs."""
    if is_html is None:
        is_html = looks_like_html(raw)
    text = html_to_text(raw) if is_html else raw
    text = text.replace("\r\n", "\n").replace("\r", "\n").replace(" ", " ")
    paragraphs: list[str] = []
    for block in re.split(r"\n\s*\n|\n", text):
        line = re.sub(r"\s+", " ", block).strip()
        line = re.sub(r"^#{1,6}\s+", "", line)  # markdown headings
        line = re.sub(r"\*\*|__", "", line)  # markdown emphasis
        if not line or _BOILERPLATE_LINES.match(line) or len(line) < 2:
            continue
        if paragraphs and paragraphs[-1] == line:
            continue
        paragraphs.append(line)
    return paragraphs


def keyword_hits(text: str) -> dict[str, list[str]]:
    """Categories (and the matched terms) found in ``text``."""
    hits: dict[str, list[str]] = {}
    for cat, rx in _COMPILED.items():
        found = []
        for m in rx.finditer(text):
            term = m.group(0)
            if term.lower() in ("ai", "a.i.") and not _AI_UPPER.fullmatch(term):
                continue
            found.append(term.lower())
        if found:
            hits[cat] = sorted(set(found))
    return hits


@dataclass
class Change:
    kind: str  # added | removed | changed
    old: str
    new: str
    old_index: int | None
    new_index: int | None

    @property
    def text(self) -> str:
        return self.new or self.old


def diff_versions(old: Sequence[str], new: Sequence[str], *, min_ratio: float = 0.5) -> list[Change]:
    """Paragraph-level diff. Replaced blocks are paired into ``changed``
    entries when similar enough (``SequenceMatcher.ratio() >= min_ratio``),
    otherwise reported as separate ``removed`` and ``added`` entries."""
    changes: list[Change] = []
    sm = difflib.SequenceMatcher(a=list(old), b=list(new), autojunk=False)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal":
            continue
        if op == "delete":
            changes += [Change("removed", old[i], "", i, None) for i in range(i1, i2)]
        elif op == "insert":
            changes += [Change("added", "", new[j], None, j) for j in range(j1, j2)]
        else:  # replace
            olds, news = list(range(i1, i2)), list(range(j1, j2))
            used_new: set[int] = set()
            for i in olds:
                best, best_r = None, 0.0
                for j in news:
                    if j in used_new:
                        continue
                    r = difflib.SequenceMatcher(a=old[i], b=new[j], autojunk=False).ratio()
                    if r > best_r:
                        best, best_r = j, r
                if best is not None and best_r >= min_ratio:
                    used_new.add(best)
                    changes.append(Change("changed", old[i], new[best], i, best))
                else:
                    changes.append(Change("removed", old[i], "", i, None))
            changes += [Change("added", "", new[j], None, j) for j in news if j not in used_new]
    changes.sort(key=lambda c: (c.new_index if c.new_index is not None else (c.old_index or 0)))
    return changes


def inline_diff(old: str, new: str) -> str:
    """Word-level diff of two passages: ``[-removed-]`` and ``{+added+}``."""
    a, b = old.split(), new.split()
    out: list[str] = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(a=a, b=b, autojunk=False).get_opcodes():
        if op == "equal":
            out.extend(a[i1:i2])
        if op in ("delete", "replace"):
            out.append("[-" + " ".join(a[i1:i2]) + "-]")
        if op in ("insert", "replace"):
            out.append("{+" + " ".join(b[j1:j2]) + "+}")
    return " ".join(out)


def flag_passages(paragraphs: Iterable[str]) -> list[tuple[int, str, dict[str, list[str]]]]:
    """``(index, paragraph, hits)`` for paragraphs with at least one keyword hit."""
    return [(i, p, h) for i, p in enumerate(paragraphs) if (h := keyword_hits(p))]


CSV_COLUMNS = [
    "platform", "doc_type", "url", "old_date", "new_date", "change", "categories", "terms",
    "old_text", "new_text", "inline_diff",
    # columns for the human coder
    "role", "permission", "monetisation", "instrument", "coder", "coder_note",
]


def change_rows(
    old_raw: str,
    new_raw: str,
    *,
    platform: str = "",
    doc_type: str = "",
    url: str = "",
    old_date: str = "",
    new_date: str = "",
    flagged_only: bool = True,
) -> list[dict[str, str]]:
    """CSV-ready rows for the changes between two raw versions."""
    rows = []
    for ch in diff_versions(normalise(old_raw), normalise(new_raw)):
        hits = keyword_hits(f"{ch.old} {ch.new}")
        if flagged_only and not hits:
            continue
        rows.append(
            {
                "platform": platform,
                "doc_type": doc_type,
                "url": url,
                "old_date": old_date,
                "new_date": new_date,
                "change": ch.kind,
                "categories": ";".join(sorted(hits)),
                "terms": ";".join(sorted({t for ts in hits.values() for t in ts})),
                "old_text": ch.old,
                "new_text": ch.new,
                "inline_diff": inline_diff(ch.old, ch.new) if ch.kind == "changed" else "",
                **{c: "" for c in ("role", "permission", "monetisation", "instrument", "coder", "coder_note")},
            }
        )
    return rows


def baseline_rows(raw: str, *, platform: str = "", doc_type: str = "", url: str = "", date: str = "") -> list[dict[str, str]]:
    """Flagged passages of the first version in a series (``change = baseline``)."""
    rows = []
    for _, para, hits in flag_passages(normalise(raw)):
        rows.append(
            {
                "platform": platform, "doc_type": doc_type, "url": url,
                "old_date": "", "new_date": date, "change": "baseline",
                "categories": ";".join(sorted(hits)),
                "terms": ";".join(sorted({t for ts in hits.values() for t in ts})),
                "old_text": "", "new_text": para, "inline_diff": "",
                **{c: "" for c in ("role", "permission", "monetisation", "instrument", "coder", "coder_note")},
            }
        )
    return rows


def diff_series(
    versions: Sequence[tuple[str, str]],
    *,
    platform: str = "",
    doc_type: str = "",
    url: str = "",
    include_baseline: bool = True,
    flagged_only: bool = True,
) -> list[dict[str, str]]:
    """Rows for a dated series ``[(date, raw_text), ...]`` (sorted by date)."""
    versions = sorted(versions, key=lambda v: v[0])
    rows: list[dict[str, str]] = []
    if versions and include_baseline:
        rows += baseline_rows(versions[0][1], platform=platform, doc_type=doc_type, url=url, date=versions[0][0])
    for (d0, t0), (d1, t1) in zip(versions, versions[1:]):
        rows += change_rows(
            t0, t1, platform=platform, doc_type=doc_type, url=url,
            old_date=d0, new_date=d1, flagged_only=flagged_only,
        )
    return rows


def write_csv(rows: Iterable[dict[str, str]], path: str | Path) -> Path:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=CSV_COLUMNS, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)
    return path


def main(argv: list[str] | None = None) -> int:
    """``python -m agp.diff old.html new.html -o changes.csv [--all]``"""
    import argparse

    ap = argparse.ArgumentParser(description="Diff two versions of a policy and flag AI/agent passages.")
    ap.add_argument("old")
    ap.add_argument("new")
    ap.add_argument("-o", "--out", default="changes.csv")
    ap.add_argument("--platform", default="")
    ap.add_argument("--doc-type", default="")
    ap.add_argument("--all", action="store_true", help="keep unflagged changes too")
    args = ap.parse_args(argv)
    old = Path(args.old).read_text("utf-8", errors="replace")
    new = Path(args.new).read_text("utf-8", errors="replace")
    rows = change_rows(old, new, platform=args.platform, doc_type=args.doc_type,
                       old_date=Path(args.old).stem, new_date=Path(args.new).stem,
                       flagged_only=not args.all)
    write_csv(rows, args.out)
    print(f"{len(rows)} change(s) written to {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
