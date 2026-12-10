"""Check C: permission by role restricted to cells backed by a primary document.

A cell counts as primary-backed when its main source is published by the
platform, by a counterparty to a disclosed arrangement, by a court or regulator,
or when an archived snapshot of the platform's own document is linked.
Usage: python3 evidence_check.py consensus_revised_2026-12.csv
"""
import csv, sys
from collections import Counter
from urllib.parse import urlparse

PRIMARY = ("amazon.com", "ebay.com", "etsy.com", "walmart.com", "shopify.com", "espn.com",
           "booking.com", "reddithelp.com", "redditinc.com", "linkedin.com", "facebook.com",
           "x.com", "tiktok.com", "youtube.com", "google.com", "google.dev", "spotify.com",
           "deezer.com", "newsroom-deezer.com", "substack.com", "bbc.co.uk", "cloudflare.com",
           "openai.com", "bigdata.com", "theguardian.com", "ft.com", "ny.gov")
CATS = ["block", "tolerate", "admit_on_terms", "open"]
ROLES = ["proxy", "overlay", "synthetic_participant", "substitute"]

def primary(r):
    host = urlparse(r["source_url"]).netloc.lower()
    return r.get("archive_url") or any(host == d or host.endswith("." + d) for d in PRIMARY)

rows = [r for r in csv.DictReader(open(sys.argv[1])) if r["permission"] in CATS]
prim = [r for r in rows if primary(r)]
print("role,block,tolerate,admit_on_terms,open,coded,of_all_coded")
for role in ROLES:
    c = Counter(r["permission"] for r in prim if r["role"] == role)
    allc = sum(1 for r in rows if r["role"] == role)
    print(role + "," + ",".join(str(c[k]) for k in CATS) + f",{sum(c.values())},{allc}")
print(f"primary-backed,{len(prim)},of,{len(rows)}")
for r in rows:
    if not primary(r):
        print("secondary:", r["platform"], r["role"], urlparse(r["source_url"]).netloc)
