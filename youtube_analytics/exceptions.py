class YoutubeAnalyticsError(Exception):
    """Base application exception."""


class UnknownReportError(YoutubeAnalyticsError):
    """Raised when a requested report does not exist."""


class FileReadError(YoutubeAnalyticsError):
    """Raised when an input file cannot be read."""