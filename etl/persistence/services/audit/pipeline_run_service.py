from uuid import UUID
from etl.common.logger import get_logger
from etl.domain.audit.pipeline import PipelineRun, PipelineStage
from etl.persistence.repositories.audit.interfaces.pipeline_repository import PipelineRunRepository

logger = get_logger(__name__)


class PipelineRunService:
    """
    Application service responsible for
    ETL pipeline execution lifecycle.

    """

    def __init__(
        self,
        repository: PipelineRunRepository,
    ):
        self.repository = repository


    def start(
        self,
        pipeline_name: str,
    ) -> PipelineRun:
        """
        Create a new pipeline execution.
        """
        pipeline_run = PipelineRun(
            pipeline_name=pipeline_name
        )
        saved = (
            self.repository
            .create(
                pipeline_run
            )
        )
        logger.info(
            "pipeline_started",
            run_uuid=str(
                saved.run_uuid
            ),
            pipeline_name=
                saved.pipeline_name
        )
        return saved


    def update_stage(
        self,
        pipeline_run: PipelineRun,
        stage: PipelineStage,
    ) -> PipelineRun:
        """
        Update current pipeline stage.
        """
        pipeline_run.mark_stage(
            stage
        )
        return (
            self.repository
            .update(
                pipeline_run
            )
        )



    def add_processed_rows(
        self,
        pipeline_run: PipelineRun,
        rows: int,
    ) -> PipelineRun:
        """
        Add processed row metrics.
        """
        pipeline_run.add_processed_rows(
            rows
        )
        return (
            self.repository
            .update(
                pipeline_run
            )
        )


    def add_failed_rows(
        self,
        pipeline_run: PipelineRun,
        rows: int,
    ) -> PipelineRun:
        """
        Add failed row metrics.
        """
        pipeline_run.add_failed_rows(
            rows
        )
        return (
            self.repository
            .update(
                pipeline_run
            )
        )



    def add_files_processed(
        self,
        pipeline_run: PipelineRun,
        count: int = 1,
    ) -> PipelineRun:
        """
        Increment processed file count.
        """
        pipeline_run.add_file_count(
            count
        )
        return (
            self.repository
            .update(
                pipeline_run
            )
        )



    def complete(
        self,
        pipeline_run: PipelineRun,
    ) -> PipelineRun:
        """
        Mark pipeline execution successful.
        """
        pipeline_run.complete()
        saved = (
            self.repository
            .update(
                pipeline_run
            )
        )
        logger.info(
            "pipeline_completed",
            run_uuid=str(
                saved.run_uuid
            ),
            duration_ms=
                saved.duration_ms
        )
        return saved



    def fail(
        self,
        pipeline_run: PipelineRun,
    ) -> PipelineRun:
        """
        Mark pipeline execution failed.
        """
        pipeline_run.fail()
        saved = (
            self.repository
            .update(
                pipeline_run
            )
        )
        logger.error(
            "pipeline_failed",
            run_uuid=str(
                saved.run_uuid
            )
        )


        return saved



    def get(
        self,
        run_uuid: UUID,
    ) -> PipelineRun | None:
        """
        Retrieve pipeline execution.
        """


        return (
            self.repository
            .find_by_run_uuid(
                run_uuid
            )
        )