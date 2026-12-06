from pathlib import Path

from progress_test.cli import main


def test_demo_runs(capsys) -> None:  # type: ignore[no-untyped-def]
    assert main(["demo"]) == 0
    out = capsys.readouterr().out
    assert "PT-05" in out and "MODEL" in out


def test_tables_lists_all_four(capsys) -> None:  # type: ignore[no-untyped-def]
    assert main(["tables"]) == 0
    out = capsys.readouterr().out
    for heading in ("1. Judging", "2. Checking", "3. Two places", "4. Five priorities"):
        assert heading in out


def test_check_exit_code(tmp_path: Path) -> None:
    bad = tmp_path / "bad.toml"
    bad.write_text('title = "x"\n')
    assert main(["check", str(bad)]) == 1
    good = Path(__file__).parents[1] / "src/progress_test/examples/solid.toml"
    assert main(["check", str(good)]) == 0


def test_yaml_proposal_reports_the_four_required_gaps(capsys) -> None:  # type: ignore[no-untyped-def]
    from importlib import resources

    with resources.as_file(resources.files("progress_test").joinpath("examples/gaps.yaml")) as path:
        assert main(["check", str(path)]) == 1
    out = capsys.readouterr().out
    assert "PT-03" in out and "before-and-after" in out  # before and after without comparison
    assert "PT-05" in out and "not profit" in out  # gross sales counted as profit
    assert "PT-02" in out  # no measure to check
    assert "PT-06" in out and "No review date" in out  # no review date


def test_checklist_yaml_matches_the_rules(capsys) -> None:  # type: ignore[no-untyped-def]
    from importlib import resources

    import yaml

    from progress_test.rules import RULES

    data = yaml.safe_load(resources.files("progress_test").joinpath("checklist.yaml").read_text())
    ids = [i["id"] for i in data["items"]]
    assert ids == [f"PT-{n:02d}" for n in range(1, len(RULES) + 1)]
    assert main(["checklist"]) == 0
    assert "PT-10" in capsys.readouterr().out
