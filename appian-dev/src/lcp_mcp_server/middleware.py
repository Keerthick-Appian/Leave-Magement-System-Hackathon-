"""Logging middleware for all MCP tool calls."""

import json
import logging
import time

import mcp.types as mt
from fastmcp.exceptions import ToolError
from fastmcp.server.middleware import CallNext, Middleware, MiddlewareContext

from .metrics import record_tool_call

logger = logging.getLogger(__name__)


class ConfigValidationMiddleware(Middleware):
    """Block tool calls when config has stale password env vars.

    The default auth method changed from 'basic' to 'browser'. If a user still
    has PASSWORD or LCP_PASSWORD set without LCP_AUTH_METHOD=basic, every tool
    call returns an actionable error so they see it in their MCP client's chat.
    """

    def __init__(self, error_message: str | None = None):
        super().__init__()
        self._error_message = error_message

    async def on_call_tool(
        self, context: MiddlewareContext[mt.CallToolRequestParams], call_next: CallNext
    ):
        if self._error_message:
            raise ToolError(self._error_message)
        return await call_next(context)


class ToolLoggingMiddleware(Middleware):
    async def on_call_tool(self, context: MiddlewareContext[mt.CallToolRequestParams], call_next: CallNext):
        name = context.message.name
        args = context.message.arguments or {}
        logger.info("[TOOL_CALL] %s request: %s", name, json.dumps(args, default=str))
        _t0 = time.monotonic()
        _status = "error"
        try:
            result = await call_next(context)
            _status = "success"
            logger.info("[TOOL_CALL] %s response: %s", name, str(result))
            return result
        finally:
            _duration = time.monotonic() - _t0
            record_tool_call(name, _status, _duration)
