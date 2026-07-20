

from etl.domain.audit.validation_batch import ValidationBatchAudit
from etl.persistence.models.validation_batch import ValidationBatchAuditEntity


class ValidationBatchAuditMapper:
    """
    Maps between ValidationBatchAudit domain entities
    and SQLAlchemy ORM models.
    """

    @staticmethod
    def to_model(
        entity: ValidationBatchAudit,
    ) -> ValidationBatchAuditEntity:
        """
        Convert a domain entity into a SQLAlchemy model.
        """

        return ValidationBatchAuditEntity(
            pipeline_run_uuid=entity.pipeline_run_uuid,
            file_name=entity.file_name,
            batch_number=entity.batch_number,
            rule_name=entity.rule_name,
            severity=entity.severity,
            failed_rows=entity.failed_rows,
            message=entity.message,
            duration_ms=entity.duration_ms,
            validated_at=entity.validated_at,
        )

    @staticmethod
    def to_domain(
        model: ValidationBatchAuditEntity,
    ) -> ValidationBatchAudit:
        """
        Convert a SQLAlchemy model into a domain entity.
        """

        return ValidationBatchAudit(
            pipeline_run_uuid=model.pipeline_run_uuid,
            file_name=model.file_name,
            batch_number=model.batch_number,
            rule_name=model.rule_name,
            severity=model.severity,
            failed_rows=model.failed_rows,
            message=model.message,
            duration_ms=model.duration_ms,
            validated_at=model.validated_at,
        )