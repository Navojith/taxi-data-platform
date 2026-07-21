from dataclasses import replace
from pathlib import Path

from sqlalchemy import UUID
from etl.common.config import app_config, settings
from etl.common.logger import get_logger
from etl.extract.downloader import download_file
from etl.extract.exceptions import DownloadError, ValidationError
from etl.extract.manifest import ChecksumManifest
from etl.persistence.services.audit.file_audit_service import FileAuditService

class ExtractionStage:
    def __init__(
        self,
        file_audit_service: FileAuditService,
    ):
        self.logger = get_logger("dataset-downloader")
        self.file_audit_service = (
            file_audit_service
        )

    def execute(self, pipeline_id: UUID | None = None) -> int:
        downloaded_files = 0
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
                downloaded_files += 1
                metadata = replace(metadata, pipeline_execution_id=pipeline_id)

                self.file_audit_service.register_file(
                    metadata
                )
                
            except (DownloadError, ValidationError) as error:
                self.logger.warning(
                    "file_skipped",
                    file=filename,
                    reason=str(error)
                )
                continue

        return downloaded_files
