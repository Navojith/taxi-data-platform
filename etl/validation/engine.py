import pyarrow as pa

from etl.validation.result import ValidationResult
from etl.validation.models import ValidationMetrics



class ValidationEngine:


    def __init__(
        self,
        rules
    ):

        self.rules = rules



    def validate(
        self,
        table: pa.Table
    ) -> ValidationResult:
        issues = []
        for rule in self.rules:
            issue = rule.validate(
                table
            )
            if issue:
                issues.append(
                    issue
                )
        invalid_rows = sum(
            x.failed_rows
            for x in issues
        )



        metrics = ValidationMetrics(
            total_rows=
                table.num_rows,
            invalid_rows=
                invalid_rows,
            valid_rows=
                table.num_rows -
                invalid_rows,
            issues=
                tuple(issues)
        )



        return ValidationResult(

            valid_data=
                table,

            invalid_data=
                pa.table({}),

            metrics=
                metrics
        )