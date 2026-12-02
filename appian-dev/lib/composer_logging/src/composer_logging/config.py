"""Logging configuration from environment."""

from pydantic_settings import BaseSettings


class LoggingConfig(BaseSettings):
    """Logging configuration loaded from environment variables."""

    level: str = "INFO"
    dir: str = "./logs"
    format: str = "json"  # "json" or "text"
    max_body_size: int = 25000
    redact_patterns: str = ""  # Comma-separated regex patterns

    model_config = {"env_prefix": "LOG_"}

    # Aliases for backward compatibility
    @property
    def log_level(self) -> str:
        return self.level

    @property
    def log_dir(self) -> str:
        return self.dir

    @property
    def log_format(self) -> str:
        return self.format

    @property
    def log_max_body_size(self) -> int:
        return self.max_body_size
