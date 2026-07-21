from collections.abc import Iterable
from itertools import islice
import uuid

from sqlalchemy import func, insert, select
from sqlalchemy.orm import Session

from etl.persistence.models.warehouse.fact_taxi_trip import FactTaxiTripEntity
from etl.persistence.repositories.warehouse.interfaces.fact_taxi_trip_repository import FactTaxiTripRepository

class FactTaxiTripRepositoryImpl(FactTaxiTripRepository):

    def __init__(self, session_factory):
        self.session_factory = session_factory

    def bulk_insert(
        self, 
        trips: Iterable[dict], 
        batch_size: int = 10_000
    ) -> int:
        """Executes high-performance set-based bulk insertion using SQLAlchemy Core."""
        inserted = 0
        iterator = iter(trips)

        with self.session_factory() as session:
            with session.begin():  # Manages transaction commit/rollback automatically
                while True:
                    # Efficiently slice the iterable into chunked lists
                    batch = list(islice(iterator, batch_size))
                    if not batch:
                        break

                    self._insert_batch(session, batch)
                    inserted += len(batch)

        return inserted

    def _insert_batch(self, session: Session, batch: list[dict]) -> None:
        """Executes bulk SQL INSERT without instantiating Python ORM objects."""
        stmt = insert(FactTaxiTripEntity)
        session.execute(stmt, batch)

    def count_by_pipeline_run(self, pipeline_run_id: str | uuid.UUID) -> int:
        """Queries count of records associated with a specific pipeline run."""
        with self.session_factory() as session:
            stmt = select(func.count(FactTaxiTripEntity.trip_key)).where(
                FactTaxiTripEntity.pipeline_run_id == pipeline_run_id
            )
            return session.scalar(stmt) or 0