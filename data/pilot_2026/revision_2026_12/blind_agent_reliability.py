"""Agreement between the blind agent pass (codebook v2) and the verified data.

Compares the agent's 24 cells with (a) the data as they stood before the agent
pass and (b) the data after adjudication. Bootstrap 95% intervals resample the
24 cells 5,000 times. Also reports agreement without the two cells used as
examples in the codebook (YouTube overlay, Reddit substitute).
Usage: PYTHONPATH=<repo> python3 blind_agent_reliability.py agent.csv before.csv after.csv
"""
import csv, random, sys, math
from agp.reliability import krippendorff_alpha
ORDER = ["block", "admit_on_terms", "tolerate", "open"]
PRIMED = {("YouTube", "overlay"), ("Reddit", "substitute")}
agent = {(r["platform"], r["role"]): r for r in csv.DictReader(open(sys.argv[1]))}
def load(p): return {(r["platform"], r["role"]): r for r in csv.DictReader(open(p))}
random.seed(2)
def alpha(x, y, var, level, units):
    if level == "ordinal":
        units = [u for u in units if x[u][var] in ORDER and y[u][var] in ORDER]
        return krippendorff_alpha([[x[u][var] for u in units], [y[u][var] for u in units]], "ordinal", ORDER), len(units)
    return krippendorff_alpha([[x[u][var] for u in units], [y[u][var] for u in units]], "nominal"), len(units)
print("comparison,variable,level,cells,agreement,alpha,ci_low,ci_high")
for label, path in (("before_adjudication", sys.argv[2]), ("after_adjudication", sys.argv[3])):
    ref = load(path)
    for subset, units in (("all", sorted(agent)), ("without_primed", sorted(set(agent) - PRIMED))):
        for var, level in (("permission", "nominal"), ("permission", "ordinal"), ("monetisation", "nominal"), ("instrument", "nominal")):
            est, n = alpha(agent, ref, var, level, units)
            bs = []
            for _ in range(5000):
                s = [random.choice(units) for _ in units]
                v, _ = alpha(agent, ref, var, level, s)
                if not math.isnan(v): bs.append(v)
            bs.sort()
            agr = sum(agent[u][var] == ref[u][var] for u in units) / len(units)
            print(f"{label}/{subset},{var},{level},{n},{agr:.3f},{est:.2f},{bs[int(.025*len(bs))]:.2f},{bs[int(.975*len(bs))-1]:.2f}")
