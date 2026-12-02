"""LoggingAuthObserver — writes structured JSON auth events to stdout."""

from __future__ import annotations

import json
import logging
import sys

from .event import AuthEvent


class LoggingAuthObserver:
    """Observer that emits auth events as compact JSON to pod stdout.

    Uses a dedicated logger (composer.auth_events) with propagate=False
    so events don't duplicate into the root logger's handlers.
    """

    def __init__(self, service_name: str) -> None:
        self._service_name = service_name
        self._logger = logging.getLogger("composer.auth_events")
        self._logger.setLevel(logging.WARNING)
        self._logger.propagate = False

        # Only add handler if none exist to prevent duplicates on
        # multiple instantiations.
        if not self._logger.handlers:
            handler = logging.StreamHandler(sys.stdout)
            handler.setFormatter(logging.Formatter("%(message)s"))
            self._logger.addHandler(handler)

    def on_auth_event(self, event: AuthEvent) -> None:
        """Serialize event to compact JSON and emit at WARNING level."""
        data = event.to_dict()
        json_str = json.dumps(data, separators=(",", ":"))
        self._logger.warning(json_str)
