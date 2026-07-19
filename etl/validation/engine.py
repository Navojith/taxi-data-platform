import pyarrow as pa

from etl.validation.rules.base import (
    ValidationRule
)
from etl.validation.models import (
    ValidationMetrics
)
from etl.validation.result import (
    ValidationResult
)

class ValidationEngine:
    def __init__(
        self,
        rules: list[ValidationRule]
    ):
        self.rules = rules

    def validate(
        self,
        table: pa.Table
    ) -> ValidationResult:
        issues = []

        for rule in self.rules:
            result = rule.validate(
                table
            )
            if result:
                issues.append(
                    result
                )

        invalid_rows = sum(
            issue.failed_rows
            for issue in issues
        )

        metrics = ValidationMetrics(
            total_rows=
                table.num_rows,
            valid_rows=
                table.num_rows -
                invalid_rows,
            invalid_rows=
                invalid_rows,
            issues=tuple(issues)
        )


        if invalid_rows:
            invalid_table = table
            valid_table = (
                pa.Table.from_pylist([])
            )


        else:
            valid_table = table
            invalid_table = (
                pa.Table.from_pylist([])
            )

        return ValidationResult(
            valid_data=valid_table,
            invalid_data=invalid_table,
            metrics=metrics
        )