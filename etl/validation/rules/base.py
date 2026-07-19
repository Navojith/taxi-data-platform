from abc import ABC, abstractmethod
import pyarrow as pa

from etl.validation.models import (
    ValidationIssue
)

class ValidationRule(ABC):
    @abstractmethod
    def validate(
        self,
        table: pa.Table
    ) -> ValidationIssue | None:
        raise NotImplementedError