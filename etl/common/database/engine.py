from sqlalchemy import create_engine
from sqlalchemy.engine import Engine

from etl.common.config import settings, app_config
from etl.common.logger import get_logger

logger = get_logger(__name__)

def build_connection_string() -> str:
    return (
        "postgresql+psycopg2://"
        f"{settings.postgres_user}:"
        f"{settings.postgres_password}@"
        f"{settings.postgres_host}:"
        f"{settings.postgres_port}/"
        f"{settings.postgres_db}"
    )

def create_database_engine() -> Engine:
    logger.info(
        "creating_database_engine",
        host=settings.postgres_host,
        database=settings.postgres_db,
    )
    return create_engine(
        build_connection_string(),
        future=app_config.database.engine.future,
        echo=app_config.database.engine.echo,
        pool_size=app_config.database.engine.pool_size,
        max_overflow=app_config.database.engine.max_overflow,
        pool_timeout=app_config.database.engine.pool_timeout,
        pool_recycle=app_config.database.engine.pool_recycle,
        pool_pre_ping=app_config.database.engine.pool_pre_ping,
        connect_args={
            "application_name": "taxi-data-platform"
        },
    )


engine = create_database_engine()