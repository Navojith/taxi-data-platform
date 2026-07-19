from pathlib import Path
from datetime import datetime, timezone
from collections.abc import Iterator
import pyarrow as pa
import pyarrow.parquet as pq

from etl.common.logger import get_logger
from etl.load.exceptions import ParquetReadError
from etl.load.models import BatchMetadata

logger = get_logger(__name__)

class ParquetBatchReader:
    """
    Memory-efficient parquet batch reader.

    Responsibilities:

    - Open parquet files
    - Read row groups incrementally
    - Apply column projection
    - Produce bounded-size batches
    """
    def __init__(
        self,
        batch_size: int = 50000,
    ):
        if batch_size <= 0:
            raise ValueError(
                "batch_size must be positive"
            )
        self.batch_size = batch_size

    def read(
        self,
        file_path: Path,
        columns: list[str] | None = None,
    ) -> Iterator[tuple[pa.Table, BatchMetadata]]:
        if not file_path.exists():
            raise FileNotFoundError(
                file_path
            )

        try:
            parquet = pq.ParquetFile(
                file_path
            )
            logger.info(
                "parquet_read_started",
                file=file_path.name,
                rows=parquet.metadata.num_rows,
                row_groups=parquet.num_row_groups
            )

            batch_number = 0
            for batch in parquet.iter_batches(
                batch_size=self.batch_size,
                columns=columns
            ):
                batch_number += 1
                table = pa.Table.from_batches(
                    [batch]
                )
                metadata = BatchMetadata(
                    filename=file_path.name,
                    batch_number=batch_number,
                    rows=table.num_rows,
                    columns=tuple(
                        table.column_names
                    ),
                    extracted_at=datetime.now(
                        timezone.utc
                    )
                )
                logger.info(
                    "parquet_batch_read",
                    file=file_path.name,
                    batch=batch_number,
                    rows=table.num_rows
                )

                yield table, metadata

        except Exception as error:
            logger.exception(
                "parquet_read_failed",
                file=str(file_path),
                error=str(error)
            )
            raise ParquetReadError(
                str(error)
            ) from error