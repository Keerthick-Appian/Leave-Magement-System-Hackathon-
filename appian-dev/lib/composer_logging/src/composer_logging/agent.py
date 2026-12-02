"""Agent event logging utilities."""

import logging
from enum import Enum
from typing import Any

_logger = logging.getLogger(__name__)


class AgentEventType(str, Enum):
    AGENT_START = "agent_start"
    AGENT_COMPLETE = "agent_complete"
    TURN_START = "turn_start"
    TURN_COMPLETE = "turn_complete"


def log_agent_event(
    event_type: AgentEventType | str,
    **kwargs: Any,
) -> None:
    """Log an agent event at INFO level."""
    event = event_type.value if isinstance(event_type, AgentEventType) else event_type

    data: dict[str, Any] = {"event_type": event, **kwargs}

    record = _logger.makeRecord(_logger.name, logging.INFO, "", 0, f"Agent event: {event}", (), None)
    record.data = data
    _logger.handle(record)
