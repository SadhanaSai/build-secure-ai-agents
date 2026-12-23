"""Runtime configuration loaded from environment variables (and .env in dev).

The agent works with any LLM backend:
  - anthropic: Claude API (needs an API key)
  - openai:    OpenAI or any OpenAI-compatible server (LM Studio, vLLM, ...)
  - ollama:    local models via Ollama, no key needed
  - mlx:       local models on Apple Silicon via `mlx_lm.server`, no key needed
"""

from functools import lru_cache
from typing import Literal, Self

from pydantic import SecretStr, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

Provider = Literal["anthropic", "openai", "ollama", "mlx"]

# Default endpoints. Ollama and MLX expose OpenAI-compatible APIs locally.
DEFAULT_BASE_URLS: dict[str, str] = {
    "openai": "https://api.openai.com/v1",
    "ollama": "http://localhost:11434/v1",
    "mlx": "http://localhost:8080/v1",
}


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_prefix="SECURELAB_",
        env_file=".env",
        extra="ignore",
        # Validation errors echo raw input, including the API key, before it
        # becomes a SecretStr. Hide input so errors never leak secrets.
        hide_input_in_errors=True,
    )

    env: Literal["dev", "test", "prod"] = "dev"
    provider: Provider = "ollama"
    model: str
    # Override the default endpoint, e.g. a remote server or host.docker.internal
    base_url: str | None = None
    # SecretStr keeps the key out of repr(), logs, and tracebacks.
    api_key: SecretStr | None = None

    @property
    def endpoint(self) -> str | None:
        """Where to send requests. None means the provider SDK's default."""
        return self.base_url or DEFAULT_BASE_URLS.get(self.provider)

    @model_validator(mode="after")
    def check_api_key(self) -> Self:
        # TODO: require an API key only when the backend needs one, and reject
        # blank keys. Raise ValueError without including the key in the message.
        return self


@lru_cache
def get_settings() -> Settings:
    """Load settings once per process. Call get_settings.cache_clear() in tests."""
    return Settings()
