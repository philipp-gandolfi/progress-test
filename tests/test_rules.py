from datetime import date

import pytest

from progress_test.proposal import from_dict
from progress_test.rules import check

SOLID = {
    "title": "t",
    "problem": "p",
    "change": "c",
    "responsible": "r",
    "measure": "m",
    "result_kind": "outcome",
    "comparison": "comparison-group",
    "distribution": True,
    "affected": ["a"],
    "review_date": date(2027, 1, 1),
    "decision_rule": "continue if m improves",
    "costs": [{"item": "x", "kind": "one-time"}, {"item": "y", "kind": "recurring"}],
}


def rules_of(data: dict[str, object]) -> set[str]:
    return {f.rule for f in check(from_dict(data))}


def test_solid_proposal_passes() -> None:
    assert rules_of(SOLID) == set()


@pytest.mark.parametrize(
    ("change", "rule"),
    [
        ({"problem": ""}, "PT-01"),
        ({"measure": ""}, "PT-02"),
        ({"comparison": "before-after"}, "PT-03"),
        ({"comparison": "none"}, "PT-03"),
        ({"costs": []}, "PT-04"),
        ({"costs": [{"item": "x", "kind": "one-time"}]}, "PT-04"),
        ({"result_kind": "gross-sales"}, "PT-05"),
        ({"result_kind": "spending"}, "PT-05"),
        ({"review_date": None}, "PT-06"),
        ({"decision_rule": ""}, "PT-06"),
        ({"responsible": ""}, "PT-07"),
        ({"affected": []}, "PT-08"),
        ({"distribution": False}, "PT-09"),
        ({"claims_worker_gain": True}, "PT-10"),
    ],
)
def test_each_rule_fires(change: dict[str, object], rule: str) -> None:
    data = {**SOLID, **change}
    if data["review_date"] is None:
        del data["review_date"]
    assert rules_of(data) == {rule}


def test_worker_gain_with_evidence_passes() -> None:
    assert rules_of({**SOLID, "claims_worker_gain": True, "worker_evidence": ["pay"]}) == set()


def test_before_after_is_a_warning_not_a_block() -> None:
    findings = check(from_dict({**SOLID, "comparison": "before-after"}))
    assert [f.blocking for f in findings] == [False]


@pytest.mark.parametrize(
    "bad", [{"comparison": "anecdote"}, {"result_kind": "vibes"}, {"costs": [{"item": "x"}]}]
)
def test_invalid_input_is_rejected(bad: dict[str, object]) -> None:
    with pytest.raises(ValueError):
        from_dict({**SOLID, **bad})
