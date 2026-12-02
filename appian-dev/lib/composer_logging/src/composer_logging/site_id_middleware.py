"""Pure ASGI middleware that populates site_id_var from the request JWT.

The JWT signature is intentionally NOT verified here: this middleware only
enriches log context, so it must never depend on KAS or perform network calls.
Authentication/authorization stays the responsibility of the auth layer.

IMPORTANT: The value set here is unverified (attacker-controlled input). On
authenticated endpoints the auth dependency (verify_jwt_token) overwrites
site_id_var with the verified claim in the child task context, so all
application-level logs use a trusted value. Only the LoggingMiddleware's own
request/response lines (which run in the parent ASGI context) use this
unverified value — acceptable because the auth layer rejects forged tokens
regardless, and having the claimed site_id on a 401 log aids investigation.
"""

from contextvars import Token
import re
from typing import Any, Awaitable, Callable

import jwt

from .context import site_id_var

Scope = dict[str, Any]
Receive = Callable[[], Awaitable[dict[str, Any]]]
Send = Callable[[dict[str, Any]], Awaitable[None]]

# Compared against a lower-cased slice of the header value.
_BEARER_PREFIX = "bearer "
_SITE_ID_CLAIM = "appian_site_id"
# gdev sites carry a negative id (see developer_copilot.auth.auth: site_id <= 0),
# so the leading sign is allowed.
_SITE_ID_PATTERN = re.compile(r"-?\d{1,12}")


class SiteIdMiddleware:
    """Sets site_id_var from the unverified `appian_site_id` JWT claim."""

    def __init__(self, app: Callable[[Scope, Receive, Send], Awaitable[None]]) -> None:
        self.app = app

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if scope.get("type") != "http":
            await self.app(scope, receive, send)
            return

        reset_token = self._set_site_id(scope)

        if reset_token is None:
            await self.app(scope, receive, send)
            return

        try:
            await self.app(scope, receive, send)
        finally:
            site_id_var.reset(reset_token)

    def _set_site_id(self, scope: Scope) -> Token[str | None] | None:
        """Set site_id_var from the request JWT; return the reset token or None."""
        try:
            authorization = self._authorization_header(scope)
            # Match the scheme case-insensitively, as every other consumer in the
            # repo does; slice by the known prefix length once matched.
            if authorization[: len(_BEARER_PREFIX)].lower() != _BEARER_PREFIX:
                return None

            jwt_token = authorization[len(_BEARER_PREFIX) :]
            # `algorithms` is decorative here: PyJWT accepts the argument but
            # performs no verification with verify_signature=False. The auth
            # layer, not this middleware, is what validates the token.
            claims = jwt.decode(jwt_token, algorithms=["RS256"], options={"verify_signature": False})
            site_id = self._valid_site_id(claims.get(_SITE_ID_CLAIM))
            if site_id is None:
                return None

            return site_id_var.set(site_id)
        except Exception:
            # Logging context is best-effort: never fail a request over it.
            return None

    @staticmethod
    def _valid_site_id(claim: Any) -> str | None:
        """Return the claim as a str if it is a plausible site id, else None.

        The token is unverified, so the claim is attacker-controlled. Accepting
        only short digit strings keeps arbitrary values out of the `site_id` log
        field and bounds its cardinality downstream.
        """
        if isinstance(claim, bool) or not isinstance(claim, (int, str)):
            return None
        candidate = str(claim)
        return candidate if _SITE_ID_PATTERN.fullmatch(candidate) else None

    @staticmethod
    def _authorization_header(scope: Scope) -> str:
        """Return the Authorization header value, or an empty string if absent."""
        for name, value in scope.get("headers") or ():
            if name.lower() == b"authorization":
                return value.decode("latin-1")
        return ""
