from pathlib import Path
from collections.abc import Iterator

import pyarrow as pa
import pyarrow.parquet as pq

from etl.common.logger import get_logger


logger = get_logger(__name__)


class ParquetBatchReader:
    def __init__(
        self,
        batch_size: int
    ):
        self.batch_size = batch_size

    def read(
        self,
        file_path: Path,
    ) -> Iterator[pa.Table]:


        parquet = pq.ParquetFile(
            file_path
        )

        logger.info(
            "parquet_read_started",
            file=file_path.name,
            rows=parquet.metadata.num_rows
        )


        for batch in parquet.iter_batches(
            batch_size=self.batch_size
        ):

            yield pa.Table.from_batches(
                [
                    batch
                ]
            )