from etl.common.logger import get_logger
from etl.domain.audit.metadata import FileAuditMetadata
from etl.persistence.repositories.audit.interfaces.audit_repository import FileAuditRepository

logger = get_logger(__name__)

class FileAuditService:
    """
    Application service responsible for
    file audit workflows.
    """

    def __init__(
        self,
        repository: FileAuditRepository,
    ):
        self.repository = repository

    def register_file(
        self,
        metadata: FileAuditMetadata,
    ) -> FileAuditMetadata:
        """
        Store downloaded file metadata.

        Prevents duplicate ingestion
        using checksum idempotency.
        """
        exists = (
            self.repository
            .exists_by_checksum(
                metadata.checksum_sha256
            )
        )
        if exists:
            logger.warning(
                "file_already_registered",
                checksum=
                    metadata.checksum_sha256,
                file=
                    metadata.filename
            )
            existing = (
                self.repository
                .find_by_checksum(
                    metadata.checksum_sha256
                )
            )
            return existing

        saved = self.repository.save(metadata)
        logger.info(
            "file_audit_registered",
            file=saved.filename,
            checksum=saved.checksum_sha256
        )
        return saved