from abc import ABC, abstractmethod
from datetime import datetime

from etl.domain.audit.metadata import FileAuditMetadata


class FileAuditRepository(ABC):
    @abstractmethod
    def save(
        self,
        metadata: FileAuditMetadata,
    ) -> FileAuditMetadata:
        """
        Persist a file audit record.

        Returns the saved domain object.
        """
        raise NotImplementedError



    @abstractmethod
    def exists_by_checksum(
        self,
        checksum_sha256: str,
    ) -> bool:
        """
        Check whether a file with this checksum
        already exists.
        """
        raise NotImplementedError



    @abstractmethod
    def find_by_checksum(
        self,
        checksum_sha256: str,
    ) -> FileAuditMetadata | None:
        """
        Retrieve audit record by checksum.
        """
        raise NotImplementedError


    @abstractmethod
    def find_latest(
        self,
        filename: str,
    ) -> FileAuditMetadata | None:
        """
        Retrieve latest ingestion
        record for a filename.
        """
        raise NotImplementedError
    

    @abstractmethod
    def delete_before(
        self,
        timestamp: datetime,
    ) -> int:
        """
        Delete records older than timestamp.

        Returns number of deleted records.
        """
        raise NotImplementedError