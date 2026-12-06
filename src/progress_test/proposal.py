"""A proposal as plain data, read from TOML."""

from __future__ import annotations

import tomllib
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path
from typing import Any

import yaml

COMPARISONS = {"none", "before-after", "comparison-group", "randomized"}
RESULT_KINDS = {
    "spending",
    "activity",
    "gross-sales",
    "profit",
    "value-added",
    "earnings",
    "service-delivered",
    "outcome",
}


@dataclass(frozen=True)
class Cost:
    item: str
    kind: str  # "one-time" or "recurring"


@dataclass(frozen=True)
class Proposal:
    title: str
    problem: str = ""
    change: str = ""
    responsible: str = ""
    measure: str = ""
    result_kind: str = ""
    comparison: str = "none"
    distribution: bool = False
    costs: list[Cost] = field(default_factory=list)
    affected: list[str] = field(default_factory=list)
    review_date: date | None = None
    decision_rule: str = ""
    claims_worker_gain: bool = False
    worker_evidence: list[str] = field(default_factory=list)


def _str(data: dict[str, Any], key: str) -> str:
    value = data.get(key, "")
    if not isinstance(value, str):
        raise ValueError(f"{key} must be text")
    return value.strip()


def from_dict(data: dict[str, Any]) -> Proposal:
    comparison = _str(data, "comparison") or "none"
    if comparison not in COMPARISONS:
        raise ValueError(f"comparison must be one of {sorted(COMPARISONS)}")
    result_kind = _str(data, "result_kind")
    if result_kind and result_kind not in RESULT_KINDS:
        raise ValueError(f"result_kind must be one of {sorted(RESULT_KINDS)}")
    costs = []
    for raw in data.get("costs", []):
        kind = str(raw.get("kind", "")).strip()
        if kind not in {"one-time", "recurring"}:
            raise ValueError("each cost needs kind = 'one-time' or 'recurring'")
        costs.append(Cost(item=str(raw.get("item", "")).strip(), kind=kind))
    review = data.get("review_date")
    if review is not None and not isinstance(review, date):
        raise ValueError("review_date must be a date, for example 2027-06-30")
    return Proposal(
        title=_str(data, "title") or "untitled",
        problem=_str(data, "problem"),
        change=_str(data, "change"),
        responsible=_str(data, "responsible"),
        measure=_str(data, "measure"),
        result_kind=result_kind,
        comparison=comparison,
        distribution=bool(data.get("distribution", False)),
        costs=costs,
        affected=[str(a).strip() for a in data.get("affected", []) if str(a).strip()],
        review_date=review,
        decision_rule=_str(data, "decision_rule"),
        claims_worker_gain=bool(data.get("claims_worker_gain", False)),
        worker_evidence=[str(w).strip() for w in data.get("worker_evidence", [])],
    )


def load(path: Path) -> Proposal:
    """Read a proposal from TOML, or from YAML when the file ends in .yaml or .yml."""
    if path.suffix.lower() in {".yaml", ".yml"}:
        data = yaml.safe_load(path.read_text()) or {}
        if not isinstance(data, dict):
            raise ValueError("a YAML proposal must be a mapping")
        return from_dict(data)
    with path.open("rb") as handle:
        return from_dict(tomllib.load(handle))
