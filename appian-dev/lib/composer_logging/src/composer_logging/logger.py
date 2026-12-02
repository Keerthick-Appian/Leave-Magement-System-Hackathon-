"""Logger setup and retrieval."""

import logging
import sys
from pathlib import Path

from .config import LoggingConfig
from .formatter import StructuredJSONFormatter, TextFormatter
from .redaction import add_redact_pattern

_config: LoggingConfig | None = None


def flush_logs() -> None:
    """Force flush all log handlers."""
    sys.stderr.flush()
    sys.stdout.flush()


def setup_logging(service: str, log_file: str, config: LoggingConfig | None = None) -> None:
    """Initialize logging for a service."""
    global _config
    _config = config or LoggingConfig()

    # Register custom redaction patterns from config
    if _config.redact_patterns:
        for pattern in _config.redact_patterns.split(","):
            pattern = pattern.strip()
            if pattern:
                add_redact_pattern(pattern, "[REDACTED]")

    root = logging.getLogger()
    root.setLevel(getattr(logging, _config.log_level.upper(), logging.INFO))

    # Clear existing handlers
    root.handlers.clear()

    # Select formatter based on config
    if _config.log_format == "text":
        formatter = TextFormatter(service)
    else:
        formatter = StructuredJSONFormatter(service)

    # File handler with fallback to stderr
    try:
        log_dir = Path(_config.log_dir)
        log_dir.mkdir(parents=True, exist_ok=True)
        file_handler = logging.FileHandler(log_dir / log_file)
        file_handler.setFormatter(formatter)
        file_handler.stream.reconfigure(line_buffering=True)  # Force line buffering
        root.addHandler(file_handler)
    except (OSError, PermissionError) as e:
        # Fallback to stderr - will be added below
        stderr_handler = logging.StreamHandler(sys.stderr)
        stderr_handler.setFormatter(formatter)
        stderr_handler.stream.reconfigure(line_buffering=True)  # Force line buffering
        root.addHandler(stderr_handler)
        root.warning(f"Failed to create log file, falling back to stderr: {e}")
        return  # Don't add duplicate stderr handler

    # Add stderr handler for console output
    console = logging.StreamHandler(sys.stderr)
    console.setFormatter(formatter)
    console.stream.reconfigure(line_buffering=True)  # Force line buffering
    root.addHandler(console)

    # Ensure HTTP access logs always emit at INFO regardless of root level.
    # Production sets LOG_LEVEL=warning to reduce noise, but access logs
    # (request/response pairs) must still surface for the Grafana panel.
    logging.getLogger("composer_logging.http").setLevel(logging.INFO)


def get_logger(name: str) -> logging.Logger:
    """Get a logger instance."""
    return logging.getLogger(name)
