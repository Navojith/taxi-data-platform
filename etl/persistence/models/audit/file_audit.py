from datetime import datetime
from typing import TYPE_CHECKING
from sqlalchemy import (
    BigInteger,
    DateTime,
    ForeignKey,
    Integer,
    String,
    Index,
    UUID
)
from sqlalchemy.orm import (
    Mapped,
    mapped_column,
    relationship,
)

from etl.common.database.base import Base

if TYPE_CHECKING:
    from etl.persistence.models.audit.pipeline_run import PipelineRunEntity

class FileAuditEntity(Base):
    __tablename__ = "etl_file_audit"
    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )
    filename: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )
    file_path: Mapped[str] = mapped_column(
        String(1024),
        nullable=False
    )
    file_size_bytes: Mapped[int] = mapped_column(
        BigInteger,
        nullable=False
    )
    checksum_sha256: Mapped[str] = mapped_column(
        String(64),
        nullable=False,
        unique=True
    )
    downloaded_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False
    )
    row_count: Mapped[int | None] = mapped_column(
        BigInteger,
        nullable=True
    )
    
    # --- Foreign Key Constraint ---
    pipeline_execution_id: Mapped[str | None] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("etl_pipeline_run.run_uuid", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )

    # --- ORM Relationship ---
    pipeline_run: Mapped["PipelineRunEntity | None"] = relationship(
        "PipelineRunEntity",
        back_populates="file_audits",
    )

    __table_args__ = (
        Index(
            "idx_file_audit_filename",
            "filename"
        ),
        Index(
            "idx_file_audit_downloaded_at",
            "downloaded_at"
        ),
    )