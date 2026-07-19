class DatabaseError(Exception):
    """Base database exception."""


class DatabaseConnectionError(DatabaseError):
    """Unable to connect to database."""


class TransactionError(DatabaseError):
    """Database transaction failed."""


class RepositoryError(Exception):
    """
    Base repository exception.
    """

class RepositorySaveError(RepositoryError):
    """
    Failed to save entity.
    """

class RepositoryQueryError(RepositoryError):
    """
    Failed to query repository.
    """