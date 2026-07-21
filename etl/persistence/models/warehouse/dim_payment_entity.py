from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import relationship

from etl.common.database.base import Base


class DimPaymentEntity(Base):
    __tablename__ = "dim_payment"
    __table_args__ = {
        "schema": "warehouse"
    }

    payment_key: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )


    payment_type: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )


    payment_name: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    facts = relationship(
        "FactTaxiTripEntity",
        back_populates="payment"
    )