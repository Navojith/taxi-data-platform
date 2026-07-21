from etl.domain.warehouse.dim_payment import (
    DimPayment
)
from etl.persistence.models.warehouse.dim_payment_entity import DimPaymentEntity


class DimPaymentMapper:
    """
    Maps between payment domain object
    and SQLAlchemy entity.
    """
    @staticmethod
    def to_entity(
        domain: DimPayment
    ) -> DimPaymentEntity:
        return DimPaymentEntity(
            payment_key=domain.payment_key,
            payment_type=domain.payment_type,
            payment_name=domain.payment_name
        )


    @staticmethod
    def to_domain(
        entity: DimPaymentEntity
    ) -> DimPayment:
        return DimPayment(
            payment_key=entity.payment_key,
            payment_type=entity.payment_type,
            payment_name=entity.payment_name
        )