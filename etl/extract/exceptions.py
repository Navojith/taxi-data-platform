class ExtractionError(Exception):
    """
    Base extraction failure.
    """
    pass



class DownloadError(ExtractionError):
    """
    Raised when downloading fails.
    """
    pass



class ValidationError(ExtractionError):
    """
    Raised when file validation fails.
    """
    pass