
from etl.domain.audit.metadata import FileAuditMetadata
from etl.persistence.models.audit.file_audit import FileAuditEntity


class FileAuditMapper:
    """
    Converts between:

    Domain:
        FileAuditMetadata

    Database:
        FileAuditEntity
    """
    @staticmethod
    def to_entity(
        domain: FileAuditMetadata,
    ) -> FileAuditEntity:
        return FileAuditEntity(
            filename = domain.filename,
            file_path = domain.file_path,
            file_size_bytes = domain.file_size_bytes,
            checksum_sha256 = domain.checksum_sha256,
            downloaded_at = domain.downloaded_at,
            row_count = domain.row_count,
            pipeline_execution_id = domain.pipeline_execution_id,
        )

    @staticmethod
    def to_domain(
        entity: FileAuditEntity,
    ) -> FileAuditMetadata:
        return FileAuditMetadata(
            filename = entity.filename,
            file_path = entity.file_path,
            file_size_bytes = entity.file_size_bytes,
            checksum_sha256 = entity.checksum_sha256,
            downloaded_at = entity.downloaded_at,
            row_count = entity.row_count,
            pipeline_execution_id = entity.pipeline_execution_id
        )