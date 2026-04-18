import csv
from collections.abc import Mapping, Sequence
from pathlib import Path

from youtube_analytics.exceptions import FileReadError
from youtube_analytics.models import VideoMetrics


def read_videos(file_paths: Sequence[str | Path]) -> list[VideoMetrics]:
    """Read video metrics from all provided CSV files."""
    videos: list[VideoMetrics] = []

    for file_path in file_paths:
        videos.extend(_read_single_file(Path(file_path)))

    return videos


def _read_single_file(file_path: Path) -> list[VideoMetrics]:
    try:
        with file_path.open("r", encoding="utf-8", newline="") as csv_file:
            reader = csv.DictReader(csv_file)
            return [_row_to_video_metrics(row) for row in reader]
    except OSError as exc:
        raise FileReadError(f"Cannot read file: {file_path}") from exc


def _row_to_video_metrics(row: Mapping[str, str]) -> VideoMetrics:
    return VideoMetrics(
        title=row["title"],
        ctr=float(row["ctr"]),
        retention_rate=float(row["retention_rate"]),
    )