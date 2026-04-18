from abc import ABC, abstractmethod
from collections.abc import Sequence

from youtube_analytics.models import VideoMetrics


class BaseReport(ABC):
    """Base class for all reports."""

    name: str
    columns: tuple[str, ...]

    @abstractmethod
    def build(self, videos: Sequence[VideoMetrics]) -> list[dict[str, object]]:
        """Build report rows from video metrics."""