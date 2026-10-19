"""Krippendorff's alpha is checked against the worked examples in
Krippendorff, K. (2011), *Computing Krippendorff's Alpha-Reliability*,
University of Pennsylvania, https://repository.upenn.edu/asc_papers/43 ."""

import math

import pandas as pd
import pytest

from agp import reliability as rel

N = None

# Krippendorff (2011), section C: 4 observers x 12 units, missing values.
# Published results: nominal .743, ordinal .815, interval .849.
KRIPPENDORFF_2011_C = [
    [1, 2, 3, 3, 2, 1, 4, 1, 2, N, N, N],
    [1, 2, 3, 3, 2, 2, 4, 1, 2, 5, N, 3],
    [N, 3, 3, 3, 2, 3, 4, 2, 2, 5, 1, N],
    [1, 2, 3, 3, 2, 4, 4, 1, 2, 5, 1, N],
]

# Krippendorff (2011), section A: 2 observers, binary data, 10 units; alpha = .095.
KRIPPENDORFF_2011_A = [
    [0, 1, 0, 0, 0, 0, 0, 0, 1, 0],
    [1, 1, 1, 0, 0, 1, 0, 0, 0, 0],
]


def test_textbook_nominal():
    assert rel.krippendorff_alpha(KRIPPENDORFF_2011_C, "nominal") == pytest.approx(0.743, abs=5e-4)


def test_textbook_ordinal():
    assert rel.krippendorff_alpha(KRIPPENDORFF_2011_C, "ordinal") == pytest.approx(0.815, abs=5e-4)


def test_textbook_interval():
    assert rel.krippendorff_alpha(KRIPPENDORFF_2011_C, "interval") == pytest.approx(0.849, abs=5e-4)


def test_textbook_binary_two_coders():
    assert rel.krippendorff_alpha(KRIPPENDORFF_2011_A, "nominal") == pytest.approx(0.095, abs=5e-4)


def test_coincidence_matrix_totals():
    values, o = rel.coincidence_matrix(KRIPPENDORFF_2011_C)
    assert values == [1, 2, 3, 4, 5]
    assert sum(o.values()) == pytest.approx(40)  # n = pairable values (unit 12 has m=1)
    # Krippendorff (2011) coincidence table: o_33 = 8 (units 3 and 4), n_3 = 10
    assert o[(3, 3)] == pytest.approx(8)
    assert sum(o.get((3, k), 0) for k in values) == pytest.approx(10)


def test_ordinal_with_label_order_matches_numeric():
    labels = {1: "block", 2: "admit_on_terms", 3: "tolerate", 4: "open"}
    data = [[1, 2, 3, 3, 4, 1, N], [1, 2, 4, 3, 4, 2, 2], [2, 2, 3, 3, 4, 1, N]]
    as_labels = [[labels.get(v) for v in row] for row in data]
    order = ["block", "admit_on_terms", "tolerate", "open"]
    assert rel.krippendorff_alpha(as_labels, "ordinal", order=order) == pytest.approx(
        rel.krippendorff_alpha(data, "ordinal")
    )


def test_perfect_agreement_and_degenerate_cases():
    assert rel.krippendorff_alpha([["a", "b", "c"], ["a", "b", "c"]]) == 1.0
    assert rel.krippendorff_alpha([["a", "a"], ["a", "a"]]) == 1.0  # no variation
    assert math.isnan(rel.krippendorff_alpha([["a", N], [N, "b"]]))  # nothing pairable
    with pytest.raises(ValueError):
        rel.krippendorff_alpha([["a"], ["a", "b"]])


def test_percent_agreement():
    assert rel.percent_agreement([["a", "b", "c", N], ["a", "b", "x", "y"]]) == pytest.approx(2 / 3)


def test_confusion_table():
    t = rel.confusion_table(["block", "open", "open", N], ["block", "open", "tolerate", "open"], ["c1", "c2"])
    assert t.loc["open", "tolerate"] == 1 and t.loc["total", "total"] == 3


@pytest.fixture
def sheets(tmp_path):
    base = {
        "platform": ["amazon"] * 4 + ["reddit"] * 4,
        "role": ["PROXY", "OVERLAY", "SYNTHETIC_PARTICIPANT", "SUBSTITUTE"] * 2,
    }
    c1 = pd.DataFrame({**base, "permission": ["block", "unclear", "admit on terms", "block",
                                              "unclear", "admit_on_terms", "admit_on_terms", "block"]})
    c2 = pd.DataFrame({**base, "permission": ["block", "block", "admit_on_terms", "block",
                                              "tolerate", "admit_on_terms", "admit_on_terms", ""]})
    p1, p2 = tmp_path / "coder1.csv", tmp_path / "coder2.csv"
    c1.to_csv(p1, index=False)
    c2.sample(frac=1, random_state=1).to_csv(p2, index=False)  # row order must not matter
    return p1, p2


def test_report_on_sheets(sheets):
    r = rel.report(sheets, "permission")
    assert r["units"] == 8 and r["pairable_units"] == 7
    assert r["percent_agreement"] == pytest.approx(5 / 7)
    assert 0 < r["alpha_nominal"] < 1
    assert "alpha_ordinal" in r and r["unknown_values"] == []
    assert len(r["disagreements"]) == 2


def test_cli(sheets, capsys):
    assert rel.main([str(sheets[0]), str(sheets[1]), "--var", "permission", "--show-disagreements"]) == 0
    out = capsys.readouterr().out
    assert "Krippendorff's alpha (nominal)" in out and "confusion table" in out and "disagreements" in out


def test_cli_with_empty_second_coder(sheets, tmp_path, capsys):
    empty = tmp_path / "coder2_empty.csv"
    empty.write_text("platform,role,permission,monetisation,instrument,own_agent,evidence_date,source_url,note\n")
    assert rel.main([str(sheets[0]), str(empty), "--var", "permission"]) == 0
    assert "nothing to compare" in capsys.readouterr().out
