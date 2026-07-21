from etl.domain.warehouse.dim_datetime import (
    DimDatetime
)
from etl.persistence.models.warehouse.dim_date_entity import DimDatetimeEntity


class DimDatetimeMapper:
    """
    Maps between domain and SQLAlchemy entity.
    """


    @staticmethod
    def to_entity(
        domain: DimDatetime
    ) -> DimDatetimeEntity:
        return DimDatetimeEntity(
            datetime_key=domain.datetime_key,
            full_datetime=domain.full_datetime,
            date_value=domain.date_value,
            year=domain.year,
            quarter=domain.quarter,
            month=domain.month,
            month_name=domain.month_name,
            day=domain.day,
            day_name=domain.day_name,
            hour=domain.hour,
            minute=domain.minute,
            is_weekend=domain.is_weekend
        )



    @staticmethod
    def to_domain(
        entity: DimDatetimeEntity
    ) -> DimDatetime:
        return DimDatetime(
            datetime_key=entity.datetime_key,
            full_datetime=entity.full_datetime,
            date_value=entity.date_value,
            year=entity.year,
            quarter=entity.quarter,
            month=entity.month,
            month_name=entity.month_name,
            day=entity.day,
            day_name=entity.day_name,
            hour=entity.hour,
            minute=entity.minute,
            is_weekend=entity.is_weekend
        )