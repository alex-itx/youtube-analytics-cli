import argparse
from collections.abc import Sequence

from youtube_analytics.csv_reader import read_videos
from youtube_analytics.exceptions import YoutubeAnalyticsError
from youtube_analytics.reports.registry import (
    get_available_report_names,
    get_report,
)
from youtube_analytics.table_renderer import render_table


def build_parser() -> argparse.ArgumentParser:
    """Create CLI argument parser."""
    parser = argparse.ArgumentParser(
        description="Generate reports from YouTube video CSV stats.",
    )
    parser.add_argument(
        "--files",
        nargs="+",
        required=True,
        help="Paths to CSV files with video metrics.",
    )
    parser.add_argument(
        "--report",
        required=True,
        choices=get_available_report_names(),
        help="Report name.",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Run the CLI application."""
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        videos = read_videos(args.files)
        report = get_report(args.report)
        rows = report.build(videos)
        table = render_table(report.columns, rows)
    except YoutubeAnalyticsError as exc:
        parser.exit(status=1, message=f"Error: {exc}\n")

    print(table)
    return 0