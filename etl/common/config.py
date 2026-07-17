from pathlib import Path
import yaml
from pydantic_settings import BaseSettings, SettingsConfigDict
from etl.common.schemas import AppConfig

class Settings(BaseSettings):
    environment: str = "development"
    postgres_host: str
    postgres_port: int = 5432
    postgres_db: str
    postgres_user: str
    postgres_password: str

    raw_data_path: Path = Path("data/raw")
    processed_data_path: Path = Path("data/processed")

    log_level: str = "INFO"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False
    )

def load_yaml_config() -> AppConfig:
    config_file = Path("configs/config.yaml")

    with config_file.open("r") as file:
        data = yaml.safe_load(file)

    return AppConfig(**data)

settings = Settings()
app_config = load_yaml_config()