from collections.abc import Iterable
from uuid import UUID

from etl.common.logger import get_logger
from etl.persistence.repositories.warehouse.interfaces.fact_taxi_trip_repository import FactTaxiTripRepository

logger = get_logger(__name__)


class FactTaxiTripService:

    def __init__(
        self,
        repository: FactTaxiTripRepository
    ):
        self.repository = repository


    def load_trips(
        self,
        trips: Iterable[dict],
        batch_size: int = 10000
    ) -> int:
        """
        Load transformed taxi trip records into fact table.

        Args:
            trips:
                Iterable of transformed fact records

            batch_size:
                Number of records inserted per transaction batch

        Returns:
            Number of inserted rows
        """

        logger.info(
            "fact_load_started",
            batch_size=batch_size
        )


        inserted_rows = self.repository.bulk_insert(
            trips=trips,
            batch_size=batch_size
        )


        logger.info(
            "fact_load_completed",
            inserted_rows=inserted_rows
        )


        return inserted_rows



    def count_loaded_trips(
        self,
        pipeline_run_id: UUID
    ) -> int:
        """
        Returns number of fact rows loaded
        for a pipeline execution.
        """

        return self.repository.count_by_pipeline_run(
            pipeline_run_id
        )