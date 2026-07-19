from dataclasses import dataclass
from datetime import datetime

@dataclass(frozen=True, slots=True)
class BatchMetadata:
    """
    Metadata describing a single read batch.
    """
    filename: str
    batch_number: int
    rows: int
    columns: tuple[str, ...]
    extracted_at: datetime