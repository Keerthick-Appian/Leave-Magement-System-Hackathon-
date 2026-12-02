"""AMP (Appian Metrics Pipeline) log emission via the Vector log integration.

Vector collects logs from running containers in a Stratus cluster by matching a
single stdout line per metric:

    [AMP] {"logName": ..., "siteId": ..., "serverId": ..., "logMessage": ...}

`logMessage` is a comma-separated list of values whose first field is a
``YYYY-MM-DD hh:mm:ss`` UTC timestamp, and whose remaining fields must match the
column header registered with the AMP team via the "Add Log" process.

Ported from the AI Platform implementation
(``ai_platform_shared.logging.amp``) so both stacks emit an identical envelope.

Why this module owns its own logger instead of going through ``setup_logging()``:

* ``setup_logging()`` attaches a :class:`StructuredJSONFormatter` to the **root**
  logger writing to a file plus **stderr**. Emitting through it would nest the
  ``[AMP] {...}`` line inside composer's own JSON envelope on the wrong stream,
  and Vector would never match it.
* Production sets ``LOG_LEVEL=warning``. An AMP logger inheriting that level
  would silently drop every metric, so the level is pinned to INFO here.

This mirrors ``shared_auth_events.LoggingAuthObserver``, which emits its own
JSON lines to stdout for the same reasons.
"""

from __future__ import annotations

import json
import logging
import sys
import time
from abc import ABC, abstractmethod

__all__ = ["AMPFormatter", "AMPMetric", "log_amp_metric"]


class AMPMetric(ABC):
    """Base interface for AMP-formatted metrics."""

    @abstractmethod
    def get_metric(self) -> str:
        """Return the metric data as a CSV row.

        Returns:
            CSV-formatted metric data *without* the leading timestamp;
            :class:`AMPFormatter` prepends it.
        """

    @abstractmethod
    def get_logger_name(self) -> str:
        """Return the AMP log name, which doubles as the logger name.

        Returns:
            The ``logName`` registered with the AMP team, without a file extension.
        """


class AMPFormatter(logging.Formatter):
    """Formats a record into the single-line ``[AMP]`` envelope Vector expects."""

    # UTC timestamps, per the AMP recommendation, for consistency across pods.
    converter = time.gmtime

    def format(self, record: logging.LogRecord) -> str:
        """Wrap the record message in the AMP JSON envelope.

        Args:
            record: A record carrying ``logName``, ``siteId`` and ``serverId``
                attributes, normally supplied via ``extra=`` by
                :func:`log_amp_metric`.

        Returns:
            The ``[AMP] `` prefixed JSON line to write to stdout.
        """
        amp_prefix = "[AMP] "
        date_format = "%Y-%m-%d %H:%M:%S"
        log_content = {
            "logName": record.logName,  # type: ignore[attr-defined]
            "siteId": record.siteId,  # type: ignore[attr-defined]
            "serverId": record.serverId,  # type: ignore[attr-defined]
            "logMessage": self.formatTime(record, date_format) + "," + record.getMessage(),
        }
        return amp_prefix + json.dumps(log_content)


def _ensure_amp_logger(name: str) -> logging.Logger:
    """Return the isolated stdout logger for an AMP log name, configuring it once.

    Idempotent, so callers never have to sequence this against
    ``setup_logging()``.

    Args:
        name: The AMP log name.

    Returns:
        A logger that writes raw ``[AMP]`` lines to stdout and does not
        propagate to the root logger.
    """
    logger = logging.getLogger(name)

    # Pinned to INFO: production sets LOG_LEVEL=warning on the root logger, and
    # an inherited level would drop every metric.
    logger.setLevel(logging.INFO)
    logger.propagate = False

    for handler in logger.handlers:
        if isinstance(handler, logging.StreamHandler):
            # Re-point at the current stdout if it was swapped after the handler
            # was built (pytest's capture, or any stdout redirection).
            if handler.stream is not sys.stdout:
                handler.setStream(sys.stdout)
            return logger

    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(AMPFormatter())
    logger.addHandler(handler)

    return logger


def log_amp_metric(metric: AMPMetric) -> None:
    """Emit one AMP metric line to stdout for Vector to collect.

    Args:
        metric: The metric to emit. ``site_id`` and ``server_id`` attributes are
            read if present, matching the AI Platform contract.
    """
    logger = _ensure_amp_logger(metric.get_logger_name())

    logger.info(
        metric.get_metric(),
        extra={
            "logName": metric.get_logger_name(),
            "siteId": getattr(metric, "site_id", ""),
            "serverId": getattr(metric, "server_id", "0"),
        },
    )
