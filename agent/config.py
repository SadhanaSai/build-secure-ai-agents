"""Runtime configuration loaded from environment variables (and .env in dev).

All settings are prefixed SECURELAB_ except the Anthropic key, which uses the
SDK's standard name so the same .env works with other tooling.
"""

from functools import lru_cache
from typing import Literal

from pydantic import Field, SecretStr, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_prefix="SECURELAB_",
        env_file=".env",
        extra="ignore",
    )

    env: Literal["dev", "test", "prod"] = "dev"
    model: str = "claude-sonnet-5-5"

    # SecretStr keeps the key out of repr(), logs, and tracebacks.
    anthropic_api_key: SecretStr = Field(validation_alias="ANTHROPIC_API_KEY")

    @field_validator("anthropic_api_key")
    @classmethod
    def validate_api_key(cls, value: SecretStr) -> SecretStr:
        # TODO: validate the API key (empty, placeholder, wrong prefix).
        # Raise ValueError without including the key in the message.
        return value


@lru_cache
def get_settings() -> Settings:
    """Load settings once per process. Call get_settings.cache_clear() in tests."""
    return Settings()
