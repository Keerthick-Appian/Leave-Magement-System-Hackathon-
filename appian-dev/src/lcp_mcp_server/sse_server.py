#!/usr/bin/env python3
"""SSE server wrapper for Appian DevMCP server.

Runs the Appian DevMCP server as an SSE endpoint that can be accessed over HTTP.
External server on /sse.
Internal server on /internal/sse — for sub-agents only.
JSON-RPC proxy on /jsonrpc — for AIP Agents API tool execution.
"""

import logging
import os
from typing import Any

import uvicorn
from composer_logging import get_logger, setup_logging
from fastapi import APIRouter, FastAPI
from fastapi.responses import JSONResponse
from opentelemetry import trace
from shared_mcp_utils.jsonrpc import build_jsonrpc_handler
from shared_mcp_utils.middleware import auth_enforcing_asgi_middleware
from shared_mcp_utils.telemetry import (
    ComposerRoute,
    TracingASGIWrapper,
    configure_telemetry,
)

from lcp_mcp_server.config import LCPConfig
from lcp_mcp_server.server import create_lcp_internal_server, create_lcp_mcp_server
from .metrics import record_sse_connect, record_sse_disconnect

setup_logging(
    service="lcp-mcp-server",
    log_file="lcp-mcp-server.log",
)

logger = get_logger(__name__)

# shared_mcp_utils uses stdlib logging; it propagates to the root handlers
# configured by setup_logging(), so it only needs its level raised.
logging.getLogger("shared_mcp_utils").setLevel(logging.INFO)


class _SSEMetricsMiddleware:
    """Thin ASGI wrapper that tracks SSE connection counts."""

    def __init__(self, app: Any, *, server: str, mount: str) -> None:
        self._app = app
        self._server = server
        self._mount = mount

    async def __call__(self, scope: dict, receive: Any, send: Any) -> None:
        if scope["type"] != "http":
            await self._app(scope, receive, send)
            return
        if not scope.get("path", "").endswith("/sse"):
            await self._app(scope, receive, send)
            return
        record_sse_connect(server=self._server, mount=self._mount)
        try:
            await self._app(scope, receive, send)
        finally:
            record_sse_disconnect(server=self._server, mount=self._mount)


def create_app() -> FastAPI:
    """Create the FastAPI app. Exposed at module level for uvicorn --reload.

    The external SSE app is mounted at both "/" (for internal cluster access) and
    at MOUNT_PREFIX (for ingress access where the path prefix is not stripped).
    """
    configure_telemetry()
    config = LCPConfig()
    external = create_lcp_mcp_server(config)
    internal = create_lcp_internal_server(config)
    mount_prefix = os.getenv("MOUNT_PREFIX", "")

    from contextlib import asynccontextmanager

    from shared_auth_events import LoggingAuthObserver, set_auth_event_observer

    try:
        from shared_kas import cleanup_kas_client, initialize_kas_client

        _has_kas = True
    except ImportError:
        _has_kas = False

    @asynccontextmanager
    async def lifespan(app):
        if _has_kas:
            await initialize_kas_client()
            logger.info("KAS client initialized")
        set_auth_event_observer(LoggingAuthObserver(service_name="lcp-mcp-server"))
        yield
        if _has_kas:
            await cleanup_kas_client()
        # Flush pending trace spans before pod terminates
        provider = trace.get_tracer_provider()
        if hasattr(provider, "force_flush"):
            provider.force_flush(timeout_millis=5000)
        if hasattr(provider, "shutdown"):
            provider.shutdown()

    application = FastAPI(title="lcp-mcp-server", lifespan=lifespan)
    from prometheus_fastapi_instrumentator import Instrumentator

    Instrumentator(
        should_respect_env_var=False,
        excluded_handlers=["/health", "/metrics"],
        should_ignore_untemplated=True,
    ).instrument(application).expose(application, include_in_schema=False)
    router = APIRouter(route_class=ComposerRoute)

    @router.get("/health")
    async def health():
        return JSONResponse({"status": "healthy", "service": "lcp-mcp-server"})

    router.add_api_route("/jsonrpc", build_jsonrpc_handler(external, server_name="lcp"), methods=["POST"])

    application.include_router(router)
    application.mount(
        "/internal",
        app=TracingASGIWrapper(
            _SSEMetricsMiddleware(internal.http_app(transport="sse"), server="lcp", mount="internal"),
            service_name="lcp-internal",
        ),
    )
    if mount_prefix:
        application.mount(
            mount_prefix,
            app=TracingASGIWrapper(
                _SSEMetricsMiddleware(
                    auth_enforcing_asgi_middleware(external.http_app(transport="sse")),
                    server="lcp",
                    mount="external",
                ),
                service_name="lcp",
            ),
        )
    application.mount(
        "/",
        app=TracingASGIWrapper(
            _SSEMetricsMiddleware(
                auth_enforcing_asgi_middleware(external.http_app(transport="sse")),
                server="lcp",
                mount="external",
            ),
            service_name="lcp",
        ),
    )

    return application


app = create_app()


def main():
    """Run the server directly (for local development)."""
    port = int(os.getenv("LCP_MCP_PORT", "8003"))
    logger.info("Starting Appian DevMCP SSE server on port %d", port)
    uvicorn.run(
        "lcp_mcp_server.sse_server:app",
        host="0.0.0.0",
        port=port,
        log_level="info",
        access_log=False,  # HTTP access logging is handled by composer_logging
        timeout_graceful_shutdown=300,
    )


if __name__ == "__main__":
    main()
