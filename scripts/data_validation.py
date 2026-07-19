from pathlib import Path

from etl.common.config import app_config, settings
from etl.load.parquet_reader import ParquetBatchReader
from etl.validation.taxi_rules import create_taxi_validation_engine

reader = ParquetBatchReader(
    batch_size=50000
)

validator = (
    create_taxi_validation_engine()
)

base_path = settings.raw_data_path

for filename in app_config.dataset.files:
    path = Path(f"{base_path}/{filename}")
    for batch, metadata in reader.read(path):
        result = validator.validate(
            batch
        )
        print(
            result.metrics
        )
        break