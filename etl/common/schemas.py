from pydantic import BaseModel, HttpUrl


class ApplicationConfig(BaseModel):
    name: str
    environment: str


class DownloadConfig(BaseModel):
    timeout_seconds: int = 60
    retries: int = 5
    chunk_size_mb: int = 8

class ValidationRuleConfig(BaseModel): 
    enabled: bool = False
    columns: list[str] = []

class ValidationRuleset(BaseModel):
    positive_numeric_columns: ValidationRuleConfig
    required_columns: ValidationRuleConfig
    not_null_columns: ValidationRuleConfig

class ValidationConfig(BaseModel):
    rules: ValidationRuleset

class ReaderConfig(BaseModel):
    batch_size: int = 50000
    validation: ValidationConfig


class DatasetConfig(BaseModel):
    source_url: HttpUrl
    files: list[str]
    download: DownloadConfig
    reader: ReaderConfig


class DatabaseSchemaConfig(BaseModel):
    staging: str
    warehouse: str


class DatabaseEngineConfig(BaseModel): 
    future: bool = True
    echo: bool = False
    pool_size: int = 10
    max_overflow: int = 20
    pool_timeout: int = 30
    pool_recycle: int = 1800
    pool_pre_ping: bool = True

class DatabaseSessionConfig(BaseModel):
    future: bool = True,
    autoflush: bool =False,
    expire_on_commit: bool =False,

class DatabaseConfig(BaseModel):
    engine: DatabaseEngineConfig
    db_schema: DatabaseSchemaConfig
    session: DatabaseSessionConfig

class ETLConfig(BaseModel):
    batch_size: int = 50000
    max_workers: int = 4


class AppConfig(BaseModel):
    application: ApplicationConfig
    dataset: DatasetConfig
    database: DatabaseConfig
    etl: ETLConfig