from pathlib import Path

import pandas as pd
import pytest

from agp import schema

ROOT = Path(__file__).resolve().parent.parent


def good_row(**kw):
    row = {
        "platform": "reddit", "owner": "Reddit, Inc.", "role": "SUBSTITUTE", "period": "2026H2",
        "permission": "block", "monetisation": "na", "instrument": "litigation",
        "own_agent": "yes (Reddit Answers)", "evidence": "Reddit v. Perplexity complaint",
        "evidence_date": "2025-10-22", "source_url": "https://example.org/complaint", "coder": "c1", "note": "",
    }
    row.update(kw)
    return row


def errors(df, **kw):
    return [i for i in schema.validate(df, **kw) if i.level == "error"]


def test_valid_row_passes():
    assert schema.validate(pd.DataFrame([good_row()])) == []


def test_synonyms_are_normalised():
    df = pd.DataFrame([good_row(role="Synthetic participant", permission="admit on terms",
                                monetisation="n.a.", instrument="Label/demotion")])
    assert errors(df) == []


@pytest.mark.parametrize(
    "field,value",
    [
        ("permission", "allowed"),
        ("role", "BROKER"),
        ("monetisation", "maybe"),
        ("instrument", "lawsuit-ish"),
        ("own_agent", "perhaps"),
        ("period", "2026-10"),
        ("evidence_date", "18/10/2026"),
        ("source_url", "www.example.org"),
        ("owner", ""),
    ],
)
def test_invalid_values_are_errors(field, value):
    errs = errors(pd.DataFrame([good_row(**{field: value})]))
    assert any(e.column == field for e in errs), errs


def test_missing_column_and_duplicates():
    df = pd.DataFrame([good_row()]).drop(columns=["permission"])
    assert errors(df)[0].message == "required column missing"
    dup = pd.DataFrame([good_row(), good_row()])
    assert any("duplicate" in e.message for e in errors(dup))


def test_evidence_rules_depend_on_permission():
    na = good_row(permission="na", monetisation="na", instrument="none", evidence_date="", source_url="")
    unclear = good_row(permission="unclear", instrument="none", source_url="")
    assert errors(pd.DataFrame([na])) == []
    assert errors(pd.DataFrame([unclear])) == []
    assert errors(pd.DataFrame([good_row(source_url="")]))


def test_warnings_for_inconsistent_combinations():
    issues = schema.validate(pd.DataFrame([good_row(permission="tolerate", instrument="licence", own_agent="yes")]))
    assert {i.level for i in issues} == {"warning"}
    assert len(issues) == 2


def test_pilot_mode_without_owner_period():
    df = pd.DataFrame([good_row()]).drop(columns=["owner", "period"])
    assert errors(df, panel=False) == []
    assert errors(df, panel=True)


def test_half_years():
    assert schema.half_years("2023H2", "2024H2") == ["2023H2", "2024H1", "2024H2"]
    with pytest.raises(ValueError):
        schema.half_years("2023", "2024H1")


def test_make_template_shape():
    tpl = schema.make_template([("a", "A Inc"), ("b", "B Ltd")], ["2024H1", "2024H2"])
    assert len(tpl) == 2 * 2 * 4 and list(tpl.columns) == list(schema.COLUMNS)


def test_shipped_template_matches_schema():
    tpl = pd.read_csv(ROOT / "coding_template.csv", dtype=str, keep_default_na=False)
    assert list(tpl.columns) == list(schema.COLUMNS)
    assert set(tpl["role"]) == set(schema.ROLES)
    assert len(tpl) == 20 * 4  # 20 pilot platforms x 4 roles, one period


def test_shipped_example_validates():
    issues = schema.validate_file(ROOT / "examples" / "coded_example.csv")
    assert [i for i in issues if i.level == "error"] == []


def test_cli_validate(tmp_path, capsys):
    p = tmp_path / "s.csv"
    pd.DataFrame([good_row(permission="allowed")]).to_csv(p, index=False)
    assert schema.main(["validate", str(p)]) == 1
    assert "not in" in capsys.readouterr().out


def test_own_agent_colon_form_is_normalised():
    assert schema.normalise_value("own_agent", "yes:Alexa for Shopping") == "yes (Alexa for Shopping)"
    assert errors(pd.DataFrame([good_row(own_agent="yes: Gemini")])) == []
