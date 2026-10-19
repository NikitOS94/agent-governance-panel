"""Codebook schema: platform x owner x role x half-year, with validation.

The unit of analysis is a *cell*: one platform, under one owner, in one role
of the 2x2 typology, in one half-year. The pilot (October 2026) codes a
single period, so ``period`` may be left empty when ``panel=False``.

Variables (see the codebook for definitions)

==============  ==============================================================
permission      block | tolerate | admit_on_terms | open | unclear | na
monetisation    free | paid | na
instrument      terms_clause | technical_block | contract_protocol | licence |
                label_demotion | litigation | none
own_agent       ``yes (<name>)`` | ``no``
evidence        one line: what the source says
evidence_date   date of the source, ``YYYY-MM-DD`` (``YYYY-MM`` accepted)
source_url      http(s) URL of the (preferably primary) source
==============  ==============================================================

Values are normalised before validation, so the spellings used in the pilot
notes ("admit on terms", "n.a.", "Synthetic participant") are accepted.
"""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

import pandas as pd

ROLES = ("PROXY", "OVERLAY", "SYNTHETIC_PARTICIPANT", "SUBSTITUTE")
ROLE_DIMENSIONS = {
    # role: (on whose behalf, whose interface)
    "PROXY": ("participant", "platform"),
    "OVERLAY": ("participant", "agent"),
    "SYNTHETIC_PARTICIPANT": ("own_name", "platform"),
    "SUBSTITUTE": ("own_name", "agent"),
}
PERMISSION = ("block", "tolerate", "admit_on_terms", "open", "unclear", "na")
MONETISATION = ("free", "paid", "undisclosed", "na")  # codebook v2
INSTRUMENT = (
    "terms_clause", "technical_block", "contract_protocol", "licence",
    "label_demotion", "litigation", "none",
)

# Ordinal scale of permissiveness, used for ordinal alpha only. ``unclear``
# and ``na`` are not points on the scale and are treated as missing there.
# The ordering admit_on_terms < tolerate follows the codebook's rule that,
# between two values, the one imposing conditions is the less permissive.
PERMISSION_ORDER = ("block", "admit_on_terms", "tolerate", "open")

KEY_COLUMNS = ("platform", "owner", "role", "period")
VARIABLE_COLUMNS = ("permission", "monetisation", "instrument", "own_agent")
EVIDENCE_COLUMNS = ("evidence", "evidence_date", "source_url")
META_COLUMNS = ("coder", "note")
COLUMNS = KEY_COLUMNS + VARIABLE_COLUMNS + EVIDENCE_COLUMNS + META_COLUMNS

CATEGORIES = {
    "role": ROLES,
    "permission": PERMISSION,
    "monetisation": MONETISATION,
    "instrument": INSTRUMENT,
}
ORDINAL_SCALES = {"permission": PERMISSION_ORDER}

_SYNONYMS = {
    "n.a.": "na", "n/a": "na", "not applicable": "na", "-": "na", "—": "na",
    "admit": "admit_on_terms", "admit on terms": "admit_on_terms", "admit-on-terms": "admit_on_terms",
    "terms clause": "terms_clause", "technical block": "technical_block",
    "contract/protocol": "contract_protocol", "contract protocol": "contract_protocol",
    "protocol": "contract_protocol", "contract": "contract_protocol",
    "license": "licence", "label/demotion": "label_demotion", "label demotion": "label_demotion",
    "synthetic participant": "SYNTHETIC_PARTICIPANT", "synthetic_participant": "SYNTHETIC_PARTICIPANT",
    "synthetic-participant": "SYNTHETIC_PARTICIPANT",
}
_PERIOD_RE = re.compile(r"^\d{4}H[12]$")
_DATE_RE = re.compile(r"^\d{4}-\d{2}(-\d{2})?$")
_OWN_AGENT_RE = re.compile(r"^(no|yes(\s*\(.+\))?)$", re.IGNORECASE)
_URL_RE = re.compile(r"^https?://\S+$")


def normalise_value(column: str, value) -> str:
    """Canonical spelling of a coded value (empty string for missing)."""
    if value is None or (isinstance(value, float) and pd.isna(value)):
        return ""
    text = str(value).strip()
    if not text:
        return ""
    low = re.sub(r"\s+", " ", text.lower())
    if column == "role":
        return _SYNONYMS.get(low, low.upper().replace(" ", "_").replace("-", "_"))
    if column in ("permission", "monetisation", "instrument"):
        return _SYNONYMS.get(low, low.replace(" ", "_").replace("-", "_"))
    if column == "own_agent":
        if low == "no":
            return "no"
        m = re.match(r"^yes\s*[:\-]\s*(.+)$", text, re.IGNORECASE)  # "yes: Name" -> "yes (Name)"
        return f"yes ({m.group(1).strip()})" if m else text
    if column == "platform":
        from agp.config import canonical_platform

        return canonical_platform(text)
    if column == "period":
        return text.upper()
    return text


def normalise_frame(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    for col in out.columns:
        out[col] = [normalise_value(col, v) for v in out[col]]
    return out


@dataclass
class Issue:
    row: int  # 1-based data row (header excluded); 0 = file-level
    column: str
    level: str  # error | warning
    message: str

    def __str__(self) -> str:
        where = f"row {self.row}" if self.row else "file"
        return f"[{self.level}] {where}, {self.column}: {self.message}"


def validate(df: pd.DataFrame, *, panel: bool = True, require_evidence: bool = True) -> list[Issue]:
    """Return a list of problems (errors and warnings) in a coding sheet.

    ``panel=True`` requires ``owner`` and a half-year ``period`` (``2024H1``);
    ``panel=False`` is for the single-date pilot.
    """
    issues: list[Issue] = []
    df = normalise_frame(df.fillna(""))
    required = ["platform", "role", *VARIABLE_COLUMNS]
    if panel:
        required += ["owner", "period"]
    if require_evidence:
        required += ["evidence_date", "source_url"]
    for col in required:
        if col not in df.columns:
            issues.append(Issue(0, col, "error", "required column missing"))
    if any(i.level == "error" for i in issues):
        return issues

    for idx, row in enumerate(df.to_dict("records"), start=1):
        def err(col: str, msg: str, level: str = "error") -> None:
            issues.append(Issue(idx, col, level, msg))

        if not row["platform"]:
            err("platform", "empty")
        for col, allowed in CATEGORIES.items():
            if col not in row:
                continue
            val = row[col]
            if not val:
                err(col, "empty")
            elif val not in allowed:
                err(col, f"{val!r} not in {list(allowed)}")
        oa = row.get("own_agent", "")
        if not oa:
            err("own_agent", "empty")
        elif not _OWN_AGENT_RE.match(oa):
            err("own_agent", f"{oa!r} should be 'no' or 'yes (name)'")
        elif oa.lower() == "yes":
            err("own_agent", "name the agent: 'yes (name)'", "warning")
        if panel:
            if not row.get("owner"):
                err("owner", "empty")
            if not _PERIOD_RE.match(row.get("period", "")):
                err("period", f"{row.get('period')!r} should look like 2024H1")
        if "evidence_date" in row:
            d = row["evidence_date"]
            if d and not _DATE_RE.match(d):
                err("evidence_date", f"{d!r} should be YYYY-MM-DD")
            elif not d and require_evidence and row.get("permission") not in ("na",):
                err("evidence_date", "missing (required unless permission is na)")
        if "source_url" in row:
            u = row["source_url"]
            if u and not all(_URL_RE.match(x.strip()) for x in u.split(";") if x.strip()):
                err("source_url", f"{u!r} is not an http(s) URL (separate several with ';')")
            elif not u and require_evidence and row.get("permission") not in ("na", "unclear"):
                err("source_url", "missing (required unless permission is na or unclear)")
        if "evidence" in row and "\n" in row["evidence"]:
            err("evidence", "should be one line", "warning")
        # cross-variable consistency (warnings: the codebook allows exceptions)
        perm, mon, inst = row.get("permission"), row.get("monetisation"), row.get("instrument")
        if perm == "na" and mon and mon != "na":
            err("monetisation", "permission is na but monetisation is not na", "warning")
        if perm == "tolerate" and inst and inst not in ("none", ""):
            err("instrument", "tolerate means 'no specific rule'; instrument is usually none", "warning")
        if perm in ("admit_on_terms", "open", "block") and inst == "none":
            err("instrument", f"permission {perm} usually has an instrument", "warning")

    keys = [c for c in KEY_COLUMNS if c in df.columns and (panel or c not in ("owner", "period"))]
    dup = df.duplicated(subset=keys, keep=False)
    for idx in [i + 1 for i, d in enumerate(dup) if d]:
        issues.append(Issue(idx, "+".join(keys), "error", "duplicate cell"))
    return issues


def validate_file(path: str | Path, **kwargs) -> list[Issue]:
    return validate(pd.read_csv(path, dtype=str, keep_default_na=False), **kwargs)


def half_years(since: str, until: str) -> list[str]:
    """``half_years('2023H2', '2024H2') -> ['2023H2', '2024H1', '2024H2']``"""
    for p in (since, until):
        if not _PERIOD_RE.match(p):
            raise ValueError(f"{p!r} should look like 2024H1")
    y, h = int(since[:4]), int(since[-1])
    end = (int(until[:4]), int(until[-1]))
    out = []
    while (y, h) <= end:
        out.append(f"{y}H{h}")
        y, h = (y, 2) if h == 1 else (y + 1, 1)
    return out


def make_template(
    platforms: Iterable[tuple[str, str]],
    periods: Iterable[str],
    roles: Iterable[str] = ROLES,
) -> pd.DataFrame:
    """Empty coding sheet: one row per (platform, owner) x role x period."""
    rows = [
        {"platform": p, "owner": o, "role": r, "period": t}
        for p, o in platforms
        for t in periods
        for r in roles
    ]
    return pd.DataFrame(rows, columns=list(COLUMNS)).fillna("")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="python -m agp.schema", description="Coding-sheet tools.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    v = sub.add_parser("validate", help="validate a coding sheet")
    v.add_argument("csv")
    v.add_argument("--pilot", action="store_true", help="single-date pilot: owner/period optional")
    v.add_argument("--no-evidence", action="store_true", help="do not require evidence fields")
    t = sub.add_parser("template", help="write an empty coding sheet")
    t.add_argument("--since", default="2026H2")
    t.add_argument("--until", default="2026H2")
    t.add_argument("--config", default=None, help="platforms.yaml")
    t.add_argument("-o", "--out", default="coding_template.csv")
    args = ap.parse_args(argv)

    if args.cmd == "validate":
        issues = validate_file(args.csv, panel=not args.pilot, require_evidence=not args.no_evidence)
        for i in issues:
            print(i)
        n_err = sum(i.level == "error" for i in issues)
        n_warn = len(issues) - n_err
        print(f"{n_err} error(s), {n_warn} warning(s)", file=sys.stderr)
        return 1 if n_err else 0

    from agp.config import load_platforms

    plats = load_platforms(args.config)
    tpl = make_template([(p.id, p.owner) for p in plats.values()], half_years(args.since, args.until))
    tpl.to_csv(args.out, index=False)
    print(f"wrote {len(tpl)} rows to {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
