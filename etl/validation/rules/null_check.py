import pyarrow.compute as pc
import pyarrow as pa
from etl.common.logger import get_logger
from etl.validation.rules.base import (
    ValidationRule
)
from etl.validation.models import (
    ValidationIssue,
    ValidationSeverity
)


class NotNullRule(
    ValidationRule
):
    def __init__(self, columns: set[str], logger: any):
        self.columns = frozenset(columns)
        self.logger = logger

    def validate(
        self,
        table: pa.Table
    )-> ValidationIssue | None:
        failures = []
        mask = None
        failures: list[str] = []

        for column in self.columns:
            if column not in table.column_names:
                failures.append(f"{column}=missing")
                self.logger.warn(f"Column {column}=missing")
                continue
            column_mask = pc.is_null(table[column])
            
            invalid_count = pc.sum(column_mask).as_py()    

            if invalid_count:
                failures.append(
                    f"{column}={invalid_count}"
                )

            mask = (
                column_mask
                if mask is None
                else pc.or_(mask, column_mask)
            )

        failed_rows = (
            pc.sum(mask).as_py()
            if mask is not None
            else 0
        )

        if failed_rows == 0:
            return None

        return ValidationIssue(
            rule="not_null",
            severity=
                ValidationSeverity.ERROR,
            message=
                "Required columns contain null values"+ ", ".join(failures),
            failed_rows=failed_rows
        )
