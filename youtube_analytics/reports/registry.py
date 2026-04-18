from youtube_analytics.exceptions import UnknownReportError
from youtube_analytics.reports.base import BaseReport
from youtube_analytics.reports.clickbait import ClickbaitReport

REPORTS: dict[str, type[BaseReport]] = {
    ClickbaitReport.name: ClickbaitReport,
}


def get_report(report_name: str) -> BaseReport:
    """Return a report instance by its name."""
    try:
        report_class = REPORTS[report_name]
    except KeyError as exc:
        raise UnknownReportError(f"Unknown report: {report_name}") from exc

    return report_class()


def get_available_report_names() -> tuple[str, ...]:
    """Return names of available reports."""
    return tuple(sorted(REPORTS))