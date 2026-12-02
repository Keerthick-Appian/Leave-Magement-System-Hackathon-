"""Composer Logging Library - Standard structured logging for all services."""

__version__ = "0.1.0"

from .amp import AMPFormatter, AMPMetric, log_amp_metric
from .amp_metrics import (
    TOOL_METRICS_LOG_NAME,
    ToolCallMetric,
    classify_action,
    record_tool_call_metric,
)
from .config import LoggingConfig
from .context import (
    correlation_id_var,
    session_id_var,
    request_id_var,
    user_id_var,
    site_id_var,
    generate_correlation_id,
)
from .formatter import StructuredJSONFormatter, TextFormatter
from .logger import setup_logging, get_logger, flush_logs
from .redaction import redact, add_redact_pattern, redact_headers
from .site_id_middleware import SiteIdMiddleware
from .http import log_http_request, log_http_response, log_stream_chunk
from .prompts import log_prompt, PromptType
from .tools import log_tool_call
from .agent import log_agent_event, AgentEventType

__all__ = [
    "__version__",
    # Config
    "LoggingConfig",
    # AMP (Appian Metrics Pipeline)
    "AMPFormatter",
    "AMPMetric",
    "log_amp_metric",
    "TOOL_METRICS_LOG_NAME",
    "ToolCallMetric",
    "classify_action",
    "record_tool_call_metric",
    # Context
    "correlation_id_var",
    "session_id_var",
    "request_id_var",
    "user_id_var",
    "site_id_var",
    "generate_correlation_id",
    # Formatter
    "StructuredJSONFormatter",
    "TextFormatter",
    # Logger
    "setup_logging",
    "get_logger",
    "flush_logs",
    # Redaction
    "redact",
    "add_redact_pattern",
    "redact_headers",
    # Site ID middleware
    "SiteIdMiddleware",
    # HTTP
    "log_http_request",
    "log_http_response",
    "log_stream_chunk",
    # Prompts
    "log_prompt",
    "PromptType",
    # Tools
    "log_tool_call",
    # Agent
    "log_agent_event",
    "AgentEventType",
]

# Optional imports for FastAPI and httpx. The noqa on each is load-bearing: the name is re-exported
# through __all__ below, so the import itself is the use, and deleting it as "unused" would break
# `from composer_logging import LoggingMiddleware`.
try:
    from .fastapi import LoggingMiddleware  # noqa: F401

    __all__.append("LoggingMiddleware")
except ImportError:
    pass

try:
    from .httpx import LoggingClient  # noqa: F401

    __all__.append("LoggingClient")
except ImportError:
    pass
