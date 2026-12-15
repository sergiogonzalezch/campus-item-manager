"""Single place to get the current time. Every date is stored in UTC (PT §7.1).

Phase 8 adds here the conversions from the institutional day to UTC.
"""

from datetime import UTC, datetime


def utc_now() -> datetime:
    """Current date and time with an explicit UTC zone. Use it instead of `datetime.now()`."""
    return datetime.now(UTC)
