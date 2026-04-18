import pytest

from youtube_analytics.csv_reader import read_videos
from youtube_analytics.exceptions import FileReadError


def test_read_videos_reads_rows_from_single_file(tmp_path):
    file_path = tmp_path / "stats.csv"
    file_path.write_text(
        "title,ctr,retention_rate\n"
        "Video 1,12,45\n"
        "Video 2,18,35\n",
        encoding="utf-8",
    )

    videos = read_videos([file_path])

    assert len(videos) == 2
    assert videos[0].title == "Video 1"
    assert videos[0].ctr == 12.0
    assert videos[0].retention_rate == 45.0

    assert videos[1].title == "Video 2"
    assert videos[1].ctr == 18.0
    assert videos[1].retention_rate == 35.0


def test_read_videos_reads_rows_from_multiple_files(tmp_path):
    first_file = tmp_path / "stats1.csv"
    second_file = tmp_path / "stats2.csv"

    first_file.write_text(
        "title,ctr,retention_rate\n"
        "Video 1,12,45\n",
        encoding="utf-8",
    )
    second_file.write_text(
        "title,ctr,retention_rate\n"
        "Video 2,18,35\n",
        encoding="utf-8",
    )

    videos = read_videos([first_file, second_file])

    assert len(videos) == 2
    assert [video.title for video in videos] == ["Video 1", "Video 2"]


def test_read_videos_raises_file_read_error_for_missing_file(tmp_path):
    missing_file = tmp_path / "missing.csv"

    with pytest.raises(FileReadError, match="Cannot read file"):
        read_videos([missing_file])