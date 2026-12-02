"""Concrete AMP metric schemas for composer.

Mirrors the AI Platform split: the ``[AMP]`` envelope lives in :mod:`.amp`,
while each metric's column layout lives beside its owner (see
``ai_platform.logging.ai_action_metric``).

Registered AMP logs
-------------------

``devagent_tool_metrics`` — one row per MCP tool call.

    timestamp,metricName,durationMs

``metricName`` is the composite ``devagent.tool.<mcp>.<tool>.<action>.<outcome>``
identifier, so the mcp name, tool name, action type and outcome are not carried
as separate columns.
"""

from __future__ import annotations

import csv
import io
import re
from dataclasses import dataclass

from .amp import AMPMetric, log_amp_metric
from .logger import get_logger

__all__ = [
    "ACTION_OTHER",
    "OUTCOME_FAILURE",
    "OUTCOME_SUCCESS",
    "TOOL_METRICS_LOG_NAME",
    "ToolCallMetric",
    "classify_action",
    "record_tool_call_metric",
]

logger = get_logger(__name__)

TOOL_METRICS_LOG_NAME = "devagent_tool_metrics"
METRIC_NAMESPACE = "devagent"

OUTCOME_SUCCESS = "success"
OUTCOME_FAILURE = "failure"
ACTION_OTHER = "other"

_UNKNOWN_SEGMENT = "unknown"
_UNSAFE_SEGMENT_CHARS = re.compile(r"[^A-Za-z0-9_-]+")
_LEADING_VERB = re.compile(r"^([a-z]+)")

# Declared `@mcp.tool(meta={"action_type": ...})` values, normalized. This is an
# allowlist, not a passthrough: an unrecognized declared value falls through to
# verb classification rather than minting a new segment. Only GET, CREATE,
# UPDATE and DELETE are declared anywhere today; "validation" is pre-accepted.
_DECLARED_ACTIONS = {
    "get": "get",
    "create": "create",
    "update": "update",
    "delete": "delete",
    "validation": "validation",
}

# Fallback for tools that don't declare action_type — today that is the whole
# planning MCP, whose 11 tools register as bare `@mcp.tool()`. lcp, sail and
# process-model declare it on every tool. Keyed by the leading verb of the
# tool name.
_VERB_ACTIONS = {
    "get": "get",
    "read": "get",
    "fetch": "get",
    "describe": "get",
    "list": "list",
    "search": "list",
    "find": "list",
    "query": "list",
    "create": "create",
    "add": "create",
    "new": "create",
    "generate": "create",
    "draft": "create",
    "update": "update",
    "patch": "update",
    "edit": "update",
    "modify": "update",
    "set": "update",
    "save": "update",
    "restore": "update",
    "delete": "delete",
    "remove": "delete",
    "validate": "validation",
    "test": "validation",
    "check": "validation",
    "verify": "validation",
    "execute": "execute",
    "run": "execute",
    "invoke": "execute",
}


def _sanitize_segment(value: str | None) -> str:
    """Reduce a value to a dot-safe, CSV-safe metric name segment.

    Args:
        value: Raw segment value.

    Returns:
        The lowercased value with runs of unsupported characters collapsed to
        ``_``, or ``"unknown"`` when nothing usable remains.
    """
    if not value:
        return _UNKNOWN_SEGMENT
    cleaned = _UNSAFE_SEGMENT_CHARS.sub("_", value).strip("_")
    return cleaned.lower() or _UNKNOWN_SEGMENT


def _leading_verb(tool_name: str) -> str | None:
    """Extract the leading verb from a camelCase or snake_case tool name.

    Args:
        tool_name: The tool name, e.g. ``listRecordTypes`` or ``save_and_test``.

    Returns:
        The lowercase leading verb, or None when the name doesn't start with one.
    """
    head = tool_name.split("_", 1)[0]
    match = _LEADING_VERB.match(head)
    return match.group(1) if match else None


def classify_action(tool_name: str, declared_action_type: str | None = None) -> str:
    """Resolve the action type segment for a tool call.

    The declared ``action_type`` tool metadata wins when present; otherwise the
    tool name's leading verb is mapped; otherwise ``"other"``.

    Args:
        tool_name: Name of the tool that was called.
        declared_action_type: Value of the tool's ``action_type`` metadata,
            as declared by ``@mcp.tool(meta=...)``.

    Returns:
        A normalized action type such as ``get``, ``create`` or ``other``.
    """
    if declared_action_type:
        declared = _sanitize_segment(declared_action_type)
        if declared in _DECLARED_ACTIONS:
            return _DECLARED_ACTIONS[declared]

    verb = _leading_verb(tool_name or "")
    if verb and verb in _VERB_ACTIONS:
        return _VERB_ACTIONS[verb]

    return ACTION_OTHER


@dataclass
class ToolCallMetric(AMPMetric):
    """Duration of a single MCP tool call, as one ``devagent_tool_metrics`` row."""

    mcp_name: str
    tool_name: str
    action_type: str
    outcome: str
    duration_ms: int
    site_id: str = ""
    server_id: str = "0"

    @property
    def metric_name(self) -> str:
        """The composite dotted metric identifier.

        Returns:
            ``devagent.tool.<mcp>.<tool>.<action>.<outcome>``
        """
        return ".".join(
            [
                METRIC_NAMESPACE,
                "tool",
                _sanitize_segment(self.mcp_name),
                _sanitize_segment(self.tool_name),
                _sanitize_segment(self.action_type),
                _sanitize_segment(self.outcome),
            ]
        )

    def get_metric(self) -> str:
        """Format the row as CSV.

        Column order (after the timestamp the formatter prepends):
        1. metricName
        2. durationMs

        The mcp name, tool name, action type and outcome are not repeated as
        columns — they are already encoded in ``metricName``.

        Returns:
            A single CSV row with no trailing newline.
        """
        fields = [
            self.metric_name,
            str(max(0, int(self.duration_ms))),
        ]
        buf = io.StringIO()
        csv.writer(buf).writerow(fields)
        return buf.getvalue().rstrip("\r\n")

    def get_logger_name(self) -> str:
        """Return the registered AMP log name."""
        return TOOL_METRICS_LOG_NAME


def record_tool_call_metric(
    mcp_name: str,
    tool_name: str,
    duration_ms: int,
    success: bool,
    declared_action_type: str | None = None,
    site_id: str | None = None,
) -> None:
    """Emit a tool-call duration metric to AMP, swallowing any failure.

    Metric emission must never affect the tool call it is measuring, so all
    errors are logged and dropped — the same contract as the Prometheus
    ``record_tool_call`` helpers.

    Args:
        mcp_name: Logical MCP server name, e.g. ``lcp`` or ``process-model``.
        tool_name: Name of the tool that was called.
        duration_ms: Wall-clock duration of the call in milliseconds.
        success: Whether the call completed without error.
        declared_action_type: The tool's declared ``action_type`` metadata.
        site_id: Appian site ID from the verified JWT, when available.
    """
    try:
        log_amp_metric(
            ToolCallMetric(
                mcp_name=mcp_name,
                tool_name=tool_name,
                action_type=classify_action(tool_name, declared_action_type),
                outcome=OUTCOME_SUCCESS if success else OUTCOME_FAILURE,
                duration_ms=duration_ms,
                site_id=site_id or "",
            )
        )
    except Exception:
        logger.warning("failed to emit AMP tool call metric", exc_info=True)
