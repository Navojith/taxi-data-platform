from etl.domain.warehouse.fact_taxi_trip import (
    FactTaxiTrip
)
from etl.persistence.models.warehouse.fact_taxi_trip import FactTaxiTripEntity

class FactTaxiTripMapper:
    @staticmethod
    def to_entity(
        domain: FactTaxiTrip
    ) -> FactTaxiTripEntity:

        return FactTaxiTripEntity(
            pickup_datetime_key=domain.pickup_datetime_key,
            drop_off_datetime_key=domain.drop_off_datetime_key,
            pickup_location_key=domain.pickup_location_key,
            drop_off_location_key=domain.drop_off_location_key,
            payment_key=domain.payment_key,
            ratecode_key=domain.ratecode_key,
            vendor_id=domain.vendor_id,
            passenger_count=domain.passenger_count,
            trip_distance=domain.trip_distance,
            trip_duration_seconds=domain.trip_duration_seconds,
            store_and_fwd_flag=domain.store_and_fwd_flag,
            fare_amount=domain.fare_amount,
            extra=domain.extra,
            mta_tax=domain.mta_tax,
            tip_amount=domain.tip_amount,
            tolls_amount=domain.tolls_amount,
            improvement_surcharge=domain.improvement_surcharge,
            congestion_surcharge=domain.congestion_surcharge,
            airport_fee=domain.airport_fee,
            total_amount=domain.total_amount,
            pipeline_run_id=domain.pipeline_run_id
        )


    @staticmethod
    def to_domain(
        entity: FactTaxiTripEntity
    ) -> FactTaxiTrip:

        return FactTaxiTrip(
            pickup_datetime_key=entity.pickup_datetime_key,
            drop_off_datetime_key=entity.drop_off_datetime_key,
            pickup_location_key=entity.pickup_location_key,
            drop_off_location_key=entity.drop_off_location_key,
            payment_key=entity.payment_key,
            ratecode_key=entity.ratecode_key,
            vendor_id=entity.vendor_id,
            passenger_count=entity.passenger_count,
            trip_distance=entity.trip_distance,
            trip_duration_seconds=entity.trip_duration_seconds,
            store_and_fwd_flag=entity.store_and_fwd_flag,
            fare_amount=entity.fare_amount,
            extra=entity.extra,
            mta_tax=entity.mta_tax,
            tip_amount=entity.tip_amount,
            tolls_amount=entity.tolls_amount,
            improvement_surcharge=entity.improvement_surcharge,
            congestion_surcharge=entity.congestion_surcharge,
            airport_fee=entity.airport_fee,
            total_amount=entity.total_amount,
            pipeline_run_id=entity.pipeline_run_id,
            created_at=entity.created_at
        )