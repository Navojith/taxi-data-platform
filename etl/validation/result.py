from dataclasses import dataclass
import pyarrow as pa

from etl.validation.models import (
    ValidationMetrics
)

@dataclass(slots=True)
class ValidationResult:
    valid_data: pa.Table
    invalid_data: pa.Table
    metrics: ValidationMetrics

    @property
    def passed(self):
        return (
            self.metrics.invalid_rows == 0
        )