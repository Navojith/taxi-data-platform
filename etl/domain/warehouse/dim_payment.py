from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class DimPayment:
    """
    Domain model for payment dimension.

    Represents taxi payment methods used
    for analytical reporting.
    """
    payment_type: int
    payment_name: str
    payment_key: int | None = None