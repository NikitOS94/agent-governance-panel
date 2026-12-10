"""Sensitivity of the pilot's main patterns to two coding rules.

Check A (attribution-blind role assignment). Codebook v2 assigns an
arrangement to OVERLAY when the platform stays identifiable (attributed
display, rule R4 and the overlay/substitute rule). Here attribution-only
display arrangements are treated as uses of the platform's content, i.e.
moved to SUBSTITUTE. OVERLAY keeps only arrangements in which the platform's
own product, checkout or playback runs inside the agent. A substitute cell
that receives such an arrangement takes the most permissive documented route
(as codebook rule P4 does for named licensees).

Check B (general clauses). Codebook v2 codes clauses that bar automated
access "except with prior written permission" as block. Here a block that
rests only on a general anti-automation or anti-scraping clause (one that
names neither AI nor agents, with no enforcement against a named AI agent
found) is recoded tolerate.

Usage: python3 sensitivity.py consensus_revised_2026-12.csv
"""
import csv
import sys
from collections import Counter

ROLES = ["proxy", "overlay", "synthetic_participant", "substitute"]
CATS = ["block", "tolerate", "admit_on_terms", "open"]

# Check A: attribution-only display arrangements (platform, new substitute code)
ATTRIBUTION_ONLY = {
    "YouTube": "admit_on_terms",        # API Developer Policies III.F.2, attribution, free
    "The Guardian": "admit_on_terms",   # OpenAI licence: attributed summaries, paid
    "Financial Times": "admit_on_terms",  # OpenAI licence: attributed summaries, paid
    "Google Search": "admit_on_terms",  # Grounding with Google Search, display reqs, paid
    "X": "admit_on_terms",              # Developer Agreement display terms, attribution, paid API
    "Amazon": "admit_on_terms",         # Associates agent terms (14 Apr 2026): product content with links back, free
}

# Check B: blocks resting only on general clauses (role, platform)
GENERAL_CLAUSE_BLOCKS = {
    ("proxy", "LinkedIn"), ("proxy", "Meta"), ("proxy", "X"),
    ("proxy", "YouTube"), ("proxy", "Spotify"), ("proxy", "Google Search"),
    ("substitute", "Booking.com"), ("substitute", "Meta"),
    ("proxy", "TikTok"), ("substitute", "TikTok"),
    ("proxy", "Walmart"), ("proxy", "The Guardian"),
    ("substitute", "Etsy"), ("substitute", "Substack"),
    ("proxy", "Reddit"), ("synthetic_participant", "The Guardian"),
}


def load(path):
    return {(r["role"], r["platform"]): r["permission"] for r in csv.DictReader(open(path))}


def check_a(cells):
    out = dict(cells)
    for p, code in ATTRIBUTION_ONLY.items():
        out[("overlay", p)] = "unclear"
        order = {"block": 0, "tolerate": 1, "unclear": -1, "admit_on_terms": 2, "open": 3}
        cur = out[("substitute", p)]
        if order.get(code, -1) > order.get(cur, -1):
            out[("substitute", p)] = code
    return out


def check_b(cells):
    out = dict(cells)
    for key in GENERAL_CLAUSE_BLOCKS:
        assert out[key] == "block", key
        out[key] = "tolerate"
    return out


def table(cells):
    rows = {}
    for role in ROLES:
        c = Counter(v for (r, _), v in cells.items() if r == role)
        rows[role] = [c[k] for k in CATS] + [sum(c[k] for k in CATS)]
    return rows


if __name__ == "__main__":
    base = load(sys.argv[1])
    variants = {"baseline": base, "A": check_a(base), "B": check_b(base)}
    w = csv.writer(sys.stdout)
    w.writerow(["variant", "role"] + CATS + ["coded"])
    for name, cells in variants.items():
        for role, vals in table(cells).items():
            w.writerow([name, role] + vals)
