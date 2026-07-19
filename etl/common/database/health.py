from sqlalchemy import text

from etl.common.database.transaction import (
    transactional_session,
)

def check_database_health() -> bool:
    """
    Verify database connectivity.
    """
    with transactional_session() as session:
        session.execute(
            text("SELECT 1")
        )
    return True