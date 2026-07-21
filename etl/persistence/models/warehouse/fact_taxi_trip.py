from datetime import datetime

from sqlalchemy import (
    BigInteger,
    DateTime,
    ForeignKey,
    Index,
    Integer,
    Numeric,
    func,
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import (
    Mapped,
    mapped_column,
    relationship,
)

from etl.common.database.base import Base


class FactTaxiTripEntity(Base):

    __tablename__ = "fact_taxi_trips"

    __table_args__ = (
        Index(
            "ix_fact_trip_pickup_datetime",
            "pickup_datetime_key",
        ),

        Index(
            "ix_fact_trip_pickup_location",
            "pickup_location_key",
        ),

        Index(
            "ix_fact_trip_drop_off_location",
            "drop_off_location_key",
        ),

        Index(
            "ix_fact_trip_pipeline_run",
            "pipeline_run_id",
        ),

        {
            "schema": "warehouse"
        }
    )


    #
    # Surrogate Key
    #

    trip_key: Mapped[int] = mapped_column(
        BigInteger,
        primary_key=True,
        autoincrement=True
    )


    #
    # Dimension Foreign Keys
    #


    pickup_datetime_key: Mapped[int] = mapped_column(
        ForeignKey(
            "warehouse.dim_datetime.datetime_key",
            ondelete="RESTRICT"
        ),
        nullable=False
    )


    drop_off_datetime_key: Mapped[int] = mapped_column(
        ForeignKey(
            "warehouse.dim_datetime.datetime_key",
            ondelete="RESTRICT"
        ),
        nullable=False
    )


    pickup_location_key: Mapped[int] = mapped_column(
        ForeignKey(
            "warehouse.dim_location.location_key",
            ondelete="RESTRICT"
        ),
        nullable=False
    )


    drop_off_location_key: Mapped[int] = mapped_column(
        ForeignKey(
            "warehouse.dim_location.location_key",
            ondelete="RESTRICT"
        ),
        nullable=False
    )


    ratecode_key: Mapped[int] = mapped_column(
        ForeignKey(
            "warehouse.dim_ratecode.ratecode_key",
            ondelete="RESTRICT"
        ),
        nullable=False
    )

    payment_key: Mapped[int] = mapped_column(
        ForeignKey(
            "warehouse.dim_payment.payment_key",
            ondelete="RESTRICT"
        ),
        nullable=False
    )


    #
    # Trip Attributes
    #


    passenger_count: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True
    )


    trip_distance: Mapped[float] = mapped_column(
        Numeric(
            precision=10,
            scale=2
        ),
        nullable=False
    )


    trip_duration_seconds: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )


    store_and_fwd_flag: Mapped[str | None] = mapped_column(
        nullable=True
    )

    vendor_id: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )


    #
    # Measures
    #


    fare_amount: Mapped[float] = mapped_column(
        Numeric(
            precision=12,
            scale=2
        ),
        nullable=False
    )


    extra: Mapped[float] = mapped_column(
        Numeric(
            precision=12,
            scale=2
        ),
        nullable=False
    )


    mta_tax: Mapped[float] = mapped_column(
        Numeric(
            precision=12,
            scale=2
        ),
        nullable=False
    )


    tip_amount: Mapped[float] = mapped_column(
        Numeric(
            precision=12,
            scale=2
        ),
        nullable=False
    )


    tolls_amount: Mapped[float] = mapped_column(
        Numeric(
            precision=12,
            scale=2
        ),
        nullable=False
    )


    improvement_surcharge: Mapped[float] = mapped_column(
        Numeric(
            precision=12,
            scale=2
        ),
        nullable=False
    )


    congestion_surcharge: Mapped[float | None] = mapped_column(
        Numeric(
            precision=12,
            scale=2
        ),
        nullable=True
    )


    airport_fee: Mapped[float | None] = mapped_column(
        Numeric(
            precision=12,
            scale=2
        ),
        nullable=True
    )


    total_amount: Mapped[float] = mapped_column(
        Numeric(
            precision=12,
            scale=2
        ),
        nullable=False
    )


    #
    # Pipeline Audit Lineage
    #


    pipeline_run_id: Mapped[str] = mapped_column(
        UUID(as_uuid=True),
        nullable=False
    )


    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )


    #
    # Relationships
    #


    pickup_datetime = relationship(
        "DimDatetimeEntity",
        foreign_keys=[
            pickup_datetime_key
        ],
        back_populates="pickup_facts",
        lazy="raise"
    )


    drop_off_datetime = relationship(
        "DimDatetimeEntity",
        foreign_keys=[
            drop_off_datetime_key
        ],
        back_populates="drop_off_facts",
        lazy="raise"
    )


    pickup_location = relationship(
        "DimLocationEntity",
        foreign_keys=[
            pickup_location_key
        ],
        back_populates="pickup_facts",
        lazy="raise"
    )


    drop_off_location = relationship(
        "DimLocationEntity",
        foreign_keys=[
            drop_off_location_key
        ],
        back_populates="drop_off_facts",
        lazy="raise"
    )


    payment = relationship(
        "DimPaymentEntity",
        back_populates="facts",
        lazy="raise"
    )


    ratecode = relationship(
        "DimRateCodeEntity",
        back_populates="facts",
        lazy="raise"
    )
