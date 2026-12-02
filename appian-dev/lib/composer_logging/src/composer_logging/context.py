"""Context variables for request-scoped logging data."""

import secrets
from contextvars import ContextVar

correlation_id_var: ContextVar[str | None] = ContextVar("correlation_id", default=None)
session_id_var: ContextVar[str | None] = ContextVar("session_id", default=None)
request_id_var: ContextVar[str | None] = ContextVar("request_id", default=None)
user_id_var: ContextVar[str | None] = ContextVar("user_id", default=None)
site_id_var: ContextVar[str | None] = ContextVar("site_id", default=None)


def generate_correlation_id() -> str:
    """Generate a new correlation ID in format corr-XXXXXXXX."""
    return f"corr-{secrets.token_hex(4)}"
