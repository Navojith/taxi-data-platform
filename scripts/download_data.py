from pathlib import Path
from etl.common.config import app_config, settings
from etl.common.logger import get_logger
from etl.extract.downloader import download_file
from etl.extract.exceptions import DownloadError, ValidationError
from etl.extract.manifest import ChecksumManifest
from etl.persistence.repositories.impl.postgres_file_audit_repository import PostgresFileAuditRepository
from etl.persistence.services.file_audit_service import FileAuditService

def main():
    logger = get_logger(
        "dataset-downloader"
    )
    repository = PostgresFileAuditRepository()
    audit_service = FileAuditService(repository)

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

            metadata =  download_file(
                url=f"{base_url}{filename}",
                destination=output / filename,
                retries=download_options.retries,
                timeout=download_options.timeout_seconds,
                chunk_size=download_options.chunk_size_mb,
                expected_checksum=checksum
            )

            audit_service.register_file(metadata)
            
        except (DownloadError, ValidationError) as error:
            logger.warn(
                "file_skipped",
                file=filename,
                reason=str(error)
            )
            continue

if __name__ == "__main__":
    main()