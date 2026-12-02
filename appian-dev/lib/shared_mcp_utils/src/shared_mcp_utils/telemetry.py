"""OpenTelemetry tracing configuration for MCP servers."""

import logging
import os
import threading
from contextlib import contextmanager
from typing import Callable

from fastapi.routing import APIRoute
from opentelemetry import trace
from opentelemetry.exporter.otlp.proto.grpc.trace_exporter import OTLPSpanExporter
from opentelemetry.propagate import inject
from opentelemetry.sdk.trace import TracerProvider as SdkTracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.trace import Span, SpanKind, StatusCode
from opentelemetry.trace.propagation.tracecontext import TraceContextTextMapPropagator
from starlette.requests import Request
from starlette.responses import Response

logger = logging.getLogger(__name__)

_propagator = TraceContextTextMapPropagator()
_TRACE_EXCLUDE_PATHS = frozenset({"/health", "/healthz", "/ready", "/readyz"})


class ComposerRoute(APIRoute):
    """Custom route class that creates an OTel span per request.

    Subclasses APIRoute and overrides get_route_handler() to wrap the request
    in a traced span. SSE-safe — does not buffer response bodies.

    Usage:
        router = APIRouter(route_class=ComposerRoute)
    """

    def get_route_handler(self) -> Callable:
        original_handler = super().get_route_handler()

        async def traced_handler(request: Request) -> Response:
            path = request.scope.get("route", None)
            route_path = path.path if path else request.url.path

            # Skip tracing for health/readiness probes
            if route_path in _TRACE_EXCLUDE_PATHS:
                return await original_handler(request)

            parent_ctx = _propagator.extract(dict(request.headers))
            tracer = trace.get_tracer(__name__)

            with tracer.start_as_current_span(
                f"{request.method} {route_path}",
                context=parent_ctx,
                kind=SpanKind.SERVER,
            ) as span:
                span.set_attribute("http.request.method", request.method)
                span.set_attribute("url.path", request.url.path)
                span.set_attribute("http.route", route_path)

                try:
                    response = await original_handler(request)
                except Exception as exc:
                    span.set_status(StatusCode.ERROR, str(exc))
                    span.record_exception(exc)
                    span.set_attribute("http.response.status_code", getattr(exc, "status_code", 500))
                    raise

                span.set_attribute("http.response.status_code", response.status_code)
                if response.status_code >= 400:
                    span.set_status(StatusCode.ERROR, f"HTTP {response.status_code}")

                trace_id = _get_trace_id(span)
                if trace_id:
                    response.headers["X-Trace-Id"] = trace_id

                return response

        return traced_handler


def _get_trace_id(span: Span) -> str:
    span_ctx = span.get_span_context()
    if span_ctx and span_ctx.trace_id:
        return format(span_ctx.trace_id, "032x")
    return ""


def inject_trace_context(headers: dict[str, str]) -> None:
    """Inject current trace context into outgoing HTTP request headers."""
    inject(headers)


@contextmanager
def client_span(method: str, url: str, headers: dict[str, str] | None = None):
    """Create a CLIENT span for an outbound HTTP call and inject trace context.

    Usage:
        hdrs = {"Authorization": "Bearer ..."}
        with client_span("POST", url, hdrs) as span:
            response = await client.post(url, headers=hdrs, ...)
            span.set_attribute("http.response.status_code", response.status_code)
    """
    tracer = trace.get_tracer(__name__)
    path_tail = url.split("?")[0].rsplit("/", 1)[-1]
    span_name = f"{method} {path_tail}" if path_tail else method
    with tracer.start_as_current_span(span_name, kind=SpanKind.CLIENT) as span:
        span.set_attribute("http.request.method", method)
        span.set_attribute("url.full", url)
        if headers is not None:
            inject(headers)
        try:
            yield span
        except Exception as exc:
            span.set_status(StatusCode.ERROR, str(exc))
            span.record_exception(exc)
            raise


class TracingASGIWrapper:
    """Thin ASGI wrapper that traces request lifecycle without buffering the response.

    Unlike BaseHTTPMiddleware, this never reads or buffers response bytes — SSE streams
    pass through untouched. Use to wrap mounted sub-applications (e.g., fastmcp SSE apps).

    Usage:
        app.mount("/sse", TracingASGIWrapper(mcp.http_app(transport="sse")))
    """

    def __init__(self, app, *, service_name: str = ""):
        self.app = app
        self._service_name = service_name

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return

        method = scope.get("method", "")
        path = scope.get("path", "")
        tracer = trace.get_tracer(__name__)

        # Extract parent trace context from request headers
        # ASGI headers are (bytes, bytes) tuples — decode for propagator
        headers = {k.decode("latin-1"): v.decode("latin-1") for k, v in scope.get("headers", [])}
        parent_ctx = _propagator.extract(headers)

        with tracer.start_as_current_span(
            f"{method} {path}",
            context=parent_ctx,
            kind=SpanKind.SERVER,
        ) as span:
            span.set_attribute("http.request.method", method)
            span.set_attribute("url.path", path)
            if self._service_name:
                span.set_attribute("mcp.server", self._service_name)

            try:
                await self.app(scope, receive, send)
            except Exception as exc:
                span.set_status(StatusCode.ERROR, str(exc))
                span.record_exception(exc)
                raise


_telemetry_configured = False
_telemetry_lock = threading.Lock()

# Span names to drop from Phoenix export — infrastructure noise that duplicates
# content already captured on mcp.tool.* spans.
_PHOENIX_DROP_NAMES = frozenset(
    {
        "tools/list",
    }
)
_PHOENIX_DROP_PREFIXES = (
    "POST /jsonrpc",
    "POST /internal/jsonrpc",
)


class _PhoenixFilteredSpanProcessor(BatchSpanProcessor):
    """BatchSpanProcessor that drops infrastructure noise spans.

    Keeps: mcp.tool.* (TOOL), GET messages (CHAIN), LCP * (HTTP to Appian),
    POST runs (agent creation), tools/call * (nesting glue).
    Drops: POST /jsonrpc, POST /internal/jsonrpc, tools/list.
    """

    def on_end(self, span) -> None:
        name = span.name or ""
        if name in _PHOENIX_DROP_NAMES:
            return
        for prefix in _PHOENIX_DROP_PREFIXES:
            if name.startswith(prefix):
                return
        super().on_end(span)


def configure_telemetry() -> None:
    """Configure OpenTelemetry tracing.

    - DD_AGENT_HOST → adds OTLP exporter to Datadog agent on port 4317
    - OTEL_EXPORTER_OTLP_ENDPOINT → adds OTLP exporter to configured collector
    - Neither set → tracing enabled but no export

    Safe to call multiple times — exporters are only added on the first invocation.
    """
    global _telemetry_configured
    with _telemetry_lock:
        if _telemetry_configured:
            return

        provider = trace.get_tracer_provider()

        if not isinstance(provider, SdkTracerProvider):
            provider = SdkTracerProvider()
            trace.set_tracer_provider(provider)

        dd_agent_host = os.getenv("DD_AGENT_HOST", "")
        if dd_agent_host:
            exporter = OTLPSpanExporter(endpoint=f"http://{dd_agent_host}:4317", insecure=True)
            provider.add_span_processor(BatchSpanProcessor(exporter))
            logger.info("OTel tracing: exporting to Datadog agent at %s:4317", dd_agent_host)

        otlp_endpoint = os.getenv("OTEL_EXPORTER_OTLP_ENDPOINT", "")
        if otlp_endpoint:
            provider.add_span_processor(BatchSpanProcessor(OTLPSpanExporter()))
            logger.info("OTel tracing: exporting to OTLP endpoint %s", otlp_endpoint)

        # Phoenix LLM observability (optional second exporter).
        # Uses _PhoenixFilteredSpanProcessor to drop duplicate infrastructure
        # spans (POST /jsonrpc, tools/call *, tools/list) while keeping
        # mcp.tool.*, GET messages, LCP *, POST runs, and everything else.
        phoenix_endpoint = os.getenv("PHOENIX_COLLECTOR_ENDPOINT", "")
        if phoenix_endpoint:
            from opentelemetry.exporter.otlp.proto.http.trace_exporter import (
                OTLPSpanExporter as OTLPHttpSpanExporter,
            )

            phoenix_headers: dict[str, str] = {}
            # PHOENIX_API_KEY: loaded from composer-services-secrets (k8s secret)
            phoenix_api_key = os.getenv("PHOENIX_API_KEY", "")
            if phoenix_api_key:
                phoenix_headers["authorization"] = f"Bearer {phoenix_api_key}"
            phoenix_project = os.getenv("PHOENIX_PROJECT", os.getenv("OTEL_SERVICE_NAME", "default"))
            phoenix_headers["x-project-name"] = phoenix_project
            phoenix_exporter = OTLPHttpSpanExporter(
                endpoint=f"{phoenix_endpoint.rstrip('/')}/v1/traces",
                headers=phoenix_headers,
            )
            provider.add_span_processor(_PhoenixFilteredSpanProcessor(phoenix_exporter))
            logger.info("OTel tracing: exporting to Phoenix at %s (project=%s)", phoenix_endpoint, phoenix_project)

        if not dd_agent_host and not otlp_endpoint and not phoenix_endpoint:
            logger.info("OTel tracing: enabled (no exporter configured)")

        _telemetry_configured = True
