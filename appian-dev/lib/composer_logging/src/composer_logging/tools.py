"""Tool call logging utilities."""

import logging
from typing import Any

_logger = logging.getLogger(__name__)


def log_tool_call(
    tool_name: str,
    inputs: dict[str, Any],
    output: Any = None,
    duration_ms: int = 0,
    success: bool = True,
    error: str | None = None,
) -> None:
    """Log a tool call at INFO level."""
    import sys

    data: dict[str, Any] = {
        "tool_name": tool_name,
        "inputs": inputs,
        "duration_ms": duration_ms,
        "success": success,
    }

    if output is not None:
        data["output"] = output

    if error:
        data["error"] = error

    level = logging.INFO if success else logging.WARNING
    record = _logger.makeRecord(_logger.name, level, "", 0, f"Tool call: {tool_name}", (), None)
    record.data = data
    _logger.handle(record)
    sys.stderr.flush()
