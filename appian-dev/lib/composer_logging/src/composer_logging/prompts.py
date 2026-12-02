"""Prompt logging utilities."""

import logging
from enum import Enum
from typing import Any

_logger = logging.getLogger(__name__)


class PromptType(str, Enum):
    SYSTEM = "system"
    USER = "user"
    ASSISTANT = "assistant"
    TOOL_RESULT = "tool_result"


def log_prompt(
    prompt_type: PromptType | str,
    content: str,
    token_estimate: int | None = None,
) -> None:
    """Log a prompt at DEBUG level."""
    if not _logger.isEnabledFor(logging.DEBUG):
        return

    data: dict[str, Any] = {
        "prompt_type": prompt_type.value if isinstance(prompt_type, PromptType) else prompt_type,
        "content": content,
    }

    if token_estimate is not None:
        data["token_estimate"] = token_estimate

    record = _logger.makeRecord(_logger.name, logging.DEBUG, "", 0, "Prompt", (), None)
    record.data = data
    _logger.handle(record)
