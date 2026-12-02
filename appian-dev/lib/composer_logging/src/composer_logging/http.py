"""HTTP request/response logging utilities."""

import logging
from typing import Any

from .config import LoggingConfig
from .redaction import redact_headers

_config: LoggingConfig | None = None
_logger = logging.getLogger(__name__)


def _get_config() -> LoggingConfig:
    global _config
    if _config is None:
        _config = LoggingConfig()
    return _config


def _truncate_body(body: Any, max_size: int) -> tuple[Any, bool]:
    """Truncate body if it exceeds max_size. Returns (body, was_truncated)."""
    if body is None:
        return None, False
    if isinstance(body, str) and len(body) > max_size:
        return body[:max_size] + f"... [TRUNCATED, original {len(body)} chars]", True
    if isinstance(body, bytes) and len(body) > max_size:
        return body[:max_size].decode("utf-8", errors="replace") + f"... [TRUNCATED, original {len(body)} bytes]", True
    return body, False


def log_http_request(
    method: str,
    url: str,
    headers: dict[str, str] | None = None,
    body: Any = None,
    query_params: dict[str, str] | None = None,
) -> None:
    """Log an HTTP request at INFO level."""
    if not _logger.isEnabledFor(logging.INFO):
        return

    config = _get_config()

    data: dict[str, Any] = {"method": method, "url": url}

    if query_params:
        data["query_params"] = query_params

    # Body truncation
    if body is not None:
        truncated_body, was_truncated = _truncate_body(body, config.log_max_body_size)
        data["body"] = truncated_body
        if was_truncated:
            data["body_truncated"] = True

    # Headers redacted
    if headers:
        data["headers"] = redact_headers(headers)

    record = _logger.makeRecord(_logger.name, logging.INFO, "", 0, "HTTP request", (), None)
    record.data = data
    _logger.handle(record)


def log_http_response(
    status: int,
    duration_ms: int,
    headers: dict[str, str] | None = None,
    body: Any = None,
) -> None:
    """Log an HTTP response at INFO level."""
    if not _logger.isEnabledFor(logging.INFO):
        return

    config = _get_config()

    data: dict[str, Any] = {"status": status, "duration_ms": duration_ms}

    # Body truncation
    if body is not None:
        truncated_body, was_truncated = _truncate_body(body, config.log_max_body_size)
        data["body"] = truncated_body
        if was_truncated:
            data["body_truncated"] = True

    # Headers redacted (set-cookie and friends must never reach the logs)
    if headers:
        data["headers"] = redact_headers(headers)

    record = _logger.makeRecord(_logger.name, logging.INFO, "", 0, "HTTP response", (), None)
    record.data = data
    _logger.handle(record)


def log_stream_chunk(
    event_type: str,
    chunk_size: int,
    sequence: int | None = None,
    content: str | None = None,
) -> None:
    """Log an SSE stream chunk at DEBUG level."""
    if not _logger.isEnabledFor(logging.DEBUG):
        return

    config = _get_config()
    data: dict[str, Any] = {"event_type": event_type, "chunk_size": chunk_size}
    if sequence is not None:
        data["sequence"] = sequence
    if content is not None:
        truncated, was_truncated = _truncate_body(content, config.log_max_body_size)
        data["content"] = truncated
        if was_truncated:
            data["content_truncated"] = True

    record = _logger.makeRecord(_logger.name, logging.DEBUG, "", 0, "SSE chunk", (), None)
    record.data = data
    _logger.handle(record)
