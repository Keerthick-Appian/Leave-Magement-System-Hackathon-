"""Custom Prometheus metric singletons for lcp-mcp-server."""

from composer_logging import get_logger
from prometheus_client import Counter, Gauge, Histogram

logger = get_logger(__name__)

SSE_TOTAL: Counter = Counter(
    "mcp_sse_connections_total",
    "Total SSE connections established",
    ["server", "mount"],
)

SSE_ACTIVE: Gauge = Gauge(
    "mcp_sse_connections_active",
    "Number of active SSE connections",
    ["server", "mount"],
)

LCP_TOOL_CALLS: Counter = Counter(
    "lcp_tool_calls_total",
    "Total tool calls handled by lcp-mcp-server",
    ["tool", "status"],
)

LCP_TOOL_DURATION: Histogram = Histogram(
    "lcp_tool_call_duration_seconds",
    "Duration of lcp-mcp-server tool calls in seconds",
    ["tool"],
    buckets=[0.1, 0.5, 1.0, 2.5, 5.0, 10.0, 30.0, 60.0, 120.0, 300.0, float("inf")],
)

# Interface writes rejected on the external mount for carrying an inline SAIL
# `expression` while in pipeline mode (SAIL_MCP_ENABLED=true) — SAIL must go
# through generate_interface_sail. A real rejection, so a spike here means an
# agent is still trying to bypass the pipeline.
SAIL_INLINE_EXPRESSION_REJECTED: Counter = Counter(
    "lcp_sail_inline_expression_rejected_total",
    "Interface writes rejected for inline SAIL 'expression' in pipeline mode",
    ["tool"],
)


def record_sse_connect(server: str, mount: str) -> None:
    try:
        SSE_TOTAL.labels(server=server, mount=mount).inc()
        SSE_ACTIVE.labels(server=server, mount=mount).inc()
    except Exception:
        logger.warning("failed to record SSE connect metrics", exc_info=True)


def record_sse_disconnect(server: str, mount: str) -> None:
    try:
        SSE_ACTIVE.labels(server=server, mount=mount).dec()
    except Exception:
        logger.warning("failed to record SSE disconnect metrics", exc_info=True)


def record_tool_call(tool: str, status: str, duration_seconds: float) -> None:
    try:
        LCP_TOOL_CALLS.labels(tool=tool, status=status).inc()
        LCP_TOOL_DURATION.labels(tool=tool).observe(duration_seconds)
    except Exception:
        logger.warning("failed to record tool call metrics", exc_info=True)


def record_inline_sail_rejected(tool: str) -> None:
    """Count an interface-write rejected for inline SAIL in pipeline mode."""
    try:
        SAIL_INLINE_EXPRESSION_REJECTED.labels(tool=tool).inc()
    except Exception:
        logger.warning("failed to record inline-sail rejection metric", exc_info=True)
