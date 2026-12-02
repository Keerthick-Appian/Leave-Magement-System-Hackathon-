"""Module-level observer registry for auth event emission."""

from __future__ import annotations

import logging

from .event import AuthEvent
from .observer import AuthEventObserver, NoOpAuthObserver

_logger = logging.getLogger("composer.auth_events.fallback")

_observer: AuthEventObserver = NoOpAuthObserver()


def set_auth_event_observer(observer: AuthEventObserver) -> None:
    """Set the module-level singleton auth event observer."""
    global _observer  # noqa: PLW0603
    _observer = observer


def get_auth_event_observer() -> AuthEventObserver:
    """Return the currently registered auth event observer."""
    return _observer


def emit_auth_event(event: AuthEvent) -> None:
    """Emit an auth event to the registered observer.

    All exceptions from the observer are suppressed to ensure auth flow
    is never affected by observer failures (NFR-2).
    """
    try:
        _observer.on_auth_event(event)
    except Exception:  # noqa: BLE001
        _logger.debug(
            "Auth event observer raised an exception; suppressed to protect auth flow",
            exc_info=True,
        )
