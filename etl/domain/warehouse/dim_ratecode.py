from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class DimRateCode:
    """
    Domain model for taxi rate code dimension.

    Represents the rate pricing category
    used by NYC taxi trips.
    """
    rate_code: int
    description: str
    ratecode_key: int | None = None