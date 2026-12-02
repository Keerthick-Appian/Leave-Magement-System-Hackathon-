"""Shared Auth Event Observer library for SIEM delivery.

This library provides a pluggable observer pattern for emitting authentication
events (login success, login failure, token refresh, etc.) to SIEM systems.

Components:
- AuthEvent dataclass
- AuthEventObserver protocol
- NoOpAuthObserver
- LoggingAuthObserver
- Registry functions: set_auth_event_observer, get_auth_event_observer, emit_auth_event
"""

from .event import AuthEvent
from .logging_observer import LoggingAuthObserver
from .observer import AuthEventObserver, NoOpAuthObserver
from .registry import emit_auth_event, get_auth_event_observer, set_auth_event_observer

__all__: list[str] = [
    "AuthEvent",
    "AuthEventObserver",
    "NoOpAuthObserver",
    "LoggingAuthObserver",
    "set_auth_event_observer",
    "get_auth_event_observer",
    "emit_auth_event",
]
