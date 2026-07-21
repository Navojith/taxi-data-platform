from uuid import UUID

from etl.common.logger import get_logger
from etl.domain.audit.validation_batch import ValidationBatchAudit
from etl.persistence.repositories.audit.interfaces.validation_batch_audit_repository import ValidationBatchAuditRepository

logger = get_logger(__name__)


class ValidationBatchAuditService:
    """
    Application service responsible for persisting
    validation audit records.
    """

    def __init__(
        self,
        repository: ValidationBatchAuditRepository,
    ):
        self.repository = repository


    def register(
        self,
        audit: ValidationBatchAudit,
    ) -> ValidationBatchAudit:
        """
        Persist a single validation audit record.
        """

        saved = self.repository.save(audit)

        logger.info(
            "validation_audit_registered",
            pipeline_run_uuid=str(saved.pipeline_run_uuid),
            batch_number=saved.batch_number,
            rule=saved.rule_name,
        )

        return saved


    def register_many(
        self,
        audits: list[ValidationBatchAudit],
    ) -> None:
        """
        Persist multiple validation audit records.
        """

        if not audits:
            return

        self.repository.save_many(audits)

        logger.info(
            "validation_audits_registered",
            count=len(audits),
            pipeline_run_uuid=str(
                audits[0].pipeline_run_uuid
            ),
        )


    def get_pipeline_validation_results(
        self,
        pipeline_run_uuid: UUID,
    ) -> list[ValidationBatchAudit]:
        """
        Retrieve all validation audit records
        for a pipeline execution.
        """

        return self.repository.find_by_pipeline_run(
            pipeline_run_uuid
        )