import pytest

from youtube_analytics.cli import main


def test_cli_prints_clickbait_report(capsys, tmp_path):
    file_path = tmp_path / "stats.csv"
    file_path.write_text(
        "title,ctr,retention_rate\n"
        "Video 1,12,45\n"
        "Video 2,25,20\n"
        "Video 3,18,35\n",
        encoding="utf-8",
    )

    exit_code = main(
        ["--files", str(file_path), "--report", "clickbait"]
    )

    captured = capsys.readouterr()

    assert exit_code == 0
    assert "Video 2" in captured.out
    assert "Video 3" in captured.out
    assert "Video 1" not in captured.out
    assert "title" in captured.out
    assert "ctr" in captured.out
    assert "retention_rate" in captured.out


def test_cli_exits_with_error_for_missing_file(capsys, tmp_path):
    missing_file = tmp_path / "missing.csv"

    with pytest.raises(SystemExit) as exc_info:
        main(["--files", str(missing_file), "--report", "clickbait"])

    captured = capsys.readouterr()

    assert exc_info.value.code == 1
    assert "Cannot read file" in captured.err


def test_cli_exits_with_error_for_unknown_report(capsys, tmp_path):
    file_path = tmp_path / "stats.csv"
    file_path.write_text(
        "title,ctr,retention_rate\n"
        "Video 1,12,45\n",
        encoding="utf-8",
    )

    with pytest.raises(SystemExit) as exc_info:
        main(["--files", str(file_path), "--report", "unknown"])

    captured = capsys.readouterr()

    assert exc_info.value.code == 2
    assert "invalid choice" in captured.err


def test_cli_prints_empty_table_when_no_videos_match(capsys, tmp_path):
    file_path = tmp_path / "stats.csv"
    file_path.write_text(
        "title,ctr,retention_rate\n"
        "Video 1,10,45\n"
        "Video 2,15,40\n",
        encoding="utf-8",
    )

    exit_code = main(
        ["--files", str(file_path), "--report", "clickbait"]
    )

    captured = capsys.readouterr()

    assert exit_code == 0
    assert "title" in captured.out
    assert "ctr" in captured.out
    assert "retention_rate" in captured.out
    assert "Video 1" not in captured.out
    assert "Video 2" not in captured.out