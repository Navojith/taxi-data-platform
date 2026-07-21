from abc import ABC, abstractmethod
from datetime import datetime
from collections.abc import Iterable

class DimDatetimeRepository(ABC):

    @abstractmethod
    def find_key(
        self,
        value: datetime
    ) -> int | None:
        """
        Find surrogate key by datetime value.
        """
        raise NotImplementedError


    @abstractmethod
    def bulk_insert(
        self,
        records: Iterable[dict],
        batch_size: int = 10000
    ) -> int:
        """
        Bulk insert datetime dimension records.
        """
        raise NotImplementedError


    @abstractmethod
    def get_or_create(
        self,
        value: datetime
    ) -> int:
        """
        Returns existing surrogate key
        or creates a new dimension record.
        """
        raise NotImplementedError