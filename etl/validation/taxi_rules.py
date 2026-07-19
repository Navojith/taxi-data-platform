from etl.common.logger import get_logger
from etl.validation.engine import (
    ValidationEngine
)
from etl.validation.rules.schema import (
    RequiredColumnsRule
)
from etl.validation.rules.null_check import (
    NotNullRule
)
from etl.validation.rules.business import (
    PositiveNumericColumnsRule
)
from etl.common.config import app_config

def create_taxi_validation_engine():
    logger = get_logger("validation_logger")
    rules = []
    config = app_config.dataset.reader.validation.rules
    positive_numeric_columns = config.positive_numeric_columns
    required_columns = config.required_columns
    not_null_columns = config.not_null_columns

    if required_columns.enabled:
        rules.append(
            RequiredColumnsRule(
                logger=logger,
                columns=
                    set(required_columns.columns)
            )
        )

    if not_null_columns.enabled:
        rules.append(
            NotNullRule(
                logger=logger,
                columns=
                    set(not_null_columns.columns)
            )
        )

    if positive_numeric_columns.enabled:
        rules.append(
            PositiveNumericColumnsRule(
                logger=logger,
                columns=
                    set(positive_numeric_columns.columns)
            )
        )


    return ValidationEngine(
        rules
    )

