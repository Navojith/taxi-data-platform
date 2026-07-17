from sqlalchemy import text
from etl.common.config import (
    settings,
    app_config
)
from etl.common.database import engine
from etl.common.logger import (
    configure_logging,
    get_logger
)

def main():
    configure_logging()
    logger = get_logger("environment-check")
    logger.info(
        "configuration_loaded",
        environment=settings.environment
    )
    logger.info(
        "yaml_loaded",
        application=app_config["application"]["name"]
    )
    with engine.connect() as connection:
        result = connection.execute(
            text("SELECT version();")
        )
        postgres_version = result.scalar()

    logger.info(
        "database_connected",
        postgres_version=postgres_version
    )
    logger.info("environment_ready")

if __name__ == "__main__":
    main()