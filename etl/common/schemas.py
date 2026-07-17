from pydantic import BaseModel, HttpUrl


class ApplicationConfig(BaseModel):
    name: str
    environment: str


class DownloadConfig(BaseModel):
    timeout_seconds: int = 60
    retries: int = 5
    chunk_size_mb: int = 8


class ReaderConfig(BaseModel):
    batch_size: int = 50000


class DatasetConfig(BaseModel):
    source_url: HttpUrl
    files: list[str]
    download: DownloadConfig
    reader: ReaderConfig


class DatabaseSchemaConfig(BaseModel):
    staging: str
    warehouse: str


class DatabaseConfig(BaseModel):
    schema: DatabaseSchemaConfig


class ETLConfig(BaseModel):
    batch_size: int = 50000
    max_workers: int = 4


class AppConfig(BaseModel):
    application: ApplicationConfig
    dataset: DatasetConfig
    database: DatabaseConfig
    etl: ETLConfig