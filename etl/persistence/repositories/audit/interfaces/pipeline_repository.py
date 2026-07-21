from abc import ABC, abstractmethod
from uuid import UUID

from etl.domain.audit.pipeline import PipelineRun


class PipelineRunRepository(ABC):
    """
    Repository contract for pipeline execution persistence.

    """


    @abstractmethod
    def create(
        self,
        pipeline_run: PipelineRun,
    ) -> PipelineRun:
        """
        Persist a new pipeline execution.
        """
        raise NotImplementedError

    @abstractmethod
    def update(
        self,
        pipeline_run: PipelineRun,
    ) -> PipelineRun:
        """
        Update existing pipeline execution.
        """
        raise NotImplementedError

    @abstractmethod
    def find_by_run_uuid(
        self,
        run_uuid: UUID,
    ) -> PipelineRun | None:
        """
        Retrieve pipeline execution by correlation ID.
        """
        raise NotImplementedError