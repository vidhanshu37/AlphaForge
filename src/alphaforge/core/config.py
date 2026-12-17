from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env", env_file_encoding="utf-8", extra="ignore"
    )

    app_name: str = "AlphaForge AI"
    app_env: str = "development"  # development | production
    log_level: str = "INFO"
    api_prefix: str = "/api"

    # No default on purpose: the app must refuse to start without a real secret.
    jwt_secret: str = Field(min_length=32)


@lru_cache
def get_settings() -> Settings:
    return Settings()