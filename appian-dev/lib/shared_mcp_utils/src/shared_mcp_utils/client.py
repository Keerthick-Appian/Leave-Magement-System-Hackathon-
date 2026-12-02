"""Helper to build an internal LCP MCP client with per-request auth headers."""

from __future__ import annotations

import os

from fastmcp import Client
from fastmcp.client.transports import SSETransport

from .jsonrpc import get_app_uuid, get_auth_token, get_callback_url, get_story_id


def lcp_internal_url() -> str:
    """Get the LCP MCP internal SSE URL.

    Uses /internal/sse endpoint for server-side tool calls (getRecordType, updateInterface, etc.)
    that need full LCP API access.
    """
    base = os.getenv("LCP_MCP_BASE_URL", "http://localhost:8003").rstrip("/")
    return base + "/internal/sse"


def get_lcp_client(base_url: str) -> Client:
    """Build a FastMCP Client for internal LCP MCP calls, propagating auth from the ContextVar.

    When callback_url or auth_token are set in the current request context
    (via the jsonrpc handler), they are forwarded as HTTP headers on the
    SSE transport so the LCP MCP server can read them.

    Args:
        base_url: The LCP MCP internal SSE URL (e.g. from lcp_internal_url()).
    """
    headers: dict[str, str] = {}
    cb_url = get_callback_url()
    if cb_url:
        headers["X-Callback-Api-Url"] = cb_url
    token = get_auth_token()
    if token:
        headers["Authorization"] = f"Bearer {token}"
    # The LCP server records each write's version pair onto the story's running build task,
    # so it needs the story a write made through here belongs to.
    app_uuid = get_app_uuid()
    if app_uuid:
        headers["X-Composer-App-Uuid"] = app_uuid
    story_id = get_story_id()
    if story_id:
        headers["X-Composer-Story-Id"] = story_id

    if headers:
        return Client(SSETransport(url=base_url, headers=headers))
    return Client(base_url)


def lcp_client() -> Client:
    """Get a FastMCP Client for internal LCP MCP calls, with per-request auth propagation."""
    return get_lcp_client(lcp_internal_url())
