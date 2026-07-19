from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

from etl.domain.audit.exceptions import (
    InvalidFileAuditError,
)

@dataclass(frozen=True, slots=True)
class FileAuditMetadata:
    filename: str
    file_path: str
    file_size_bytes: int
    checksum_sha256: str
    downloaded_at: datetime
    row_count: int | None = None
    pipeline_execution_id: str | None = None

    def __post_init__(self):
        self._validate()


    def _validate(self):
        if not self.filename:
            raise InvalidFileAuditError(
                "Filename cannot be empty"
            )


        if self.file_size_bytes < 0:
            raise InvalidFileAuditError(
                "File size cannot be negative"
            )

        if len(self.checksum_sha256) != 64:
            raise InvalidFileAuditError(
                "Invalid SHA256 checksum"
            )


        if not self.file_path:
            raise InvalidFileAuditError(
                "File path required"
            )



    @classmethod
    def from_file(
        cls,
        file_path: Path,
        checksum: str,
        row_count: int | None = None,
        pipeline_execution_id: str | None = None
    ):
        return cls(
            filename=file_path.name,
            file_path=str(file_path),
            file_size_bytes=file_path.stat().st_size,
            checksum_sha256=checksum,
            downloaded_at=datetime.now(
                timezone.utc
            ),
            row_count=row_count,
            pipeline_execution_id=pipeline_execution_id
        )