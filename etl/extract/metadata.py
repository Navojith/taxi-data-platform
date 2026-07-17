from datetime import datetime, timezone
from pathlib import Path
from pydantic import BaseModel

class FileAuditMetadata(BaseModel):
    filename: str
    path: str
    size_bytes: int
    created_at: datetime
    checksum_sha256: str | None
    row_count: int | None = None

def create_file_metadata(
    file_path: Path,
    checksum: str | None = None
):
    return FileAuditMetadata(
        filename=file_path.name,
        path=str(file_path),
        size_bytes=file_path.stat().st_size,
        created_at=datetime.now(timezone.utc),
        checksum_sha256=checksum
    )