from sqlalchemy import Integer, UniqueConstraint
from sqlalchemy import String
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import relationship

from etl.common.database.base import Base


class DimLocationEntity(Base):
    __tablename__ = "dim_location"
    __table_args__ = (
        UniqueConstraint(
            "location_id",
            name="uq_dim_location_id"
        ),
        {
            "schema": "warehouse"
        }
    )


    location_key: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )


    location_id: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )


    borough: Mapped[str | None] = mapped_column(
        String(100)
    )


    zone: Mapped[str | None] = mapped_column(
        String(150)
    )


    service_zone: Mapped[str | None] = mapped_column(
        String(100)
    )

    pickup_facts = relationship(
        "FactTaxiTripEntity",
        foreign_keys="FactTaxiTripEntity.pickup_location_key",
        back_populates="pickup_location"
    )

    drop_off_facts = relationship(
        "FactTaxiTripEntity",
        foreign_keys="FactTaxiTripEntity.drop_off_location_key",
        back_populates="drop_off_location"
    )