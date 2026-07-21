from pathlib import Path

from etl.common.logger import get_logger


from etl.common.database.transaction import (
    transactional_session,
)


from etl.domain.audit.pipeline import PipelineStage
from etl.load.parquet_reader import ParquetBatchReader
from etl.persistence.repositories.audit.impl.pipeline_run_repository import PipelineRunRepositoryImpl
from etl.persistence.repositories.audit.impl.postgres_file_audit_repository import PostgresFileAuditRepositoryImpl
from etl.persistence.repositories.audit.impl.validation_batch_audit_repository import ValidationBatchAuditRepositoryImpl
from etl.persistence.services.audit.file_audit_service import (
    FileAuditService,
)
from etl.persistence.services.audit.pipeline_run_service import PipelineRunService
from etl.persistence.services.audit.validation_batch_audit_service import ValidationBatchAuditService
from etl.validation.taxi_rules import create_taxi_validation_engine
from scripts.data_validation import ValidationStage
from scripts.download_data import ExtractionStage
from etl.common.config import app_config, settings


logger = get_logger(
    "taxi-pipeline"
)



def main():

    """
    Main ETL pipeline entrypoint.

    """
    with transactional_session() as session:
        pipeline_repository = (
            PipelineRunRepositoryImpl(
                session=session
            )
        )
        file_repository = (
            PostgresFileAuditRepositoryImpl(
                session=session
            )
        )
        validation_batch_repository = (
            ValidationBatchAuditRepositoryImpl(
                session=session
            )
        )
       

        pipeline_service = (
            PipelineRunService(
                repository=pipeline_repository
            )
        )

        file_audit_service = (
            FileAuditService(
                repository=file_repository
            )
        )
        validation_batch_service = (
            ValidationBatchAuditService(
                repository=validation_batch_repository
            )
        )

        pipeline = (
            pipeline_service.start(
                pipeline_name="taxi_batch_etl"
            )
        )

        reader = ParquetBatchReader(
            batch_size=app_config.dataset.reader.batch_size
        )
        validation_engine = create_taxi_validation_engine()
    

        try:
            pipeline_service.update_stage(
                pipeline,
                PipelineStage.EXTRACT
            )

            extract_stage = ExtractionStage(file_audit_service)
            downloaded_files = (
                extract_stage.execute(pipeline_id=pipeline.run_uuid)
            )
            pipeline_service.add_files_processed(
                pipeline,
                downloaded_files
            )


            validation_stage = ValidationStage(
                validation_service=validation_batch_service,
                pipeline_run_uuid=pipeline.run_uuid,
                reader=reader,
                engine=validation_engine
            )

            raw_data_dir = Path(settings.raw_data_path) 
            parquet_files = sorted(raw_data_dir.glob("*.parquet"))
            validation_stage.execute(files=parquet_files)



            #
            # Future stages
            #
            # pipeline_service.update_stage(
            #     pipeline,
            #     PipelineStage.VALIDATE
            # )
            #
            # validation_stage.execute()
            #
            #
            # pipeline_service.update_stage(
            #     pipeline,
            #     PipelineStage.TRANSFORM
            # )
            #
            # transform_stage.execute()
            #
            #
            # pipeline_service.update_stage(
            #     pipeline,
            #     PipelineStage.LOAD
            # )
            #
            # load_stage.execute()
            #


            pipeline_service.complete(
                pipeline
            )
            logger.info(
                "pipeline_execution_successful",
                run_uuid=str(
                    pipeline.run_uuid
                )
            )


        except Exception as error:
            logger.exception(
                "pipeline_execution_failed",
                run_uuid=str(
                    pipeline.run_uuid
                ),
                error=str(error)
            )

            pipeline_service.fail(
                pipeline
            )
            raise



if __name__ == "__main__":
    main()