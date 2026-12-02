"""AuthEventObserver protocol and NoOpAuthObserver default implementation."""

from __future__ import annotations

from typing import Protocol, runtime_checkable

from .event import AuthEvent


@runtime_checkable
class AuthEventObserver(Protocol):
    """Protocol for observers that receive authentication events.

    Implementations handle event delivery (e.g., logging to SIEM).
    The method is synchronous — Python's StreamHandler logging is
    non-blocking so no async machinery is needed.
    """

    def on_auth_event(self, event: AuthEvent) -> None:
        """Process an authentication event."""
        ...


class NoOpAuthObserver:
    """Default observer that silently discards all events.

    Used as a safe fallback when no real observer has been registered.
    """

    def on_auth_event(self, event: AuthEvent) -> None:  # noqa: D102
        pass
