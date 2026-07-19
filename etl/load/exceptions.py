class ReaderError(Exception):
    """
    Base reader exception.
    """


class ParquetReadError(ReaderError):
    """
    Failed reading parquet file.
    """