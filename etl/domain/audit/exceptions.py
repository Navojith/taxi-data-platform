class FileAuditError(Exception):
    """
    Base exception for file audit domain.
    """
    pass


class InvalidFileAuditError(FileAuditError):
    """
    Raised when audit metadata violates
    domain rules.
    """
    pass