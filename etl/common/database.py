from sqlalchemy import create_engine
from sqlalchemy.engine import Engine
from etl.common.config import settings

def create_database_engine() -> Engine:
    connection_string = (
        f"postgresql://"
        f"{settings.postgres_user}:"
        f"{settings.postgres_password}@"
        f"{settings.postgres_host}:"
        f"{settings.postgres_port}/"
        f"{settings.postgres_db}"
    )

    return create_engine(
        connection_string,
        pool_size=10,
        max_overflow=20,
        pool_pre_ping=True
    )

engine = create_database_engine()