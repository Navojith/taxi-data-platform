from sqlalchemy import Integer, UniqueConstraint
from sqlalchemy import String
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import relationship

from etl.common.database.base import Base


class DimRateCodeEntity(Base):
    __tablename__ = "dim_ratecode"
    __table_args__ = (
        UniqueConstraint(
            "rate_code",
            name="uq_dim_rate_code"
        ),
        {
            "schema": "warehouse"
        }
    )


    ratecode_key: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )


    rate_code: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )


    description: Mapped[str] = mapped_column(
        String(150),
        nullable=False
    )

    facts = relationship(
        "FactTaxiTripEntity",
        back_populates="ratecode"
    )