

from dataclasses import asdict

from etl.domain.audit.validation_batch import ValidationBatchAudit
from etl.persistence.models.audit.validation_batch import ValidationBatchAuditEntity
from etl.validation.models import ValidationIssue, ValidationSeverity


class ValidationBatchAuditMapper:
    """
    Maps between ValidationBatchAudit domain entities
    and SQLAlchemy ORM models.
    """

    @staticmethod
    def to_model(
        domain: ValidationBatchAudit,
    ) -> ValidationBatchAuditEntity:
        """
        Convert a domain entity into a SQLAlchemy model.
        """

        # Serialize dataclass objects into plain dicts for JSONB
        issues_json = [asdict(issue) for issue in domain.validation_issues]

        return ValidationBatchAuditEntity(
            pipeline_execution_id=domain.pipeline_run_uuid,
            file_name=domain.file_name,
            batch_number=domain.batch_number,
            validation_issues=issues_json,
            validated_at=domain.validated_at,
            batch_size=domain.batch_size
        )

    @staticmethod
    def to_domain(
        model: ValidationBatchAuditEntity,
    ) -> ValidationBatchAudit:
        """
        Convert a SQLAlchemy model into a domain entity.
        """
        validation_issues: list[ValidationIssue] = []

        # Deserialize JSONB dicts back into ValidationIssue dataclasses
        for issue_dict in model.validation_issues:
            vi = ValidationIssue(
                rule=issue_dict["rule"],
                severity=ValidationSeverity(issue_dict["severity"]),
                message=issue_dict["message"],
                failed_rows=issue_dict["failed_rows"],
            )
            validation_issues.append(vi)

        return ValidationBatchAudit(
            pipeline_run_uuid=model.pipeline_execution_id,
            file_name=model.file_name,
            batch_number=model.batch_number,
            validation_issues=validation_issues,
            batch_size=model.batch_size,
            validated_at=model.validated_at,
        )