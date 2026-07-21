from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import (
    BigInteger,
    DateTime,
    Enum,
    Integer,
    String,
    UUID,
    func,
)

from sqlalchemy.orm import Mapped, mapped_column, relationship

from etl.common.database.base import Base
from etl.domain.audit.pipeline import PipelineStage, PipelineStatus

if TYPE_CHECKING:
    from etl.persistence.models.audit.file_audit import FileAuditEntity
    from etl.persistence.models.audit.validation_batch import ValidationBatchAuditEntity


class PipelineRunEntity(Base):
    """
    SQLAlchemy ORM model for ETL pipeline execution tracking.
    """

    __tablename__ = "etl_pipeline_run"


    id: Mapped[int] = mapped_column(
        BigInteger,
        primary_key=True,
        autoincrement=True,
    )


    run_uuid: Mapped[str] = mapped_column(
        UUID(as_uuid=True),
        nullable=False,
        unique=True,
        index=True,
    )


    pipeline_name: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
        index=True,
    )


    status: Mapped[PipelineStatus] = mapped_column(
        Enum(
            PipelineStatus,
            name="pipeline_status",
        ),
        nullable=False,
        default=PipelineStatus.RUNNING,
        index=True,
    )


    stage: Mapped[PipelineStage] = mapped_column(
        Enum(
            PipelineStage,
            name="pipeline_stage",
        ),
        nullable=False,
        default=PipelineStage.INITIALIZED,
        index=True,
    )


    started_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
    )


    finished_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )


    duration_ms: Mapped[int | None] = mapped_column(
        BigInteger,
        nullable=True,
    )


    files_processed: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=0,
    )


    rows_processed: Mapped[int] = mapped_column(
        BigInteger,
        nullable=False,
        default=0,
    )


    rows_failed: Mapped[int] = mapped_column(
        BigInteger,
        nullable=False,
        default=0,
    )


    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )

    # One-to-many: a single pipeline run can produce many file audit rows
    file_audits: Mapped[list["FileAuditEntity"]] = relationship(
        "FileAuditEntity",
        back_populates="pipeline_run",
    )

    # One-to-many: a single pipeline run can produce many validation batches rows
    validation_batches: Mapped[list["ValidationBatchAuditEntity"]] = relationship(
        "ValidationBatchAuditEntity",
        back_populates="pipeline_run",
    )