from sqlalchemy import text
from etl.common.database import engine

def test_database_connection():
    with engine.connect() as connection:
        result = connection.execute(
            text("SELECT 1")
        )
        value = result.scalar()
        assert value == 1