from functools import lru_cache
from pathlib import Path

from pydantic_settings import (
    BaseSettings,
    SettingsConfigDict,
)


# ============================================================
# PROJECT ROOT
# ============================================================

# settings.py
#   -> config
#   -> app
#   -> backend
#   
#
# Therefore parents[3] = project root

PROJECT_ROOT = Path(__file__).resolve().parents[3]

ENV_FILE = PROJECT_ROOT / ".env"


class Settings(BaseSettings):
    """
    Central application configuration.

    The .env file is always loaded from the
    project root, regardless of the directory
    from which the backend is started.

    Supported LLM providers:
        - anthropic
        - openai
        - vertex
    """

    model_config = SettingsConfigDict(
        env_file=ENV_FILE,
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # ========================================================
    # APPLICATION
    # ========================================================

    app_name: str = "Enterprise AI Productivity Platform"

    environment: str = "development"

    # ========================================================
    # DATABASE
    # ========================================================

    database_url: str = (
        "postgresql+psycopg://"
        "postgres:root123@localhost:5432/"
        "ai_productivity"
    )

    # ========================================================
    # LLM PROVIDER
    # ========================================================

    # IMPORTANT:
    # No Vertex/OpenAI fallback here.
    #
    # Provider must be explicitly configured
    # through DEFAULT_LLM_PROVIDER.

    default_llm_provider: str = "anthropic"

    # ========================================================
    # ANTHROPIC
    # ========================================================

    anthropic_api_key: str | None = None

    anthropic_model: str = (
        "claude-sonnet-4-5"
    )

    # ========================================================
    # OPENAI
    # ========================================================

    openai_api_key: str | None = None

    openai_model: str = (
        "gpt-4o"
    )

    # ========================================================
    # GOOGLE VERTEX AI
    # ========================================================

    google_cloud_project: str | None = None

    google_cloud_location: str = (
        "us-central1"
    )

    vertex_model: str = (
        "gemini-2.5-flash"
    )

 # ============================================================
    # GOOGLE GEMINI
    # ============================================================

    google_api_key: str | None = None

    google_genai_model: str = (
        "gemini-2.5-flash"
    )


@lru_cache
def get_settings() -> Settings:
    """
    Return cached application settings.
    """

    return Settings()