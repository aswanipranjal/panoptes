"""Configuration loading — config.yml defaults plus .env secrets.

config.yml holds read-only commented defaults; secrets live in a gitignored
.env; user overrides live in a `settings` row in the database (read via
StoragePort). This module loads the first two into a typed Config.
"""

from pathlib import Path

from pydantic import BaseModel, Field


class OllamaConfig(BaseModel):
    """Local Ollama server settings."""

    host: str = "http://localhost:11434"
    llm_model: str = "qwen2.5:14b"
    embedding_model: str = "nomic-embed-text"


class CaptureConfig(BaseModel):
    """Capture-loop settings."""

    poll_interval_seconds: int = 60
    dedup_max_hamming_distance: int = 2


class Config(BaseModel):
    """Top-level application configuration."""

    database_path: Path = Field(default=Path("panoptes.db"))
    ollama: OllamaConfig = Field(default_factory=OllamaConfig)
    capture: CaptureConfig = Field(default_factory=CaptureConfig)
    reranker_model: str = "BAAI/bge-reranker-v2-m3"
    brave_api_key: str | None = None


def load_config(config_path: Path = Path("config.yml")) -> Config:
    """Load configuration from config.yml and .env into a typed Config."""
    raise NotImplementedError
