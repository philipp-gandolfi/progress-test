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
