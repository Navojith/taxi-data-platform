from dataclasses import dataclass, field
from datetime import datetime, timezone
from uuid import UUID

from etl.validation.models import ValidationSeverity


@dataclass(slots=True)
class ValidationBatchAudit:
    """
    Domain entity representing the result of
    executing one validation rule against one batch.
    """

    pipeline_run_uuid: UUID
    file_name: str
    batch_number: int
    rule_name: str
    severity: ValidationSeverity
    failed_rows: int
    message: str
    duration_ms: int

    validated_at: datetime = field(
        default_factory=lambda:
            datetime.now(timezone.utc)
    )