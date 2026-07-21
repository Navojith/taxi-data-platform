from abc import ABC, abstractmethod
from uuid import UUID

from etl.domain.audit.validation_batch import ValidationBatchAudit


class ValidationBatchAuditRepository(ABC):
    """
    Repository contract for validation audit persistence.
    """

    @abstractmethod
    def save(
        self,
        audit: ValidationBatchAudit,
    ) -> ValidationBatchAudit:
        """
        Persist a single validation audit record.
        """
        raise NotImplementedError


    @abstractmethod
    def save_many(
        self,
        audits: list[ValidationBatchAudit],
    ) -> None:
        """
        Persist multiple validation audit records efficiently.
        """
        raise NotImplementedError


    @abstractmethod
    def find_by_pipeline_run(
        self,
        pipeline_run_uuid: UUID,
    ) -> list[ValidationBatchAudit]:
        """
        Retrieve all validation audit records
        for a pipeline execution.
        """
        raise NotImplementedError