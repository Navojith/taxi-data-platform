from uuid import UUID
from sqlalchemy import select
from sqlalchemy.orm import Session

from etl.common.logger import get_logger
from etl.domain.audit.pipeline import PipelineRun
from etl.persistence.mappers.audit.pipeline_run_mapper import PipelineRunMapper
from etl.persistence.models.audit.pipeline_run import PipelineRunEntity
from etl.persistence.repositories.audit.interfaces.pipeline_repository import PipelineRunRepository



logger = get_logger(__name__)




class PipelineRunRepositoryImpl(
    PipelineRunRepository
):
    """
    PostgreSQL implementation of pipeline repository.

    """

    def __init__(
        self,
        session: Session,
    ):
        self.session = session



    def create(
        self,
        pipeline_run: PipelineRun,
    ) -> PipelineRun:
        model = (
            PipelineRunMapper
            .to_model(
                pipeline_run
            )
        )

        self.session.add(
            model
        )
        self.session.flush()
        logger.info(
            "pipeline_run_created",
            run_uuid=str(
                model.run_uuid
            ),
            pipeline=model.pipeline_name
        )

        return (
            PipelineRunMapper
            .to_domain(
                model
            )
        )



    def update(
        self,
        pipeline_run: PipelineRun,
    ) -> PipelineRun:
        model = (
            self.session
            .execute(
                select(
                    PipelineRunEntity
                )
                .where(
                    PipelineRunEntity.run_uuid
                    ==
                    pipeline_run.run_uuid
                )
            )
            .scalar_one()
        )

        model.status = (
            pipeline_run.status
        )

        model.stage = (
            pipeline_run.stage
        )

        model.finished_at = (
            pipeline_run.finished_at
        )

        model.duration_ms = (
            pipeline_run.duration_ms
        )

        model.files_processed = (
            pipeline_run.files_processed
        )

        model.rows_processed = (
            pipeline_run.rows_processed
        )

        model.rows_failed = (
            pipeline_run.rows_failed
        )


        self.session.flush()


        logger.info(
            "pipeline_run_updated",
            run_uuid=str(
                model.run_uuid
            ),
            status=model.status.value
        )


        return (
            PipelineRunMapper
            .to_domain(
                model
            )
        )



    def find_by_run_uuid(
        self,
        run_uuid: UUID,
    ) -> PipelineRun | None:
        model = (
            self.session
            .execute(
                select(
                    PipelineRunEntity
                )
                .where(
                    PipelineRunEntity.run_uuid
                    ==
                    run_uuid
                )
            )
            .scalar_one_or_none()
        )

        if model is None:
            return None

        return (
            PipelineRunMapper
            .to_domain(
                model
            )
        )