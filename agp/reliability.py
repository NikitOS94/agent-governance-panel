"""Inter-coder reliability: Krippendorff's alpha, percent agreement, confusion.

Krippendorff's alpha is implemented from scratch following

    Krippendorff, K. (2011). *Computing Krippendorff's Alpha-Reliability*.
    Annenberg School for Communication, University of Pennsylvania.
    https://repository.upenn.edu/asc_papers/43

via the coincidence matrix::

    o_ck  = sum_u  (number of c-k pairs in unit u) / (m_u - 1)
    n_c   = sum_k o_ck,   n = sum_c n_c
    D_o   = sum_{c,k} o_ck * delta2(c, k) / n
    D_e   = sum_{c,k} n_c * n_k * delta2(c, k) / (n * (n - 1))
    alpha = 1 - D_o / D_e

where ``m_u`` is the number of values coded in unit ``u``; units with fewer
than two values are not pairable and are dropped. Supported difference
functions ``delta2``:

- nominal:  0 if c == k else 1
- ordinal:  (sum_{g=c..k} n_g - (n_c + n_k) / 2) ** 2, over the ranked
            categories (ranks taken from the supplied ``order`` or sorting)
- interval: (c - k) ** 2

CLI::

    python -m agp.reliability coder1.csv coder2.csv --var permission
    python -m agp.reliability c1.csv c2.csv c3.csv --var permission monetisation instrument
"""

from __future__ import annotations

import argparse
import itertools
import math
import sys
from collections import Counter, defaultdict
from pathlib import Path
from typing import Hashable, Iterable, Literal, Sequence

import pandas as pd

from agp.schema import CATEGORIES, ORDINAL_SCALES, normalise_value

Level = Literal["nominal", "ordinal", "interval"]
Missing = None


def _is_missing(v) -> bool:
    return v is None or v == "" or (isinstance(v, float) and math.isnan(v))


def coincidence_matrix(
    data: Sequence[Sequence[Hashable]],
) -> tuple[list[Hashable], dict[tuple[Hashable, Hashable], float]]:
    """Coincidence matrix from a reliability-data matrix.

    ``data`` is coders x units (each inner sequence is one coder's values,
    with ``None`` / ``""`` / NaN for missing). Returns the sorted list of
    observed values and ``{(c, k): o_ck}``.
    """
    if not data:
        return [], {}
    n_units = len(data[0])
    if any(len(row) != n_units for row in data):
        raise ValueError("all coders must have a value (or missing) for every unit")
    o: dict[tuple[Hashable, Hashable], float] = defaultdict(float)
    values: set[Hashable] = set()
    for u in range(n_units):
        vals = [row[u] for row in data if not _is_missing(row[u])]
        m = len(vals)
        if m < 2:
            continue
        for i, j in itertools.permutations(range(m), 2):
            o[(vals[i], vals[j])] += 1.0 / (m - 1)
        values.update(vals)
    try:
        ordered = sorted(values)
    except TypeError:
        ordered = sorted(values, key=str)
    return ordered, dict(o)


def _delta2(level: Level, values: list, n_c: dict) -> dict[tuple, float]:
    d: dict[tuple, float] = {}
    if level == "nominal":
        for c in values:
            for k in values:
                d[(c, k)] = 0.0 if c == k else 1.0
    elif level == "ordinal":
        idx = {v: i for i, v in enumerate(values)}
        for c in values:
            for k in values:
                lo, hi = sorted((idx[c], idx[k]))
                s = sum(n_c[values[g]] for g in range(lo, hi + 1))
                d[(c, k)] = (s - (n_c[c] + n_c[k]) / 2.0) ** 2
    elif level == "interval":
        for c in values:
            for k in values:
                d[(c, k)] = (float(c) - float(k)) ** 2
    else:
        raise ValueError(f"unknown level {level!r}")
    return d


def krippendorff_alpha(
    data: Sequence[Sequence[Hashable]],
    level: Level = "nominal",
    order: Sequence[Hashable] | None = None,
) -> float:
    """Krippendorff's alpha for a coders x units matrix (``None`` = missing).

    For ``level="ordinal"`` give ``order`` (lowest to highest) when values
    are labels; values not in ``order`` are treated as missing.
    Returns ``nan`` when there are no pairable values, and ``1.0`` when all
    pairable values are identical (no variation; D_e = 0).
    """
    if level == "ordinal" and order is not None:
        rank = {v: i for i, v in enumerate(order)}
        data = [[rank.get(v) if not _is_missing(v) else None for v in row] for row in data]
    values, o = coincidence_matrix(data)
    if not o:
        return float("nan")
    n_c = {c: sum(o.get((c, k), 0.0) for k in values) for c in values}
    n = sum(n_c.values())
    if n <= 1:
        return float("nan")
    d = _delta2(level, values, n_c)
    d_o = sum(o.get((c, k), 0.0) * d[(c, k)] for c in values for k in values) / n
    d_e = sum(n_c[c] * n_c[k] * d[(c, k)] for c in values for k in values) / (n * (n - 1))
    if d_e == 0:
        return 1.0
    return 1.0 - d_o / d_e


def percent_agreement(data: Sequence[Sequence[Hashable]]) -> float:
    """Share of agreeing pairs among all pairable coder pairs (pairwise)."""
    agree = total = 0
    n_units = len(data[0]) if data else 0
    for u in range(n_units):
        vals = [row[u] for row in data if not _is_missing(row[u])]
        for a, b in itertools.combinations(vals, 2):
            total += 1
            agree += a == b
    return agree / total if total else float("nan")


def confusion_table(a: Sequence[Hashable], b: Sequence[Hashable], labels: Iterable[str] = ("coder1", "coder2")) -> pd.DataFrame:
    """Cross-tabulation of two coders' values over units both coded."""
    pairs = [(x, y) for x, y in zip(a, b) if not _is_missing(x) and not _is_missing(y)]
    la, lb = list(labels)
    if not pairs:
        return pd.DataFrame()
    df = pd.DataFrame(pairs, columns=[la, lb])
    return pd.crosstab(df[la], df[lb], margins=True, margins_name="total")


# -- coding sheets ------------------------------------------------------------
UNIT_KEYS = ("platform", "role", "period")


def load_sheets(paths: Sequence[str | Path], var: str, keys: Sequence[str] | None = None) -> tuple[pd.DataFrame, list[str]]:
    """Align several coding sheets on their unit keys for one variable.

    Keys default to those of ``platform, role, period`` present in every
    sheet, so pilot sheets without ``period`` align on platform x role.
    Returns a units x coders table and the key columns used.
    """
    frames = [pd.read_csv(p, dtype=str, keep_default_na=False) for p in paths]
    if keys is None:
        keys = [k for k in UNIT_KEYS if all(k in f.columns for f in frames)]
    if not keys:
        raise ValueError("no shared unit key columns (platform, role, period)")
    merged: pd.DataFrame | None = None
    for i, (path, f) in enumerate(zip(paths, frames), start=1):
        if var not in f.columns:
            raise ValueError(f"{path}: no column {var!r}")
        f = f[[*keys, var]].copy()
        for col in f.columns:
            f[col] = [normalise_value(col, v) for v in f[col]]
        if f.duplicated(subset=keys).any():
            raise ValueError(f"{path}: duplicate units on {keys}")
        name = Path(path).stem
        col = name if merged is None or name not in merged.columns else f"{name}_{i}"
        f = f.rename(columns={var: col})
        merged = f if merged is None else merged.merge(f, on=keys, how="outer")
    assert merged is not None
    return merged.fillna("").sort_values(list(keys)).reset_index(drop=True), list(keys)


def report(paths: Sequence[str | Path], var: str) -> dict:
    """Reliability statistics for ``var`` across coding sheets."""
    table, keys = load_sheets(paths, var)
    coders = [c for c in table.columns if c not in keys]
    data = [[v if v else None for v in table[c]] for c in coders]
    pairable = sum(1 for u in range(len(table)) if sum(not _is_missing(row[u]) for row in data) >= 2)
    out = {
        "variable": var,
        "coders": coders,
        "units": len(table),
        "pairable_units": pairable,
        "percent_agreement": percent_agreement(data),
        "alpha_nominal": krippendorff_alpha(data, "nominal"),
    }
    if var in ORDINAL_SCALES:
        out["alpha_ordinal"] = krippendorff_alpha(data, "ordinal", order=ORDINAL_SCALES[var])
        out["ordinal_note"] = (
            f"ordinal scale {' < '.join(ORDINAL_SCALES[var])}; other values treated as missing"
        )
    if len(coders) >= 2:
        out["confusion"] = confusion_table(data[0], data[1], coders[:2])
    disagreements = table[[len({v for v in row if v}) > 1 for row in table[coders].itertuples(index=False)]]
    out["disagreements"] = disagreements
    unknown = sorted({v for c in coders for v in table[c] if v} - set(CATEGORIES.get(var, ())) ) if var in CATEGORIES else []
    out["unknown_values"] = unknown
    return out


def _fmt(x: float) -> str:
    return "n/a" if x is None or (isinstance(x, float) and math.isnan(x)) else f"{x:.3f}"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        prog="python -m agp.reliability",
        description="Krippendorff's alpha, percent agreement and confusion table for coding sheets.",
    )
    ap.add_argument("sheets", nargs="+", help="two or more coding-sheet CSVs")
    ap.add_argument("--var", nargs="+", default=["permission"], help="variable(s) to assess")
    ap.add_argument("--show-disagreements", action="store_true")
    args = ap.parse_args(argv)
    if len(args.sheets) < 2:
        ap.error("need at least two coding sheets")

    for var in args.var:
        r = report(args.sheets, var)
        print(f"== {var} ==")
        print(f"coders: {', '.join(r['coders'])}")
        print(f"units: {r['units']} (pairable: {r['pairable_units']})")
        print(f"percent agreement: {_fmt(r['percent_agreement'])}")
        print(f"Krippendorff's alpha (nominal): {_fmt(r['alpha_nominal'])}")
        if "alpha_ordinal" in r:
            print(f"Krippendorff's alpha (ordinal): {_fmt(r['alpha_ordinal'])}  [{r['ordinal_note']}]")
        if r["unknown_values"]:
            print(f"warning: values outside the codebook: {r['unknown_values']}", file=sys.stderr)
        if r["pairable_units"] == 0:
            print("no unit was coded by two or more coders; nothing to compare")
        elif isinstance(r.get("confusion"), pd.DataFrame) and not r["confusion"].empty:
            print("confusion table (rows: first coder, columns: second coder):")
            print(r["confusion"].to_string())
        if args.show_disagreements and not r["disagreements"].empty:
            print("disagreements:")
            print(r["disagreements"].to_string(index=False))
        print()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
