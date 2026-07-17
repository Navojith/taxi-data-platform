from pathlib import Path
from etl.common.config import app_config, settings
from etl.common.logger import get_logger
from etl.extract.downloader import download_file
from etl.extract.exceptions import DownloadError, ValidationError
from etl.extract.manifest import ChecksumManifest

def main():
    logger = get_logger(
        "dataset-downloader"
    )

    base_url = app_config.dataset.source_url
    download_options = app_config.dataset.download
    output = settings.raw_data_path

    manifest = ChecksumManifest(
        Path("configs/checksums.yaml")
    )

    output.mkdir(
        parents=True,
        exist_ok=True
    )

    for filename in app_config.dataset.files:
        try:
            checksum = manifest.get_checksum(
                filename
            )

            download_file(
                url=f"{base_url}{filename}",
                destination=output / filename,
                retries=download_options.retries,
                timeout=download_options.timeout_seconds,
                chunk_size=download_options.chunk_size_mb,
                expected_checksum=checksum
            )
            
        except (DownloadError, ValidationError) as error:
            logger.warn(
                "file_skipped",
                file=filename,
                reason=str(error)
            )
            continue

if __name__ == "__main__":
    main()