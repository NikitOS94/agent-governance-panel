"""Persona panel: agreement among five LLM persona coders and with the reference data.

Usage: PYTHONPATH=<repo> python3 analyse_panel.py
Reads out/P*/sheet_E_completed.csv and the reference codes (reference_before_panel_E.csv).
Reports (1) multi-coder Krippendorff alpha among the personas (nominal; ordinal
for permission on determinate codes), with bootstrap 95% intervals over cells;
(2) each persona against the reference data; (3) the panel majority against the
reference; (4) per-cell disagreement, for adjudication.
"""
import csv, glob, math, os, random, sys
from collections import Counter
from agp.reliability import krippendorff_alpha

ORDER = ["block", "admit_on_terms", "tolerate", "open"]
VARS = [("permission", "nominal"), ("permission", "ordinal"), ("monetisation", "nominal"), ("instrument", "nominal")]
ALLOWED = {
    "permission": {"block", "tolerate", "admit_on_terms", "open", "unclear", "na"},
    "monetisation": {"free", "paid", "undisclosed", "na"},
    "instrument": {"terms_clause", "technical_block", "contract_protocol", "licence", "label_demotion", "litigation", "none"},
}
here = os.path.dirname(os.path.abspath(__file__))
kp = os.path.join(here, "private/answer_key_E.csv")
if not os.path.exists(kp):
    kp = os.path.join(here, "reference_before_panel_E.csv")
key = {r["cell_id"]: r for r in csv.DictReader(open(kp))}
cells = sorted(key)
coders = {}
for p in sorted(glob.glob(os.path.join(here, "out/P*/sheet_E_completed.csv"))):
    name = p.split(os.sep)[-2]
    rows = {r["cell_id"]: r for r in csv.DictReader(open(p))}
    for c in cells:
        for v, allowed in ALLOWED.items():
            x = rows.get(c, {}).get(v, "").strip()
            if x not in allowed:
                rows.setdefault(c, {})[v] = ""  # invalid or missing -> missing
            else:
                rows[c][v] = x
    coders[name] = rows


def val(rows, c, v, level):
    x = rows[c][v]
    if level == "ordinal" and x not in ORDER:
        return None
    return x or None


def alpha(rows_list, units, v, level):
    data = [[val(r, c, v, level) for c in units] for r in rows_list]
    try:
        return krippendorff_alpha(data, level, ORDER) if level == "ordinal" else krippendorff_alpha(data, level)
    except Exception:
        return float("nan")


def boot(rows_list, v, level, n=2000):
    random.seed(11)
    est = alpha(rows_list, cells, v, level)
    bs = []
    for _ in range(n):
        s = [random.choice(cells) for _ in cells]
        a = alpha(rows_list, s, v, level)
        if not math.isnan(a):
            bs.append(a)
    bs.sort()
    lo, hi = (bs[int(.025 * len(bs))], bs[int(.975 * len(bs)) - 1]) if bs else (float("nan"),) * 2
    return est, lo, hi


out = []
names = list(coders)
plist = [coders[n] for n in names]
out.append("section,variable,level,coders,alpha,ci_low,ci_high,agreement")
for v, level in VARS:
    est, lo, hi = boot(plist, v, level)
    agree = sum(len({coders[n][c][v] for n in names}) == 1 for c in cells) / len(cells)
    out.append(f"personas_only,{v},{level},{len(names)},{est:.2f},{lo:.2f},{hi:.2f},{agree:.3f}")
ref = {c: {v: key[c][v] for v in ALLOWED} for c in cells}
for n in names:
    for v, level in VARS:
        est, lo, hi = boot([coders[n], ref], v, level)
        agree = sum(coders[n][c][v] == ref[c][v] for c in cells) / len(cells)
        out.append(f"{n}_vs_reference,{v},{level},2,{est:.2f},{lo:.2f},{hi:.2f},{agree:.3f}")
for v, level in VARS:
    est, lo, hi = boot(plist + [ref], v, level)
    out.append(f"personas_plus_reference,{v},{level},{len(names)+1},{est:.2f},{lo:.2f},{hi:.2f},")
maj = {}
for c in cells:
    maj[c] = {}
    for v in ALLOWED:
        cnt = Counter(coders[n][c][v] for n in names if coders[n][c][v])
        maj[c][v] = cnt.most_common(1)[0][0] if cnt else ""
for v, level in VARS:
    est, lo, hi = boot([maj, ref], v, level)
    agree = sum(maj[c][v] == ref[c][v] for c in cells) / len(cells)
    out.append(f"majority_vs_reference,{v},{level},2,{est:.2f},{lo:.2f},{hi:.2f},{agree:.3f}")
open(os.path.join(here, "panel_results.csv"), "w").write("\n".join(out) + "\n")
print("\n".join(out))
with open(os.path.join(here, "panel_disagreements.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["cell_id", "platform", "role", "reference"] + names + ["majority", "majority_matches_reference"])
    for c in cells:
        codes = [coders[n][c]["permission"] for n in names]
        w.writerow([c, key[c]["platform"], key[c]["role"], ref[c]["permission"]] + codes + [maj[c]["permission"], maj[c]["permission"] == ref[c]["permission"]])
