import pyarrow as pa
import pyarrow.compute as pc

from etl.validation.rules.base import ValidationRule

from etl.validation.models import (
    ValidationIssue,
    ValidationSeverity,
)



class NotNullRule(
    ValidationRule
):

    def __init__(
        self,
        columns: set[str],
        logger,
    ):
        self.columns = frozenset(columns)
        self.logger = logger



    def validate(
        self,
        table: pa.Table,
    ) -> ValidationIssue | None:


        combined_mask = None
        failures = []


        for column in self.columns:


            if column not in table.column_names:

                failures.append(
                    f"{column}=missing"
                )

                continue



            column_mask = pc.is_null(
                table[column]
            )


            invalid_count = pc.sum(
                column_mask
            ).as_py()


            if invalid_count:

                failures.append(
                    f"{column}={invalid_count}"
                )



            combined_mask = (
                column_mask
                if combined_mask is None
                else pc.or_(
                    combined_mask,
                    column_mask
                )
            )



        if combined_mask is None:

            return None



        failed_rows = pc.sum(
            combined_mask
        ).as_py()



        if failed_rows == 0:
            return None



        return ValidationIssue(

            rule="not_null",

            severity=
                ValidationSeverity.ERROR,

            message=
                "Required columns contain null values: "
                +
                ", ".join(failures),

            failed_rows=
                failed_rows
        )