from datetime import datetime, timezone
from typing import TYPE_CHECKING, Any

from sqlalchemy import (
    BigInteger,
    DateTime,
    Enum,
    ForeignKey,
    Integer,
    String,
    Text,
    UUID,
    func,
)
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import (
    Mapped,
    mapped_column,
    relationship,
)

from etl.common.database.base import Base
from etl.validation.models import ValidationSeverity

if TYPE_CHECKING:
    from etl.persistence.models.audit.pipeline_run import PipelineRunEntity

class ValidationBatchAuditEntity(Base):
    """
    Persistence model for validation audit records.
    """

    __tablename__ = "etl_validation_batch_audit"


    id: Mapped[int] = mapped_column(
        BigInteger,
        primary_key=True,
        autoincrement=True,
    )


    pipeline_execution_id: Mapped[str] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("etl_pipeline_run.run_uuid", ondelete="SET NULL"),
        nullable=False,
        index=True,
    )


    file_name: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
        index=True,
    )


    batch_number: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )

    batch_size: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )

    # Stores list[ValidationIssue] serialized as JSON/JSONB
    validation_issues: Mapped[list[dict[str, Any]]] = mapped_column(
        JSONB,
        nullable=False,
        default=list,
    )

    validated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
    )


    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )

    # --- ORM Relationship ---
    pipeline_run: Mapped["PipelineRunEntity | None"] = relationship(
        "PipelineRunEntity",
        back_populates="validation_batches",
    )