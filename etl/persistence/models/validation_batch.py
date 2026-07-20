from datetime import datetime
from typing import TYPE_CHECKING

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

from sqlalchemy.orm import (
    Mapped,
    mapped_column,
    relationship,
)

from etl.common.database.base import Base
from etl.validation.models import ValidationSeverity

if TYPE_CHECKING:
    from etl.persistence.models.pipeline_run import PipelineRunEntity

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


    rule_name: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )


    severity: Mapped[ValidationSeverity] = mapped_column(
        Enum(
            ValidationSeverity,
            name="validation_severity",
        ),
        nullable=False,
    )


    failed_rows: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )


    message: Mapped[str] = mapped_column(
        Text,
        nullable=False,
    )


    duration_ms: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )


    validated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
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