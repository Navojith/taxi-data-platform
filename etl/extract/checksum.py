import hashlib
from pathlib import Path

from etl.common.logger import get_logger

logger = get_logger(__name__)

CHUNK_SIZE = 1024 * 1024

def calculate_sha256(
    file_path: Path
) -> str:
    """
    Calculate SHA256 without
    loading entire file into memory.
    """
    sha256 = hashlib.sha256()

    with file_path.open("rb") as file:
        while chunk := file.read(CHUNK_SIZE):
            sha256.update(chunk)

    checksum = sha256.hexdigest()
    logger.info(
        "checksum_calculated",
        file=file_path.name,
        sha256=checksum
    )
    return checksum



def validate_checksum(
    file_path: Path,
    expected_checksum: str
) -> bool:
    actual_checksum = calculate_sha256(
        file_path
    )
    valid = (
        actual_checksum.lower()
        ==
        expected_checksum.lower()
    )
    logger.info(
        "checksum_validation",
        file=file_path.name,
        expected=expected_checksum,
        actual=actual_checksum,
        valid=valid
    )
    return valid