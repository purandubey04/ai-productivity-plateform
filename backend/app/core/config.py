from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


# Project root:
# ai-productivity-plateform/
PROJECT_ROOT = Path(__file__).resolve().parents[3]

DATA_DIR = PROJECT_ROOT / "data"

DATA_DIR.mkdir(
    parents=True,
    exist_ok=True,
)


class Settings(BaseSettings):
    app_name: str = "AI Productivity Measurement Platform"
    app_version: str = "0.1.0"
    app_env: str = "development"
    debug: bool = True

    database_url: str = (
        f"sqlite:///{DATA_DIR / 'productivity.db'}"
    )

    ai_provider: str = "mock"
    ai_model: str = "mock-model"

    log_level: str = "INFO"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()