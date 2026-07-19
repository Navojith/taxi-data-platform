from datetime import datetime
from sqlalchemy import (
    select,
    delete,
)

from sqlalchemy.exc import SQLAlchemyError
from etl.common.database.exceptions import RepositoryQueryError, RepositorySaveError
from etl.common.database.transaction import (
    transactional_session,
)
from etl.common.logger import get_logger
from etl.domain.audit.metadata import FileAuditMetadata
from etl.persistence.mappers.file_audit_mapper import FileAuditMapper
from etl.persistence.models.file_audit import FileAuditEntity
from etl.persistence.repositories.audit_repository import FileAuditRepository

logger = get_logger(__name__)


class PostgresFileAuditRepository(
    FileAuditRepository
):
    """
    PostgreSQL implementation of FileAuditRepository.
    """
    def save(
        self,
        metadata: FileAuditMetadata,
    ) -> FileAuditMetadata:
        try:
            entity = (
                FileAuditMapper
                .to_entity(metadata)
            )
            with transactional_session() as session:
                session.add(entity)
                session.flush()
                session.refresh(entity)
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
            with transactional_session() as session:
                statement = (
                    select(FileAuditEntity.id)
                    .where(
                        FileAuditEntity.checksum_sha256
                        ==
                        checksum_sha256
                    )
                    .limit(1)
                )

                result = session.execute(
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
            with transactional_session() as session:
                statement = (
                    select(FileAuditEntity)
                    .where(
                        FileAuditEntity.checksum_sha256
                        ==
                        checksum_sha256
                    )
                )
                entity = (
                    session.execute(statement)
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
            with transactional_session() as session:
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
                    session.execute(statement)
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
            with transactional_session() as session:
                statement = (
                    delete(FileAuditEntity)
                    .where(
                        FileAuditEntity.downloaded_at
                        <
                        timestamp
                    )
                )
                result = session.execute(
                    statement
                )
                return result.rowcount

        except SQLAlchemyError as error:
            raise RepositoryQueryError(
                str(error)
            ) from error