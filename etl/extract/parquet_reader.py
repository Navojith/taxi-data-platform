from pathlib import Path
import pyarrow.parquet as pq

from etl.common.logger import get_logger

logger = get_logger(__name__)

class ParquetBatchReader:
    def __init__(
        self,
        file_path: Path,
        batch_size: int = 50000,
        columns=None
    ):
        self.file_path = file_path
        self.batch_size = batch_size
        self.columns = columns

    def read(self):
        parquet = pq.ParquetFile(
            self.file_path
        )
        logger.info(
            "reader_initialized",
            file=self.file_path.name,
            rows=parquet.metadata.num_rows,
            row_groups=parquet.num_row_groups
        )

        for batch_number, batch in enumerate(
            parquet.iter_batches(
                batch_size=self.batch_size,
                columns=self.columns
            )
        ):
            df = batch.to_pandas()
            logger.info(
                "batch_loaded",
                batch=batch_number,
                rows=len(df)
            )
            yield df