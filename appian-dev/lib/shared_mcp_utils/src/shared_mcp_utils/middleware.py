"""Shared ASGI middleware for MCP servers."""

import logging
import os

from shared_mcp_utils.jsonrpc import _auth_token_var, _callback_url_var

logger = logging.getLogger(__name__)


def auth_asgi_middleware(inner_app):
    """Wrap an ASGI app to extract auth headers into ContextVars."""

    async def app(scope, receive, send):
        if scope["type"] == "http":
            headers = dict(scope.get("headers", []))
            auth = headers.get(b"authorization", b"").decode()
            if auth.lower().startswith("bearer "):
                _auth_token_var.set(auth[7:].strip())
            cb_url = headers.get(b"x-callback-api-url", b"").decode()
            if cb_url:
                _callback_url_var.set(cb_url)
        await inner_app(scope, receive, send)

    return app


def auth_enforcing_asgi_middleware(inner_app):
    """Wrap an ASGI app to enforce JWT authentication on HTTP requests.

    When auth is required (KAS initialized / REQUIRE_AUTH=true), requests
    without a valid Bearer token are rejected with 401. On success, sets
    ContextVars (_auth_token_var, _callback_url_var) and passes through.

    Non-HTTP scopes (lifespan, websocket) are passed through unconditionally.
    """
    from shared_mcp_utils.jsonrpc import _is_auth_required, _verify_jwt

    async def app(scope, receive, send):
        if scope["type"] != "http":
            await inner_app(scope, receive, send)
            return

        headers = dict(scope.get("headers", []))
        auth_header = headers.get(b"authorization", b"").decode()
        bearer_token = auth_header[7:].strip() if auth_header.lower().startswith("bearer ") else None

        # Extract callback URL into ContextVar regardless of auth outcome
        cb_url = headers.get(b"x-callback-api-url", b"").decode()
        if cb_url:
            _callback_url_var.set(cb_url)

        # Fail-closed: reject unauthenticated requests when auth is required
        if _is_auth_required() and not bearer_token:
            await _send_401(send, "Authentication required")
            return

        # Verify token if present
        if bearer_token:
            try:
                await _verify_jwt(bearer_token)
            except Exception as e:
                logger.warning("[SSE_AUTH] JWT verification failed: %s", e)
                await _send_401(send, f"Authentication failed: {e}")
                return
            _auth_token_var.set(bearer_token)

        await inner_app(scope, receive, send)

    return app


async def _send_401(send, message: str):
    """Send a 401 Unauthorized HTTP response."""
    body = f'{{"error": "{message}"}}'.encode()
    await send(
        {
            "type": "http.response.start",
            "status": 401,
            "headers": [
                [b"content-type", b"application/json"],
                [b"content-length", str(len(body)).encode()],
            ],
        }
    )
    await send({"type": "http.response.body", "body": body})


def resolve_aip_token(user_token: str = "") -> str:
    """Resolve AIP API auth token: prefer per-request user token, fall back to env var."""
    if user_token:
        logger.debug("AIP auth: using per-request user token")
        return user_token
    logger.debug("AIP auth: falling back to AI_PLATFORM_TOKEN env var")
    return os.getenv("AI_PLATFORM_TOKEN", "")
