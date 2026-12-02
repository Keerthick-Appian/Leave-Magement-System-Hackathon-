"""Structured JSON formatter for logging."""

import json
import logging
import traceback
from datetime import datetime, timezone
from typing import Any

from .context import correlation_id_var, session_id_var, request_id_var, user_id_var, site_id_var
from .redaction import redact


class StructuredJSONFormatter(logging.Formatter):
    """Formats log records as structured JSON."""

    def __init__(self, service: str):
        super().__init__()
        self.service = service

    def format(self, record: logging.LogRecord) -> str:
        entry: dict[str, Any] = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
            "service": self.service,
        }

        # Add context vars if set
        if corr_id := correlation_id_var.get():
            entry["correlation_id"] = corr_id
        if sess_id := session_id_var.get():
            entry["session_id"] = sess_id
        if req_id := request_id_var.get():
            entry["request_id"] = req_id
        if uid := user_id_var.get():
            entry["user_id"] = uid
        if sid := site_id_var.get():
            entry["site_id"] = sid

        # Redact sensitive data
        entry["message"] = redact(entry["message"])

        # Add structured data if present
        if hasattr(record, "data") and record.data:
            entry["data"] = record.data

        # Add exception info
        if record.exc_info:
            entry["exception"] = "".join(traceback.format_exception(*record.exc_info))

        return json.dumps(entry, default=str)


class TextFormatter(logging.Formatter):
    """Formats log records as human-readable text."""

    def __init__(self, service: str):
        super().__init__()
        self.service = service

    def format(self, record: logging.LogRecord) -> str:
        ts = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
        corr_id = correlation_id_var.get() or "-"
        msg = f"{ts} [{record.levelname}] [{self.service}] [{corr_id}] {record.getMessage()}"

        if record.exc_info:
            msg += "\n" + "".join(traceback.format_exception(*record.exc_info))

        return redact(msg)
