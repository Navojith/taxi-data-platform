from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal
from uuid import UUID


@dataclass(frozen=True, slots=True)
class FactTaxiTrip:
    """
    Domain model representing a taxi trip fact.

    This object represents the business entity
    after transformation and before persistence.
    """

    pickup_datetime_key: int
    drop_off_datetime_key: int
    pickup_location_key: int
    drop_off_location_key: int
    payment_key: int
    ratecode_key: int
    vendor_id: int
    passenger_count: int | None
    trip_distance: Decimal
    trip_duration_seconds: int
    store_and_fwd_flag: str | None
    fare_amount: Decimal
    extra: Decimal
    mta_tax: Decimal
    tip_amount: Decimal
    tolls_amount: Decimal
    improvement_surcharge: Decimal
    congestion_surcharge: Decimal | None
    airport_fee: Decimal | None
    total_amount: Decimal
    pipeline_run_id: UUID
    created_at: datetime | None = None