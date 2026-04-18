from youtube_analytics.models import VideoMetrics
from youtube_analytics.reports.clickbait import ClickbaitReport


def test_clickbait_report_filters_videos_by_ctr_and_retention_rate():
    videos = [
        VideoMetrics(title="Video 1", ctr=10.0, retention_rate=30.0),
        VideoMetrics(title="Video 2", ctr=20.0, retention_rate=50.0),
        VideoMetrics(title="Video 3", ctr=18.0, retention_rate=35.0),
    ]

    report = ClickbaitReport()

    rows = report.build(videos)

    assert rows == [
        {
            "title": "Video 3",
            "ctr": 18.0,
            "retention_rate": 35.0,
        }
    ]


def test_clickbait_report_sorts_rows_by_ctr_descending():
    videos = [
        VideoMetrics(title="Video 1", ctr=16.0, retention_rate=39.0),
        VideoMetrics(title="Video 2", ctr=25.0, retention_rate=20.0),
        VideoMetrics(title="Video 3", ctr=18.0, retention_rate=35.0),
    ]

    report = ClickbaitReport()

    rows = report.build(videos)

    assert [row["title"] for row in rows] == [
        "Video 2",
        "Video 3",
        "Video 1",
    ]


def test_clickbait_report_returns_empty_list_when_no_videos_match():
    videos = [
        VideoMetrics(title="Video 1", ctr=10.0, retention_rate=50.0),
        VideoMetrics(title="Video 2", ctr=15.0, retention_rate=40.0),
    ]

    report = ClickbaitReport()

    rows = report.build(videos)

    assert rows == []