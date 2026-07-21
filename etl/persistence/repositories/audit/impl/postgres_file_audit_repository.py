from datetime import datetime
from sqlalchemy import (
    select,
    delete,
)
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session
from etl.common.database.exceptions import RepositoryQueryError, RepositorySaveError
from etl.common.logger import get_logger
from etl.domain.audit.metadata import FileAuditMetadata
from etl.persistence.mappers.audit.file_audit_mapper import FileAuditMapper
from etl.persistence.models.audit.file_audit import FileAuditEntity
from etl.persistence.repositories.audit.interfaces.audit_repository import FileAuditRepository

logger = get_logger(__name__)


class PostgresFileAuditRepositoryImpl(
    FileAuditRepository
):
    """
    PostgreSQL implementation of FileAuditRepository.
    """
    def __init__(self, session: Session):
        self.session = session

    def save(
        self,
        metadata: FileAuditMetadata,
    ) -> FileAuditMetadata:
        try:
            entity = (
                FileAuditMapper
                .to_entity(metadata)
            )
            
            self.session.add(entity)
            self.session.flush()
            self.session.refresh(entity)
            return (
                FileAuditMapper
                .to_domain(entity)
            )

        except SQLAlchemyError as error:
            logger.exception(
                "file_audit_save_failed",
                error=str(error)
            )
            raise RepositorySaveError(
                str(error)
            ) from error

    def exists_by_checksum(
        self,
        checksum_sha256: str,
    ) -> bool:
        try:
           
            statement = (
                select(FileAuditEntity.id)
                .where(
                    FileAuditEntity.checksum_sha256
                    ==
                    checksum_sha256
                )
                .limit(1)
            )

            result = self.session.execute(
                statement
            )
            return result.scalar_one_or_none() is not None

        except SQLAlchemyError as error:
            raise RepositoryQueryError(
                str(error)
            ) from error

    def find_by_checksum(
        self,
        checksum_sha256: str,
    ) -> FileAuditMetadata | None:
        try:
            statement = (
                select(FileAuditEntity)
                .where(
                    FileAuditEntity.checksum_sha256
                    ==
                    checksum_sha256
                )
            )
            entity = (
                self.session.execute(statement)
                .scalar_one_or_none()
            )
            if entity is None:
                return None
            return (
                FileAuditMapper
                .to_domain(entity)
            )
            
        except SQLAlchemyError as error:
            raise RepositoryQueryError(
                str(error)
            ) from error




    def find_latest(
        self,
        filename: str,
    ) -> FileAuditMetadata | None:
        try:
           
            statement = (
                select(FileAuditEntity)
                .where(
                    FileAuditEntity.filename
                    ==
                    filename
                )
                .order_by(
                    FileAuditEntity.downloaded_at.desc()
                )
                .limit(1)
            )
            entity = (
                self.session.execute(statement)
                .scalar_one_or_none()
            )
            if entity is None:
                return None

            return (
                FileAuditMapper
                .to_domain(entity)
            )
            
        except SQLAlchemyError as error:
            raise RepositoryQueryError(
                str(error)
            ) from error


    def delete_before(
        self,
        timestamp: datetime,
    ) -> int:
        try:
            statement = (
                delete(FileAuditEntity)
                .where(
                    FileAuditEntity.downloaded_at
                    <
                    timestamp
                )
            )
            result = self.session.execute(
                statement
            )
            return result.rowcount

        except SQLAlchemyError as error:
            raise RepositoryQueryError(
                str(error)
            ) from error