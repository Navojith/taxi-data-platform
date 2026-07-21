from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from etl.common.logger import get_logger
from etl.domain.audit.validation_batch import ValidationBatchAudit
from etl.persistence.mappers.audit.validation_batch_audit_mapper import ValidationBatchAuditMapper
from etl.persistence.models.audit.validation_batch import ValidationBatchAuditEntity
from etl.persistence.repositories.audit.interfaces.validation_batch_audit_repository import ValidationBatchAuditRepository


logger = get_logger(__name__)


class ValidationBatchAuditRepositoryImpl(
    ValidationBatchAuditRepository
):
    """
    implementation of ValidationBatchAuditRepository.
    """

    def __init__(
        self,
        session: Session,
    ):
        self.session = session


    def save(
        self,
        audit: ValidationBatchAudit,
    ) -> ValidationBatchAudit:

        model = (
            ValidationBatchAuditMapper
            .to_model(audit)
        )

        self.session.add(model)

        self.session.flush()

        logger.info(
            "validation_audit_saved",
            pipeline_run_uuid=str(
                model.pipeline_run_uuid
            ),
            batch_number=model.batch_number,
            rule=model.rule_name,
        )

        return (
            ValidationBatchAuditMapper
            .to_domain(model)
        )


    def save_many(
        self,
        audits: list[ValidationBatchAudit],
    ) -> None:

        if not audits:
            return

        models = [
            ValidationBatchAuditMapper.to_model(
                audit
            )
            for audit in audits
        ]

        self.session.add_all(models)

        self.session.flush()

        logger.info(
            "validation_audits_saved",
            count=len(models),
        )


    def find_by_pipeline_run(
        self,
        pipeline_run_uuid: UUID,
    ) -> list[ValidationBatchAudit]:

        models = (
            self.session.execute(
                select(
                    ValidationBatchAuditEntity
                ).where(
                    ValidationBatchAuditEntity.pipeline_run_uuid
                    == pipeline_run_uuid
                )
                .order_by(
                    ValidationBatchAuditEntity.batch_number,
                    ValidationBatchAuditEntity.rule_name,
                )
            )
            .scalars()
            .all()
        )

        return [
            ValidationBatchAuditMapper.to_domain(
                model
            )
            for model in models
        ]