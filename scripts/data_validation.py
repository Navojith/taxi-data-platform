from pathlib import Path
from time import perf_counter

from etl.common.config import settings
from etl.common.logger import get_logger
from etl.domain.audit.validation_batch import ValidationBatchAudit
from etl.load.parquet_reader import ParquetBatchReader
from etl.persistence.services.validation_batch_audit_service import ValidationBatchAuditService
from etl.validation.taxi_rules import create_taxi_validation_engine


logger = get_logger(__name__)


class ValidationStage:
    """
    Executes validation against parquet batches.
    """
    def __init__(
        self,
        validation_service: ValidationBatchAuditService,
        pipeline_run_uuid,
    ):
        self.validation_service = (
            validation_service
        )
        self.pipeline_run_uuid = (
            pipeline_run_uuid
        )
        self.engine = (
            create_taxi_validation_engine()
        )

    def execute(self) -> dict:
        """
        Execute validation stage.

        Returns execution statistics.
        """

        total_batches = 0
        total_failed_rows = 0

        reader = ParquetBatchReader()


        for file in settings.raw_data_path.iterdir():
            if file.suffix != ".parquet":
                continue
            logger.info(
                "validation_started",
                file=file.name,
            )

            batch_number = 0

            for batch in reader.read(
                file
            ):
                start = perf_counter()

                batch_number += 1
                total_batches += 1

                issues = (
                    self.engine.validate(
                        batch
                    )
                )

                duration_ms = int(
                    (
                        perf_counter()
                        -
                        start
                    )
                    *
                    1000
                )


                audits = []


                for issue in issues:
                    audit = ValidationBatchAudit(
                        pipeline_run_uuid=self.pipeline_run_uuid,
                        file_name=file.name,
                        batch_number=batch_number,
                        rule_name=issue.rule,
                        severity=issue.severity.value,
                        failed_rows=issue.failed_rows,
                        message=issue.message,
                        duration_ms=duration_ms,
                    )
                    audits.append(audit)

                    total_failed_rows += issue.failed_rows

                if audits:
                    self.validation_service.register_many(
                        audits
                    )

        return {
            "batches_processed":
                total_batches,

            "failed_rows":
                total_failed_rows,
        }