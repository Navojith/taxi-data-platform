import pyarrow as pa


from etl.validation.rules.base import (
    ValidationRule
)
from etl.validation.models import (
    ValidationIssue,
    ValidationSeverity
)


class RequiredColumnsRule(
    ValidationRule
):
    def __init__(self, columns: set[str], logger: any):
        self.required_columns =  frozenset(columns)
        self.logger = logger

    def validate(
        self,
        table: pa.Table
    ):
        missing = (
            self.required_columns
            -
            set(table.column_names)
        )

        if missing:
            return ValidationIssue(
                rule="required_columns",
                severity=
                    ValidationSeverity.ERROR,
                message=
                    f"Missing columns: {missing}",
                failed_rows=
                    table.num_rows
            )
        return None