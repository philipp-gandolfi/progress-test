"""Command line: progress-test check FILE | demo | tables."""

from __future__ import annotations

import argparse
from importlib import resources
from pathlib import Path

from progress_test import __version__
from progress_test.checklists import render
from progress_test.proposal import Proposal, from_dict, load
from progress_test.rules import Finding, check


def report(p: Proposal, findings: list[Finding]) -> str:
    lines = [f"Proposal: {p.title}"]
    if not findings:
        lines.append("  No gaps found by rules PT-01 to PT-10.")
    for f in findings:
        mark = "BLOCKING" if f.blocking else "warning "
        lines.append(f"  {f.rule} {mark} {f.message}")
    blocking = sum(f.blocking for f in findings)
    lines.append(f"  Result: {blocking} blocking, {len(findings) - blocking} warnings")
    return "\n".join(lines)


def _bundled(name: str) -> Proposal:
    import tomllib

    text = resources.files("progress_test").joinpath(f"examples/{name}.toml").read_text()
    return from_dict(tomllib.loads(text))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="progress-test")
    parser.add_argument("--version", action="version", version=f"progress-test {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)
    one = sub.add_parser("check", help="check a proposal file (TOML)")
    one.add_argument("path", type=Path)
    sub.add_parser("demo", help="check the two bundled MODEL proposals")
    sub.add_parser("tables", help="print the four checklists")
    args = parser.parse_args(argv)

    if args.command == "tables":
        print(render())
        return 0
    if args.command == "demo":
        for name in ("weak", "solid"):
            p = _bundled(name)
            print(report(p, check(p)))
        print("MODEL data: both proposals are invented examples.")
        return 0
    p = load(args.path)
    findings = check(p)
    print(report(p, findings))
    return 1 if any(f.blocking for f in findings) else 0


if __name__ == "__main__":
    raise SystemExit(main())
