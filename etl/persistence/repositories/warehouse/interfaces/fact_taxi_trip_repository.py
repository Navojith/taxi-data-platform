from abc import ABC, abstractmethod
from collections.abc import Iterable

class FactTaxiTripRepository(ABC):

    @abstractmethod
    def bulk_insert(
        self,
        trips: Iterable[dict],
        batch_size: int = 10000
    ) -> int:
        """
        Insert large number of fact records.

        Returns:
            Number of inserted rows
        """
        raise NotImplementedError


    @abstractmethod
    def count_by_pipeline_run(
        self,
        pipeline_run_id: str
    ) -> int:
        raise NotImplementedError