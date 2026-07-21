from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class DimLocation:
    """
    Domain model for taxi location dimension.

    Represents NYC taxi zones used for
    pickup and drop-off analysis.
    """
    location_id: int
    borough: str | None
    zone: str | None
    service_zone: str | None
    location_key: int | None = None