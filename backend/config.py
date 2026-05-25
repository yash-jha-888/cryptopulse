from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Runtime configuration loaded from environment variables."""

    app_name: str = "CryptoPulse API"
    environment: str = "local"
    log_level: str = "INFO"
    frontend_origin: str = "http://localhost:5173"

    symbols: list[str] = Field(default_factory=lambda: ["btcusdt", "ethusdt", "solusdt"])
    binance_ws_base_url: str = "wss://stream.binance.com:9443/stream"

    feature_window_size: int = 120
    detector_min_samples: int = 40
    detector_contamination: float = 0.05
    anomaly_feed_limit: int = 100

    ollama_base_url: str = "http://localhost:11434"
    ollama_model: str = "mistral:7b-instruct-q4_K_M"
    ollama_timeout_seconds: float = 120.0

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        env_nested_delimiter="__",
        case_sensitive=False,
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()
