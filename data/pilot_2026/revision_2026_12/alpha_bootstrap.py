"""Bootstrap 95% intervals for Krippendorff's alpha between the two pilot passes.

Units (platform x role cells) are resampled with replacement, 5,000 times.
Usage: PYTHONPATH=<repo> python3 alpha_bootstrap.py coder1.csv coder2.csv
"""
import csv, random, sys, math
from agp.reliability import krippendorff_alpha, percent_agreement

ORDER = ["block", "admit_on_terms", "tolerate", "open"]

def load(p):
    return {(r["platform"].split(" (")[0], r["role"]): r for r in csv.DictReader(open(p))}

a, b = load(sys.argv[1]), load(sys.argv[2])
keys = sorted(set(a) & set(b))
random.seed(1)

def stat(var, level, units):
    if level == "ordinal":
        units = [u for u in units if a[u][var] in ORDER and b[u][var] in ORDER]
        data = [[a[u][var] for u in units], [b[u][var] for u in units]]
        return krippendorff_alpha(data, "ordinal", ORDER)
    data = [[a[u][var] for u in units], [b[u][var] for u in units]]
    return krippendorff_alpha(data, "nominal")

print("variable,level,alpha,ci_low,ci_high,agreement,n")
for var, level in [("permission", "nominal"), ("permission", "ordinal"), ("monetisation", "nominal"), ("instrument", "nominal")]:
    est = stat(var, level, keys)
    boots = []
    for _ in range(5000):
        s = [random.choice(keys) for _ in keys]
        v = stat(var, level, s)
        if not math.isnan(v):
            boots.append(v)
    boots.sort()
    lo, hi = boots[int(0.025 * len(boots))], boots[int(0.975 * len(boots)) - 1]
    agr = sum(a[u][var] == b[u][var] for u in keys) / len(keys)
    n = len([u for u in keys if a[u][var] in ORDER and b[u][var] in ORDER]) if level == "ordinal" else len(keys)
    print(f"{var},{level},{est:.2f},{lo:.2f},{hi:.2f},{agr:.3f},{n}")
