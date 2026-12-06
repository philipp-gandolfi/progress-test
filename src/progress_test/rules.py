"""The rules: each one names a gap and says why it matters."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass

from progress_test.proposal import Proposal

GROSS_KINDS = {"spending", "activity", "gross-sales"}
WORKER_EVIDENCE = {"pay", "hours", "safety", "benefits", "skills", "job-quality"}


@dataclass(frozen=True)
class Finding:
    rule: str
    message: str
    blocking: bool


Rule = Callable[[Proposal], Finding | None]


def pt01(p: Proposal) -> Finding | None:
    if not p.problem:
        return Finding("PT-01", "No problem is named. A change needs a problem it solves.", True)
    return None


def pt02(p: Proposal) -> Finding | None:
    if not p.change or not p.measure:
        return Finding(
            "PT-02",
            "The change or the measure is missing: say what changes and what you will check.",
            True,
        )
    return None


def pt03(p: Proposal) -> Finding | None:
    if p.comparison == "none":
        return Finding(
            "PT-03",
            "No comparison at all: nothing shows what would have happened without the change.",
            True,
        )
    if p.comparison == "before-after":
        return Finding(
            "PT-03",
            "Only a before-and-after comparison: it cannot separate the change from "
            "everything else that happened in the same period.",
            False,
        )
    return None


def pt04(p: Proposal) -> Finding | None:
    if not p.costs:
        return Finding("PT-04", "No costs are listed. Gross savings are not a net benefit.", True)
    if not any(c.kind == "recurring" for c in p.costs):
        return Finding(
            "PT-04",
            "Only one-time costs: operation, upkeep and training continue after the start.",
            False,
        )
    return None


def pt05(p: Proposal) -> Finding | None:
    if not p.result_kind:
        return Finding("PT-05", "The kind of result is not named.", True)
    if p.result_kind == "gross-sales":
        return Finding(
            "PT-05",
            "Success is counted as gross sales. Sales are revenue before costs, not profit, "
            "and not a result people can use.",
            True,
        )
    if p.result_kind in GROSS_KINDS:
        return Finding(
            "PT-05",
            f"Success is counted as {p.result_kind}. Spending announced, activity and gross "
            "sales are commitments or volumes, not results people can use.",
            True,
        )
    return None


def pt06(p: Proposal) -> Finding | None:
    if p.review_date is None or not p.decision_rule:
        return Finding(
            "PT-06",
            "No review date or no rule for continuing, redesigning or stopping.",
            True,
        )
    return None


def pt07(p: Proposal) -> Finding | None:
    if not p.responsible:
        return Finding("PT-07", "Nobody is named as responsible for delivery and reporting.", True)
    return None


def pt08(p: Proposal) -> Finding | None:
    if not p.affected:
        return Finding(
            "PT-08",
            "No affected people are named: who carries the costs, and who may lose?",
            False,
        )
    return None


def pt09(p: Proposal) -> Finding | None:
    if not p.distribution:
        return Finding(
            "PT-09",
            "Only an average or a total is planned: a favorable average can hide losses.",
            False,
        )
    return None


def pt10(p: Proposal) -> Finding | None:
    if p.claims_worker_gain and not (set(p.worker_evidence) & WORKER_EVIDENCE):
        return Finding(
            "PT-10",
            "A gain for workers is claimed without evidence on pay, hours, safety, benefits "
            "or skills. Higher output per hour can coexist with unchanged wages.",
            True,
        )
    return None


RULES: list[Rule] = [pt01, pt02, pt03, pt04, pt05, pt06, pt07, pt08, pt09, pt10]


def check(p: Proposal) -> list[Finding]:
    return [f for f in (rule(p) for rule in RULES) if f is not None]
