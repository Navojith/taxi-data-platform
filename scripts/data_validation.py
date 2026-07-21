from pathlib import Path

from sqlalchemy import UUID

from etl.domain.audit.validation_batch import ValidationBatchAudit
from etl.load.parquet_reader import ParquetBatchReader
from etl.persistence.services.audit.validation_batch_audit_service import ValidationBatchAuditService
from etl.validation.engine import ValidationEngine

from etl.common.logger import get_logger
from etl.validation.result import ValidationResult



logger = get_logger(__name__)



class ValidationStage:
    def __init__(
        self,
        reader: ParquetBatchReader,
        engine: ValidationEngine,
        validation_service: ValidationBatchAuditService,
        pipeline_run_uuid: UUID,

    ):
        self.reader = reader
        self.engine = engine
        self.pipeline_run_uuid = pipeline_run_uuid
        self.validation_service = validation_service

    def execute(self, files: list[Path]):
        total_rows = 0
        total_invalid = 0

        for file in files:
            audit_list: list[ValidationBatchAudit] = []
            batch_no = 0
            logger.info(
                "validation_started",
                file=file.name
            )
            for table in self.reader.read(file):
                batch_no += 1
                result = (
                    self.engine.validate(table)
                )
                total_rows += (
                    result.metrics.total_rows
                )
                total_invalid += (
                    result.metrics.invalid_rows
                )
                
                audit = ValidationBatchAudit(
                    pipeline_run_uuid=self.pipeline_run_uuid,
                    file_name=str(file),
                    batch_number=batch_no,
                    validation_issues=result.metrics.issues,
                    batch_size=self.reader.batch_size,
                )
                audit_list.append(audit)
                logger.info(
                    "batch_validation_complete",
                    rows=result.metrics.total_rows,
                    invalid=result.metrics.invalid_rows
                )
            self.validation_service.register_many(audits=audit_list)


        logger.info(
            "validation_finished",
            rows=total_rows,
            invalid_rows=total_invalid
        )