


from etl.domain.audit.pipeline import PipelineRun
from etl.persistence.models.audit.pipeline_run import PipelineRunEntity



class PipelineRunMapper:
    """
    Maps between domain entity and SQLAlchemy model.

    Domain layer remains independent from persistence.
    """

    @staticmethod
    def to_model(
        entity: PipelineRun,
    ) -> PipelineRunEntity:
        """
        Convert domain entity into SQLAlchemy model.
        """

        return PipelineRunEntity(
            run_uuid=entity.run_uuid,
            pipeline_name=entity.pipeline_name,
            status=entity.status,
            stage=entity.stage,
            started_at=entity.started_at,
            finished_at=entity.finished_at,
            duration_ms=entity.duration_ms,
            files_processed=(
                entity.files_processed
            ),
            rows_processed=(
                entity.rows_processed
            ),
            rows_failed=(
                entity.rows_failed
            ),
        )



    @staticmethod
    def to_domain(
        model: PipelineRunEntity,
    ) -> PipelineRun:
        """
        Convert SQLAlchemy model into domain entity.
        """

        entity = PipelineRun(
            pipeline_name=model.pipeline_name,
            run_uuid=model.run_uuid,
            status=model.status,
            stage=model.stage,
            started_at=model.started_at,
            finished_at=model.finished_at,
            files_processed=(
                model.files_processed
            ),
            rows_processed=(
                model.rows_processed
            ),
            rows_failed=(
                model.rows_failed
            ),
        )
        return entity