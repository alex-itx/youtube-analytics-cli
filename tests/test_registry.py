import pytest

from youtube_analytics.exceptions import UnknownReportError
from youtube_analytics.reports.clickbait import ClickbaitReport
from youtube_analytics.reports.registry import (
    get_available_report_names,
    get_report,
)


def test_get_report_returns_clickbait_report():
    report = get_report("clickbait")

    assert isinstance(report, ClickbaitReport)


def test_get_report_raises_error_for_unknown_report():
    with pytest.raises(UnknownReportError, match="Unknown report"):
        get_report("unknown")


def test_get_available_report_names_returns_registered_reports():
    report_names = get_available_report_names()

    assert report_names == ("clickbait",)