from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from uuid import UUID, uuid4


class PipelineStatus(str, Enum):
    """
    Lifecycle state of an ETL pipeline execution.
    """

    RUNNING = "RUNNING"
    SUCCESS = "SUCCESS"
    FAILED = "FAILED"



class PipelineStage(str, Enum):
    """
    Current processing stage.
    """
    INITIALIZED = "INITIALIZED"
    EXTRACT = "EXTRACT"
    VALIDATE = "VALIDATE"
    TRANSFORM = "TRANSFORM"
    LOAD = "LOAD"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"



@dataclass(slots=True)
class PipelineRun:
    """
    Domain entity representing a single ETL execution.
    """

    pipeline_name: str
    run_uuid: UUID = field(
        default_factory=uuid4
    )
    status: PipelineStatus = (
        PipelineStatus.RUNNING
    )
    stage: PipelineStage = (
        PipelineStage.INITIALIZED
    )
    started_at: datetime = field(
        default_factory=lambda:
            datetime.now(timezone.utc)
    )
    finished_at: datetime | None = None
    files_processed: int = 0
    rows_processed: int = 0
    rows_failed: int = 0

    def mark_stage(
        self,
        stage: PipelineStage,
    ) -> None:
        """
        Update current pipeline stage.
        """
        self.stage = stage

    def complete(self) -> None:
        """
        Mark pipeline execution successful.
        """
        self.status = (
            PipelineStatus.SUCCESS
        )
        self.stage = (
            PipelineStage.COMPLETED
        )
        self.finished_at = (
            datetime.now(timezone.utc)
        )

    def fail(self) -> None:
        """
        Mark pipeline execution failed.
        """
        self.status = (
            PipelineStatus.FAILED
        )
        self.stage = (
            PipelineStage.FAILED
        )
        self.finished_at = (
            datetime.now(timezone.utc)
        )

    def add_file_count(
        self,
        count: int = 1,
    ) -> None:
        """
        Increment processed files.
        """
        self.files_processed += count

    def add_processed_rows(
        self,
        count: int,
    ) -> None:
        """
        Increment processed row count.
        """
        self.rows_processed += count


    def add_failed_rows(
        self,
        count: int,
    ) -> None:
        """
        Increment failed row count.
        """
        self.rows_failed += count

    @property
    def duration_ms(self) -> int | None:
        """
        Calculate execution duration.
        """
        if not self.finished_at:
            return None
        duration = (
            self.finished_at
            -
            self.started_at
        )

        return int(
            duration.total_seconds()
            * 1000
        )