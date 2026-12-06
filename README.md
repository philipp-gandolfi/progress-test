# progress-test

[![tests](https://github.com/philipp-gandolfi/progress-test/actions/workflows/tests.yml/badge.svg)](https://github.com/philipp-gandolfi/progress-test/actions/workflows/tests.yml)

**Before money goes into a program, a machine or a project, progress-test checks the proposal itself: is there a problem, a change, a result to judge, the full cost, a fair comparison and a date to decide again?**

Status: `alpha` · Apache 2.0 · Python 3.11–3.13 · standard library at runtime

## Try it in two minutes

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/philipp-gandolfi/progress-test?quickstart=1)

**No install:** open a codespace, wait until the terminal is ready (about two minutes), then run `progress-test demo`. A codespace runs on the free monthly hours of your own GitHub account.

With pip:

```sh
git clone https://github.com/philipp-gandolfi/progress-test
cd progress-test
python3 -m venv .venv && . .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -e .
progress-test demo
```

## What you will see

```text
Proposal: MODEL: Showroom for a regional furniture cluster
  PT-02 BLOCKING The change or the measure is missing: say what changes and what you will check.
  PT-03 warning  Only a before-and-after comparison: it cannot separate the change from everything else that happened in the same period.
  PT-05 BLOCKING Success is counted as gross sales. Sales are revenue before costs, not profit, and not a result people can use.
  PT-06 BLOCKING No review date or no rule for continuing, redesigning or stopping.
  Result: 3 blocking, 1 warning
Proposal: MODEL: Export push for a regional cluster
  PT-03 warning  Only a before-and-after comparison: it cannot separate the change from everything else that happened in the same period.
  PT-04 warning  Only one-time costs: operation, upkeep and training continue after the start.
  PT-05 BLOCKING Success is counted as activity. Spending announced, activity and gross sales are commitments or volumes, not results people can use.
  PT-06 BLOCKING No review date or no rule for continuing, redesigning or stopping.
  PT-07 BLOCKING Nobody is named as responsible for delivery and reporting.
  PT-08 warning  No affected people are named: who carries the costs, and who may lose?
  PT-09 warning  Only an average or a total is planned: a favorable average can hide losses.
  Result: 3 blocking, 4 warnings
Proposal: MODEL: Shared tool record in a 30-person machine shop
  No gaps found by rules PT-01 to PT-10.
  Result: 0 blocking, 0 warnings
MODEL data: all three proposals are invented examples.
```

## The problem

Proposals are often judged by what they promise: more sales, more output, a new system. A promise like that can be true and still useless for a decision. The money spent is a commitment, not a result. A before-and-after comparison cannot show what caused a change. A gross sale is not a profit, and an average gain does not show who gained.

## What it does

The checklist is a YAML file, [`checklist.yaml`](src/progress_test/checklist.yaml), with one item per rule; `progress-test checklist` prints it. At a minimum the check reports four gaps: a before-and-after comparison without a comparison group (PT-03), gross sales counted as the result as if they were profit (PT-05), no measure to check (PT-02) and no review date (PT-06). The bundled `gaps.yaml` contains all four, and a test holds the tool to them.

You describe a proposal in a short TOML or YAML file: the problem, the change, who acts, the measure that would show success, the comparison, the costs, the people who carry them and the date to decide again. `progress-test check proposal.toml` reads it and names each gap with a rule ID and the reason, for example:

| Rule | Finding |
|---|---|
| PT-03 | Only a before-and-after comparison: it cannot separate the change from everything else that happened. |
| PT-05 | Success is counted as spending or gross sales, not as a result people can use. |
| PT-06 | No review date or no rule for continuing, redesigning or stopping. |

`progress-test tables` prints the four checklists the rules come from: judging material progress, checking whether a change works, the questions for any place, and five priorities with who acts and what to judge. They come from the book *How America Gets Ahead* (Philipp Gandolfi, 2026).

## Run the checks

```sh
pip install -e ".[test]" ruff==0.16.9 mypy==2.4.1
ruff check . && ruff format --check .
mypy
pytest -q
```

## Status: alpha

The rules check the structure of a proposal, not its truth. A proposal can pass every rule and still rest on a wrong number. The two bundled examples are invented and marked MODEL. The rule set is version 0.1; each rule has a test, and new rules come in through an issue first.

## How this was built

Requirements, decision rules and acceptance criteria by Philipp Gandolfi. Implemented with AI coding assistants (Claude, ChatGPT); the model that builds a change never reviews it. Acceptance is based on the tests in this repository.

The review fields this project reports (problem, change, what to check, cost, comparison, review date) follow [progress-test](https://github.com/philipp-gandolfi/progress-test).

## Releases and security

Every release carries the wheel, the source archive, an SBOM and signed build provenance. Verify a download with `gh attestation verify <file> --repo philipp-gandolfi/progress-test`. Report a security problem privately, see [SECURITY.md](SECURITY.md).

## License

Apache 2.0, see [LICENSE](LICENSE).
