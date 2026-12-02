"""AuthEvent dataclass for structured authentication event reporting."""

from __future__ import annotations

from dataclasses import dataclass, fields
from typing import Any


@dataclass(frozen=True, slots=True)
class AuthEvent:
    """Immutable representation of an authentication event for SIEM delivery.

    Fields with None values are excluded from serialization to keep payloads
    compact. The raw JWT token is never stored or emitted.
    """

    event_type: str
    outcome: str
    timestamp: str
    source: str
    service: str
    reason: str | None = None
    site_id: str | None = None
    user_id: str | None = None
    correlation_id: str | None = None
    token_claims_subset: dict[str, Any] | None = None

    def to_dict(self) -> dict[str, Any]:
        """Serialize to a dict, excluding keys whose values are None."""
        return {f.name: getattr(self, f.name) for f in fields(self) if getattr(self, f.name) is not None}
