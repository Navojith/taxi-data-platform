from dataclasses import dataclass
from datetime import datetime, date


@dataclass(frozen=True, slots=True)
class DimDatetime:
    """
    Domain model for datetime dimension.

    Represents a unique datetime grain used
    for analytical time-based queries.
    """
    full_datetime: datetime
    date_value: date
    year: int
    quarter: int
    month: int
    month_name: str
    day: int
    day_name: str
    hour: int
    minute: int
    is_weekend: bool
    datetime_key: int | None = None