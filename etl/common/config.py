from pathlib import Path
import yaml
from pydantic_settings import BaseSettings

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

    class Config:
        env_file = ".env"


def load_yaml_config():
    config_file = Path("configs/config.yaml")
    with config_file.open() as file:
        return yaml.safe_load(file)

settings = Settings()
app_config = load_yaml_config()