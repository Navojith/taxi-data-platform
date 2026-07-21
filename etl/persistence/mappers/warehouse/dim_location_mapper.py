from etl.domain.warehouse.dim_location import (
    DimLocation
)
from etl.persistence.models.warehouse.dim_location_entity import DimLocationEntity



class DimLocationMapper:
    """
    Mapper between DimLocation domain model
    and SQLAlchemy persistence entity.
    """


    @staticmethod
    def to_entity(
        domain: DimLocation
    ) -> DimLocationEntity:
        return DimLocationEntity(
            location_key=domain.location_key,
            location_id=domain.location_id,
            borough=domain.borough,
            zone=domain.zone,
            service_zone=domain.service_zone
        )


    @staticmethod
    def to_domain(
        entity: DimLocationEntity
    ) -> DimLocation:
        return DimLocation(
            location_key=entity.location_key,
            location_id=entity.location_id,
            borough=entity.borough,
            zone=entity.zone,
            service_zone=entity.service_zone
        )