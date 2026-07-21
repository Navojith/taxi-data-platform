from datetime import datetime

from sqlalchemy import BigInteger, Boolean, Integer
from sqlalchemy import Date
from sqlalchemy import String
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship

from etl.common.database.base import Base


class DimDatetimeEntity(Base):
    __tablename__ = "dim_datetime"
    __table_args__ = {
        "schema": "warehouse"
    }

    datetime_key: Mapped[int] = mapped_column(
        BigInteger,
        primary_key=True,
        autoincrement=True
    )


    full_datetime: Mapped[datetime] = mapped_column(
        nullable=False
    )


    date_value: Mapped[Date] = mapped_column(
        Date,
        nullable=False
    )


    year: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )


    quarter: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )


    month: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )


    month_name: Mapped[str] = mapped_column(
        String(20),
        nullable=False
    )


    day: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )


    day_name: Mapped[str] = mapped_column(
        String(20),
        nullable=False
    )


    hour: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )


    minute: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )


    is_weekend: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False
    )

    facts = relationship(
        "FactTaxiTripEntity",
        back_populates="pickup_datetime"
    )