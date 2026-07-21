from etl.domain.warehouse.dim_ratecode import (
    DimRateCode
)
from etl.persistence.models.warehouse.dim_ratecode_entity import DimRateCodeEntity


class DimRateCodeMapper:
    """
    Maps between DimRateCode domain object
    and SQLAlchemy persistence entity.
    """


    @staticmethod
    def to_entity(
        domain: DimRateCode
    ) -> DimRateCodeEntity:
        return DimRateCodeEntity(
            ratecode_key=domain.ratecode_key,
            rate_code=domain.rate_code,
            description=domain.description
        )


    @staticmethod
    def to_domain(
        entity: DimRateCodeEntity
    ) -> DimRateCode:
        return DimRateCode(
            ratecode_key=entity.ratecode_key,
            rate_code=entity.rate_code,
            description=entity.description
        )