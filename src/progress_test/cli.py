"""Command line: progress-test check FILE | checklist | demo | tables."""

from __future__ import annotations

import argparse
from importlib import resources
from pathlib import Path

import yaml

from progress_test import __version__
from progress_test.checklists import render
from progress_test.proposal import Proposal, load
from progress_test.rules import Finding, check


def report(p: Proposal, findings: list[Finding]) -> str:
    lines = [f"Proposal: {p.title}"]
    if not findings:
        lines.append("  No gaps found by rules PT-01 to PT-10.")
    for f in findings:
        mark = "BLOCKING" if f.blocking else "warning "
        lines.append(f"  {f.rule} {mark} {f.message}")
    blocking = sum(f.blocking for f in findings)
    warnings = len(findings) - blocking
    lines.append(f"  Result: {blocking} blocking, {warnings} warning{'' if warnings == 1 else 's'}")
    return "\n".join(lines)


def _bundled(name: str) -> Proposal:
    with resources.as_file(resources.files("progress_test").joinpath(f"examples/{name}")) as path:
        return load(path)


def checklist_text() -> str:
    data = yaml.safe_load(resources.files("progress_test").joinpath("checklist.yaml").read_text())
    lines = []
    for item in data["items"]:
        mark = "blocking" if item["blocking"] else "warning "
        lines.append(f"{item['id']} {mark} {item['asks']}  Gap: {item['gap']}.")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="progress-test")
    parser.add_argument("--version", action="version", version=f"progress-test {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)
    one = sub.add_parser("check", help="check a proposal file (TOML or YAML)")
    one.add_argument("path", type=Path)
    sub.add_parser("checklist", help="print the YAML checklist the rules implement")
    sub.add_parser("demo", help="check the bundled MODEL proposals")
    sub.add_parser("tables", help="print the four checklists")
    args = parser.parse_args(argv)

    if args.command == "tables":
        print(render())
        return 0
    if args.command == "checklist":
        print(checklist_text())
        return 0
    if args.command == "demo":
        for name in ("gaps.yaml", "weak.toml", "solid.toml"):
            p = _bundled(name)
            print(report(p, check(p)))
        print("MODEL data: all three proposals are invented examples.")
        return 0
    p = load(args.path)
    findings = check(p)
    print(report(p, findings))
    return 1 if any(f.blocking for f in findings) else 0


if __name__ == "__main__":
    raise SystemExit(main())
