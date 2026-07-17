import time
from pathlib import Path
import requests

from etl.common.logger import get_logger
from etl.extract.checksum import (
    calculate_sha256,
    validate_checksum
)
from etl.extract.exceptions import (
    DownloadError,
    ValidationError
)
from etl.extract.metadata import (
    create_file_metadata
)

logger = get_logger(__name__)

TRANSIENT_ERRORS = (
    requests.Timeout,
    requests.ConnectionError,
)

def download_file(
    url: str,
    destination: Path,
    expected_checksum: str | None,
    retries: int = 5,
    timeout: int = 60,
    chunk_size: int = 8 * 1024 * 1024
):
    destination.parent.mkdir(
        parents=True,
        exist_ok=True
    )
    
    # Existing file validation
    if destination.exists():
        logger.info(
            "existing_file_detected",
            file=destination.name
        )
        if expected_checksum:
            if validate_checksum(
                destination,
                expected_checksum
            ):
                logger.info(
                    "existing_file_valid",
                    file=destination.name
                )
                return create_file_metadata(
                    destination,
                    expected_checksum
                )

            logger.warning(
                "existing_file_invalid",
                file=destination.name
            )
            destination.unlink()

    temp_file = destination.with_suffix(
        ".partial"
    )

    for attempt in range(1, retries + 1):
        try:
            logger.info(
                "download_started",
                file=destination.name,
                attempt=attempt
            )
            with requests.get(
                url,
                stream=True,
                timeout=timeout
            ) as response:
                response.raise_for_status()
                with temp_file.open(
                    "wb"
                ) as output:
                    for chunk in response.iter_content(
                        chunk_size=chunk_size
                    ):
                        if chunk:
                            output.write(chunk)
            #
            # Checksum validation
            #
            if expected_checksum:
                if not validate_checksum(
                    temp_file,
                    expected_checksum
                ):
                    temp_file.unlink(
                        missing_ok=True
                    )
                    raise ValidationError(
                        f"Checksum mismatch for {destination.name}"
                    )
            else:
                logger.warning(
                    "checksum_missing",
                    file=destination.name
                )
            #
            # Atomic commit
            #
            temp_file.rename(
                destination
            )
            metadata = create_file_metadata(
                destination,
                calculate_sha256(destination)
            )

            logger.info(
                "download_completed",
                metadata=metadata.model_dump()
            )
            return metadata

        except ValidationError:
            #
            # Do NOT retry checksum failures
            #
            logger.error(
                "checksum_validation_failed",
                file=destination.name
            )
            raise

        except TRANSIENT_ERRORS as error:
            logger.warning(
                "transient_download_error",
                error=str(error),
                attempt=attempt
            )

            temp_file.unlink(
                missing_ok=True
            )

            if attempt == retries:
                raise DownloadError(
                    str(error)
                )
            
            time.sleep(
                2 ** attempt
            )

        except requests.HTTPError as error:
            #
            # HTTP errors are not always retryable.
            #
            status = error.response.status_code
            logger.error(
                "http_error",
                status=status,
                file=destination.name
            )

            temp_file.unlink(
                missing_ok=True
            )

            if status >= 500 and attempt < retries:
                time.sleep(
                    2 ** attempt
                )
                continue

            raise DownloadError(
                str(error)
            )

        except Exception as error:
            temp_file.unlink(
                missing_ok=True
            )

            logger.exception(
                "unexpected_download_failure",
                error=str(error)
            )
            raise