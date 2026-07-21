from collections.abc import Iterable
from datetime import datetime

from sqlalchemy import (
    insert,
    select
)
from sqlalchemy.orm import Session

from etl.persistence.models.warehouse.dim_date_entity import DimDatetimeEntity
from etl.persistence.repositories.warehouse.interfaces.dim_datetime_repository import DimDatetimeRepository



class DimDatetimeRepositoryImpl(
    DimDatetimeRepository
):
    def __init__(
        self,
        session_factory
    ):
        self.session_factory = session_factory


    def find_key(
        self,
        value: datetime
    ) -> int | None:
        with self.session_factory() as session:
            stmt = (
                select(
                    DimDatetimeEntity.datetime_key
                )
                .where(
                    DimDatetimeEntity.full_datetime == value
                )
            )

            return session.scalar(stmt)



    def bulk_insert(
        self,
        records: Iterable[dict],
        batch_size: int = 10000
    ) -> int:
        inserted = 0
        iterator = iter(records)

        with self.session_factory() as session:
            with session.begin():
                while True:
                    batch = list(self._take_batch(iterator,batch_size))

                    if not batch:
                        break

                    session.execute(
                        insert(
                            DimDatetimeEntity.__table__
                        ),
                        batch
                    )


                    inserted += len(batch)


        return inserted



    def get_or_create(
        self,
        value: datetime
    ) -> int:

        existing = self.find_key(
            value
        )

        if existing:
            return existing


        entity = {
            "full_datetime": value,
            "date_value": value.date(),
            "year": value.year,
            "quarter": (
                (value.month - 1) // 3
            ) + 1,
            "month": value.month,
            "month_name": value.strftime("%B"),
            "day": value.day,
            "day_name": value.strftime("%A"),
            "hour": value.hour,
            "minute": value.minute,
            "is_weekend": value.weekday() >= 5,
        }


        with self.session_factory() as session:

            with session.begin():

                result = session.execute(
                    insert(
                        DimDatetimeEntity.__table__
                    )
                    .values(**entity)
                    .returning(
                        DimDatetimeEntity.datetime_key
                    )
                )


                return result.scalar_one()



    def _take_batch(
        self,
        iterator,
        size: int
    ):

        for _ in range(size):

            try:
                yield next(iterator)

            except StopIteration:
                return