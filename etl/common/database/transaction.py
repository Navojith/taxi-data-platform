from contextlib import contextmanager
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from etl.common.database.session import SessionFactory
from etl.common.database.exceptions import (
    TransactionError,
)
from etl.common.logger import get_logger

logger = get_logger(__name__)

@contextmanager
def transactional_session():
    session: Session = SessionFactory()
    try:
        yield session
        session.commit()

    except SQLAlchemyError as error:
        session.rollback()
        logger.exception(
            "database_transaction_failed",
            error=str(error),
        )
        raise TransactionError(
            str(error)
        ) from error
    finally:
        session.close()