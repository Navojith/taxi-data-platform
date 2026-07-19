from sqlalchemy.orm import sessionmaker
from sqlalchemy.orm import Session

from etl.common.database.engine import engine
from etl.common.config import app_config

SessionFactory = sessionmaker(
    bind=engine,
    class_=Session,
    autoflush=app_config.database.session.autoflush,
    expire_on_commit=app_config.database.session.expire_on_commit,
    future=app_config.database.session.future,
)