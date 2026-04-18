from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class VideoMetrics:
    title: str
    ctr: float
    retention_rate: float