from collections.abc import Sequence

from youtube_analytics.models import VideoMetrics
from youtube_analytics.reports.base import BaseReport


class ClickbaitReport(BaseReport):
    """Report with videos that have high CTR and low retention."""

    name = "clickbait"
    columns = ("title", "ctr", "retention_rate")

    min_ctr = 15
    max_retention_rate = 40

    def build(self, videos: Sequence[VideoMetrics]) -> list[dict[str, object]]:
        """Build rows for videos matching clickbait criteria."""
        filtered_videos = [
            video
            for video in videos
            if (
                video.ctr > self.min_ctr
                and video.retention_rate < self.max_retention_rate
            )
        ]

        sorted_videos = sorted(
            filtered_videos,
            key=lambda video: video.ctr,
            reverse=True,
        )

        return [
            {
                "title": video.title,
                "ctr": video.ctr,
                "retention_rate": video.retention_rate,
            }
            for video in sorted_videos
        ]