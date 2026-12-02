"""JSON-RPC handler for FastMCP servers.

Provides a Starlette route handler that bridges AIP Tool Server JSON-RPC
calls to a FastMCP server instance. Supports both MCP standard
(method="tools/call") and AIP Tool Server (method="<tool-name>") conventions.

Tool calls are executed in per-app contextvars contexts keyed by the
``appUuid`` argument.  This ensures ContextVar state (e.g. naming prefix)
set by one application's tool calls cannot leak to another application's
calls — even when served by the same process.  Calls without an ``appUuid``
run in an isolated default context.
"""

from __future__ import annotations

import asyncio
import collections
import contextvars
import json
import os
import time
from datetime import datetime, timezone
from typing import Any, Callable

import jwt as pyjwt
from composer_logging import get_logger, record_tool_call_metric
from composer_logging.context import site_id_var
from opentelemetry import trace
from opentelemetry.trace import SpanKind, StatusCode
from opentelemetry.trace.propagation.tracecontext import TraceContextTextMapPropagator
from shared_auth_events import AuthEvent, emit_auth_event
from starlette.requests import Request
from starlette.responses import JSONResponse

try:
    from shared_kas import PlatformError, get_kas_client, is_kas_client_initialized
except ImportError:
    # shared-kas not available — verification will be skipped
    is_kas_client_initialized = lambda: False  # noqa: E731
    PlatformError = Exception


def _is_auth_required() -> bool:
    """Determine whether JWT auth is required for non-initialize methods.

    Auth is required when KAS is initialized UNLESS explicitly disabled via
    REQUIRE_AUTH=false (for internal-only deployments that don't carry JWTs
    on discovery calls).
    """
    env_val = os.getenv("REQUIRE_AUTH", "").strip().lower()
    if env_val == "false":
        if is_kas_client_initialized():
            logger.warning(
                "[AUTH] REQUIRE_AUTH=false is overriding KAS-initialized default — "
                "JWT authentication is DISABLED despite KAS being available. "
                "This should only be used for internal-only deployments."
            )
        return False
    if env_val == "true":
        return True
    # Default: require auth when KAS is initialized (production/deployed)
    return is_kas_client_initialized()


logger = get_logger(__name__)
_tracer = trace.get_tracer(__name__)
_propagator = TraceContextTextMapPropagator()

# JSON-RPC 2.0 standard error codes
_PARSE_ERROR = -32700
_INVALID_REQUEST = -32600
_METHOD_NOT_FOUND = -32601
_INTERNAL_ERROR = -32603

# ── Verbose trace span events (dev-only, gated by TRACE_VERBOSE) ────────
_TRACE_VERBOSE = bool(os.getenv("TRACE_VERBOSE", ""))
_TRACE_VERBOSE_MAX_SIZE = int(os.getenv("TRACE_VERBOSE_MAX_SIZE", "2000"))
if _TRACE_VERBOSE:
    logger.info("[JSONRPC] TRACE_VERBOSE enabled (max_size=%d)", _TRACE_VERBOSE_MAX_SIZE)

# ── Per-request auth ContextVars ────────────────────────────────────────
_callback_url_var: contextvars.ContextVar[str | None] = contextvars.ContextVar("_callback_url_var", default=None)
_auth_token_var: contextvars.ContextVar[str | None] = contextvars.ContextVar("_auth_token_var", default=None)
# Which story/app the run is for. Carried in _meta so a tool can write to AE
# without the LLM being asked for it (AP-65341).
_app_uuid_var: contextvars.ContextVar[str | None] = contextvars.ContextVar("_app_uuid_var", default=None)
_story_id_var: contextvars.ContextVar[str | None] = contextvars.ContextVar("_story_id_var", default=None)


def set_request_auth(
    callback_url: str | None,
    auth_token: str | None,
    app_uuid: str | None = None,
    story_id: str | None = None,
) -> None:
    """Set the per-request callback URL, Bearer token and story context ContextVars.

    Use this to re-establish request auth inside a spawned asyncio task, which
    does NOT inherit the ContextVars set on the originating request (e.g. a
    background pipeline started via asyncio.create_task). Without it, downstream
    lcp_client() calls read empty context and fall back to the config base_url /
    no token, causing wrong-site 401s.
    """
    if callback_url:
        _callback_url_var.set(callback_url)
    if auth_token:
        _auth_token_var.set(auth_token)
    if app_uuid:
        _app_uuid_var.set(app_uuid)
    if story_id:
        _story_id_var.set(story_id)


def get_callback_url() -> str | None:
    """Return the callback URL for the current request, or None."""
    url = _callback_url_var.get()
    if not url:
        url = get_header_from_mcp_request("x-callback-api-url")
    return url


def get_app_uuid() -> str | None:
    """Return the app uuid for the current request, or None.

    Falls back to the forwarded header: an internal server-to-server call has no _meta of its
    own, so without this the story context stops at the first hop.
    """
    app_uuid = _app_uuid_var.get()
    if not app_uuid:
        app_uuid = get_header_from_mcp_request("x-composer-app-uuid")
    return app_uuid


def get_story_id() -> str | None:
    """Return the story id for the current request, or None. See get_app_uuid."""
    story_id = _story_id_var.get()
    if not story_id:
        story_id = get_header_from_mcp_request("x-composer-story-id")
    return story_id


def get_auth_token() -> str | None:
    """Return the Bearer auth token for the current request, or None."""
    token = _auth_token_var.get()
    if not token:
        auth = get_header_from_mcp_request("authorization")
        if auth and auth.lower().startswith("bearer "):
            token = auth[7:].strip()
    return token


def get_agent_type() -> str | None:
    """Return the agent type for the current request, or None.

    Agent type is read from MCP session.client_params.clientInfo.name.
    """
    # Read directly from the MCP session
    try:
        from mcp.server.lowlevel.server import request_ctx

        ctx = request_ctx.get()
        if ctx and hasattr(ctx, 'session'):
            session = ctx.session
            if hasattr(session, 'client_params'):
                client_params = session.client_params
                if hasattr(client_params, 'clientInfo'):
                    client_info = client_params.clientInfo
                    if hasattr(client_info, 'name'):
                        return client_info.name
    except (LookupError, ImportError, AttributeError):
        pass

    return None


def get_header_from_mcp_request(header_name: str) -> str | None:
    """Read a header from the MCP request context (StreamableHTTP transport)."""
    try:
        from mcp.server.lowlevel.server import request_ctx

        ctx = request_ctx.get()
        if ctx and ctx.request:
            return ctx.request.headers.get(header_name)
    except (LookupError, ImportError, AttributeError):
        logger.debug("[AUTH_RESOLVE] MCP request_ctx unavailable")
    return None


def resolve_callback_url() -> str:
    """Resolve callback URL from ContextVar or MCP request headers."""
    url = get_callback_url()
    if not url:
        raise ValueError("No callback_url in request context")
    return url


def resolve_auth_token() -> str:
    """Resolve auth token from ContextVar or MCP request headers."""
    token = get_auth_token()
    if not token:
        raise ValueError("No auth_token in request context")
    return token


def _error_response(req_id, code: int, message: str, data=None) -> JSONResponse:
    """Build a spec-compliant JSON-RPC 2.0 error response."""
    err: dict = {"code": code, "message": message}
    if data is not None:
        err["data"] = data
    return JSONResponse({"jsonrpc": "2.0", "id": req_id, "error": err})


def _extract_text_result(content: list[dict[str, Any]]) -> dict | None:
    """Parse the first JSON text block from a tool result."""
    for item in content:
        if item.get("type") != "text":
            continue
        try:
            data = json.loads(item.get("text", ""))
            if isinstance(data, dict):
                return data
        except (json.JSONDecodeError, TypeError):
            continue
    return None


_APPIAN_SITE_ID_KEY = "appian_site_id"
_SUPPORTED_ALGORITHMS = ["RS256", "RS384", "RS512", "ES256", "ES384", "ES512"]


def _extract_token_claims_subset(claims: dict[str, Any]) -> dict[str, Any] | None:
    """Extract iss, aud, exp, iat from claims for event reporting."""
    if not claims:
        return None
    subset = {k: claims[k] for k in ("iss", "aud", "exp", "iat") if k in claims}
    return subset or None


def _map_auth_error_to_reason(error: Exception) -> str:
    """Map an auth error to a bounded reason string for auth events."""
    msg = str(error).lower()
    if "expired" in msg:
        return "expired"
    if "signature" in msg:
        return "invalid_signature"
    if "site_id" in msg and "missing" in msg:
        return "missing_site_id"
    if "site id" in msg and "missing" in msg:
        return "missing_site_id"
    if "site_id" in msg and "invalid" in msg:
        return "invalid_site_id"
    if "site id" in msg and "invalid" in msg:
        return "invalid_site_id"
    if "kas" in msg or "key admin" in msg or "not initialized" in msg:
        return "kas_unavailable"
    if "public key" in msg:
        return "invalid_public_key"
    if isinstance(error, pyjwt.InvalidTokenError):
        return "invalid_token"
    return "unknown"


def _best_effort_claims(token: str) -> dict[str, Any] | None:
    """Decode token without verification to extract claims for failure events."""
    try:
        return pyjwt.decode(token, options={"verify_signature": False}, algorithms=["RS256"])
    except Exception:
        return None


async def _verify_jwt(token: str) -> dict[str, Any] | None:
    """Verify JWT using KAS and return claims, or None if KAS is not initialized.

    Raises PlatformError when auth is required (REQUIRE_AUTH=true) but KAS
    is not initialized — this prevents forged tokens from being accepted
    without signature verification.
    """
    if not is_kas_client_initialized():
        if _is_auth_required():
            raise PlatformError(
                message="Token verification unavailable (KAS not initialized)",
                status_code=503,
            )
        return None

    claims = pyjwt.decode(token, options={"verify_signature": False})
    site_id = claims.get(_APPIAN_SITE_ID_KEY)
    if not site_id:
        raise PlatformError(message="Missing site ID in token", status_code=401)

    kas_client = get_kas_client()
    public_key_str = await kas_client.get_public_key(int(site_id))
    public_key = _parse_public_key(public_key_str)
    pyjwt.decode(
        token,
        public_key,
        algorithms=_SUPPORTED_ALGORITHMS,
        options={"verify_aud": False},
    )
    return claims


def _parse_public_key(key_str: str):
    """Parse public key from DER (base64) or PEM format."""
    import base64

    from cryptography.hazmat.primitives.serialization import (
        load_der_public_key,
        load_pem_public_key,
    )

    try:
        key_der = base64.b64decode(key_str)
        return load_der_public_key(key_der)
    except (ValueError, TypeError):
        return load_pem_public_key(key_str.encode())


# Memoized tool_name → declared action_type, so the AMP metric doesn't pay a
# tool lookup per call. This is a static inventory cache (bounded by the number
# of registered tools, ~100), not per-session state.
_action_type_cache: dict[tuple[str, str], str | None] = {}


async def _resolve_action_type(mcp_server, server_name: str, tool_name: str) -> str | None:
    """Look up a tool's declared ``action_type`` metadata, best effort.

    LCP tools declare ``@mcp.tool(meta={"action_type": "GET" | "CREATE" | ...})``.
    Servers that don't declare it fall back to name-based classification in
    ``composer_logging.amp_metrics.classify_action``.

    Args:
        mcp_server: FastMCP server instance handling the call.
        server_name: Logical MCP server name, used to key the cache.
        tool_name: Name of the tool being called.

    Returns:
        The declared action type, or None when the tool declares none or the
        lookup fails.
    """
    key = (server_name, tool_name)
    if key in _action_type_cache:
        return _action_type_cache[key]

    action_type: str | None = None
    try:
        tool = await mcp_server.get_tool(tool_name)
        meta = getattr(tool, "meta", None) or {}
        raw = meta.get("action_type")
        action_type = str(raw) if raw else None
    except Exception:
        logger.debug("[JSONRPC] action_type lookup failed for tool=%s", tool_name, exc_info=True)

    _action_type_cache[key] = action_type
    return action_type


def build_jsonrpc_handler(
    mcp_server,
    *,
    set_prefix: Callable[[str], None] | None = None,
    server_name: str = "",
):
    """Build a Starlette POST handler that dispatches JSON-RPC calls to *mcp_server*.

    ContextVar state (e.g. naming prefix) is isolated per application UUID.
    Calls that include an ``appUuid`` argument share a persistent context
    with other calls for the same app.  Calls without ``appUuid`` get a
    fresh context every time.

    When ``createApplication`` returns a new app with a prefix, the prefix
    is seeded into the new app's context via *set_prefix* so that
    subsequent create calls automatically pick it up.

    Args:
        mcp_server: FastMCP server instance.
        set_prefix: Optional callable that sets the naming prefix in the
            current ContextVar scope.  Passed by the LCP MCP server so
            the handler can seed prefixes without importing tool internals.

    Usage::

        from shared_mcp_utils.jsonrpc import build_jsonrpc_handler
        from lcp_mcp_server.tools import set_prefix
        Route("/jsonrpc", build_jsonrpc_handler(mcp, set_prefix=set_prefix), methods=["POST"])
    """

    # Per-app persistent contexts: appUuid → contextvars.Context (LRU, bounded)
    _MAX_APP_CONTEXTS = 128
    _app_contexts: collections.OrderedDict[str, contextvars.Context] = collections.OrderedDict()

    def _get_app_context(app_uuid: str) -> contextvars.Context:
        if app_uuid in _app_contexts:
            _app_contexts.move_to_end(app_uuid)
            return _app_contexts[app_uuid]
        if len(_app_contexts) >= _MAX_APP_CONTEXTS:
            evicted_key, _ = _app_contexts.popitem(last=False)
            logger.debug(
                "[JSONRPC] Evicted app context %s (limit=%d)",
                evicted_key,
                _MAX_APP_CONTEXTS,
            )
        _app_contexts[app_uuid] = contextvars.copy_context()
        return _app_contexts[app_uuid]

    def _seed_prefix(app_uuid: str, prefix: str) -> None:
        """Seed the naming prefix into an app's context via set_prefix."""
        if not set_prefix:
            return
        ctx = _get_app_context(app_uuid)
        ctx.run(set_prefix, prefix)
        logger.info("[JSONRPC] Seeded prefix %r for app %s", prefix, app_uuid)

    async def _handle(request: Request) -> JSONResponse:
        try:
            body = await request.json()
        except Exception:
            return _error_response(None, _PARSE_ERROR, "Parse error")

        if not isinstance(body, dict):
            return _error_response(None, _INVALID_REQUEST, "Invalid Request")

        method = body.get("method")
        req_id = body.get("id")
        params = body.get("params", {})

        if not isinstance(method, str) or not method:
            return _error_response(req_id, _INVALID_REQUEST, "Invalid Request")

        if method == "initialize":
            return JSONResponse(
                {
                    "jsonrpc": "2.0",
                    "id": req_id,
                    "result": {
                        "protocolVersion": "2025-03-26",
                        "capabilities": {"tools": {}},
                        "serverInfo": {"name": mcp_server.name, "version": "1.0"},
                    },
                }
            )

        # ── JWT enforcement for all methods except initialize ──────────
        # Extract Bearer token from Authorization header
        auth_header = request.headers.get("authorization", "")
        bearer_token = (
            auth_header.removeprefix("Bearer ").strip() if auth_header.lower().startswith("bearer ") else None
        )

        # Fail-closed: when auth is required (KAS initialized), reject
        # requests with no token. This closes the gap from LCP-59496 where
        # tools/list was unauthenticated and tools/call allowed missing tokens.
        if _is_auth_required() and not bearer_token:
            logger.warning(
                "[JSONRPC] Rejected unauthenticated %s request (KAS initialized, no Bearer token)",
                method,
            )
            emit_auth_event(
                AuthEvent(
                    event_type="auth_attempt",
                    outcome="failure",
                    timestamp=datetime.now(timezone.utc).isoformat(),
                    source="mcp",
                    service=server_name,
                    reason="credentials_not_found",
                    correlation_id=None,
                )
            )
            with _tracer.start_as_current_span(
                "mcp.auth.rejected",
                kind=SpanKind.SERVER,
            ) as span:
                span.set_attribute("mcp.method", method)
                span.set_attribute("mcp.auth.reason", "missing_token")
                if server_name:
                    span.set_attribute("mcp.server", server_name)
                span.set_status(StatusCode.ERROR, "authentication_required")
            return _error_response(req_id, -32000, "Authentication required")

        # Verify token if present (even when auth is not strictly required,
        # reject invalid tokens)
        if bearer_token:
            try:
                claims = await _verify_jwt(bearer_token)
                if claims:
                    site_id = claims.get(_APPIAN_SITE_ID_KEY)
                    emit_auth_event(
                        AuthEvent(
                            event_type="auth_attempt",
                            outcome="success",
                            timestamp=datetime.now(timezone.utc).isoformat(),
                            source="mcp",
                            service=server_name,
                            site_id=str(site_id) if site_id is not None else None,
                            user_id=str(claims.get("sub")) if claims.get("sub") is not None else None,
                            correlation_id=None,
                            token_claims_subset=_extract_token_claims_subset(claims),
                        )
                    )
                else:
                    # KAS not initialized, auth not required — skipped
                    emit_auth_event(
                        AuthEvent(
                            event_type="auth_attempt",
                            outcome="skipped",
                            timestamp=datetime.now(timezone.utc).isoformat(),
                            source="mcp",
                            service=server_name,
                            correlation_id=None,
                        )
                    )
            except (PlatformError, pyjwt.InvalidTokenError) as auth_err:
                logger.warning("[JSONRPC] JWT verification failed: %s", auth_err)
                failure_claims = _best_effort_claims(bearer_token)
                emit_auth_event(
                    AuthEvent(
                        event_type="auth_attempt",
                        outcome="failure",
                        timestamp=datetime.now(timezone.utc).isoformat(),
                        source="mcp",
                        service=server_name,
                        reason=_map_auth_error_to_reason(auth_err),
                        site_id=str(failure_claims.get(_APPIAN_SITE_ID_KEY))
                        if failure_claims and failure_claims.get(_APPIAN_SITE_ID_KEY) is not None
                        else None,
                        user_id=str(failure_claims.get("sub"))
                        if failure_claims and failure_claims.get("sub") is not None
                        else None,
                        correlation_id=None,
                        token_claims_subset=_extract_token_claims_subset(failure_claims) if failure_claims else None,
                    )
                )
                with _tracer.start_as_current_span(
                    "mcp.auth.rejected",
                    kind=SpanKind.SERVER,
                ) as span:
                    span.set_attribute("mcp.method", method)
                    span.set_attribute("mcp.auth.reason", "verification_failed")
                    if server_name:
                        span.set_attribute("mcp.server", server_name)
                    span.set_status(StatusCode.ERROR, "authentication_failed")
                return _error_response(req_id, -32000, f"Authentication failed: {auth_err}")
        else:
            claims = None

        # Bind site_id into the logging context so every log record emitted
        # while handling this request carries it. The reset lives in the
        # `handler` wrapper below, so it covers every exit path.
        raw_sid = claims.get(_APPIAN_SITE_ID_KEY) if claims else None
        if raw_sid is not None:
            site_id_var.set(str(raw_sid))

        if method == "tools/list":
            tools = await mcp_server.list_tools()
            tool_list = [
                {
                    "name": t.name,
                    "description": t.description or "",
                    "inputSchema": t.parameters,
                    "_meta": t.meta,
                }
                for t in tools
            ]
            return JSONResponse({"jsonrpc": "2.0", "id": req_id, "result": {"tools": tool_list}})

        # Resolve tool name and arguments from either calling convention
        if method == "tools/call":
            name = params.get("name", "")
            args = params.get("arguments", {})
        else:
            # AIP Tool Server: method IS the tool name
            name = method
            args = params.get("arguments", params)

        if not name:
            return _error_response(req_id, _METHOD_NOT_FOUND, "Method not found")

        # Extract object identifier for log filtering (pipelineId or interfaceUuid)
        _obj_id = args.get("pipelineId") or args.get("interfaceUuid") or ""
        _obj_tag = f" obj={_obj_id[:8]}" if _obj_id else ""
        logger.info(
            "[JSONRPC] tool_call tool=%s%s args=%s",
            name,
            _obj_tag,
            json.dumps(args, default=str),
        )

        # AMP tool-call metric context. Emitted at both exits below so the
        # devagent_tool_metrics log sees every call, successful or not.
        _amp_t0 = time.monotonic()
        _amp_site_id = str(claims.get(_APPIAN_SITE_ID_KEY) or "") if claims else ""
        _amp_action_type = await _resolve_action_type(mcp_server, server_name, name)

        def _emit_amp_metric(success: bool) -> None:
            record_tool_call_metric(
                mcp_name=server_name,
                tool_name=name,
                duration_ms=int((time.monotonic() - _amp_t0) * 1000),
                success=success,
                declared_action_type=_amp_action_type,
                site_id=_amp_site_id,
            )

        parent_ctx = _propagator.extract(dict(request.headers))

        with _tracer.start_as_current_span(
            f"mcp.tool.{name}",
            context=parent_ctx,
            kind=SpanKind.SERVER,
        ) as span:
            span.set_attribute("mcp.tool.name", name)
            if server_name:
                span.set_attribute("mcp.server", server_name)
            if _obj_id:
                span.set_attribute("mcp.object.id", _obj_id)
            if claims:
                site_id = claims.get(_APPIAN_SITE_ID_KEY)
                if site_id:
                    span.set_attribute("appian.site.id", str(site_id))

            # OpenInference attributes for Phoenix LLM observability.
            # Set kind and input early so they appear even if tool throws.
            # Tempo silently drops attributes >2048 bytes (span still works).
            span.set_attribute("openinference.span.kind", "TOOL")

            try:
                args = {k: v for k, v in args.items() if v is not None}

                span.set_attribute("input.value", json.dumps(args, default=str))

                if _TRACE_VERBOSE:
                    span.add_event("tool.input", {"params": json.dumps(args, default=str)[:_TRACE_VERBOSE_MAX_SIZE]})

                # Extract per-request auth from _meta and HTTP headers
                meta = params.get("_meta") or {}
                cb_url = meta.get("callback_url") if isinstance(meta, dict) else None
                meta_app_uuid = meta.get("app_uuid") if isinstance(meta, dict) else None
                meta_story_id = meta.get("story_id") if isinstance(meta, dict) else None
                logger.info(
                    "[JSONRPC] auth callback_url=%s bearer=%s",
                    cb_url or "(none)",
                    "present" if bearer_token else "(none)",
                )

                # Inject appUuid for Appian object creation tools (allowlist).
                # These are the LCP MCP tools that accept appUuid and create
                # top-level design objects that should belong to an application.
                _APP_UUID_TOOLS = {
                    "createInterface",
                    "createExpressionRule",
                    "createRecordType",
                    "createProcessModel",
                    "createConnectedSystem",
                    "createConstant",
                    "createGroup",
                    "createSite",
                    "createWebApi",
                    "createFolder",
                    "createIntegration",
                }
                if meta_app_uuid and name in _APP_UUID_TOOLS:
                    args["appUuid"] = meta_app_uuid
                    logger.info("[JSONRPC] Injected appUuid=%s for tool=%s", meta_app_uuid, name)
                elif name in _APP_UUID_TOOLS:
                    logger.warning(
                        "[JSONRPC] NO app_uuid in _meta for tool=%s, appUuid from LLM=%s", name, args.get("appUuid")
                    )

                # Run in per-app context if appUuid is present, otherwise
                # isolated default context to prevent cross-contamination.
                app_uuid = args.get("appUuid")
                if app_uuid:
                    span.set_attribute("mcp.app_uuid", app_uuid)
                    ctx = _get_app_context(app_uuid)

                    def _set_and_call():
                        _callback_url_var.set(cb_url)
                        _auth_token_var.set(bearer_token)
                        _app_uuid_var.set(meta_app_uuid)
                        _story_id_var.set(meta_story_id)
                        # The cached context snapshot carries the site_id of
                        # whichever tenant used this appUuid first, so re-bind
                        # it per request or tool-call logs get attributed to
                        # the wrong tenant.
                        site_id_var.set(str(raw_sid) if raw_sid is not None else None)
                        # Intentionally no detach(). attach() modifies the cached
                        # contextvars.Context so that when create_task(context=ctx)
                        # runs the coroutine, child spans parent under this tool's
                        # mcp.tool.* span. The "leaked" context is overwritten on
                        # the next tool call for this appUuid.
                        from opentelemetry.context import attach
                        from opentelemetry.trace import set_span_in_context

                        attach(set_span_in_context(span))
                        return mcp_server.call_tool(name, args)

                    loop = asyncio.get_running_loop()
                    result = await loop.create_task(
                        ctx.run(_set_and_call),
                        context=ctx,
                    )
                else:
                    _callback_url_var.set(cb_url)
                    _auth_token_var.set(bearer_token)
                    _app_uuid_var.set(meta_app_uuid)
                    _story_id_var.set(meta_story_id)
                    result = await mcp_server.call_tool(name, args)

                content = [c.model_dump() for c in result.content]

                # Set output.value for Phoenix (full content, no truncation)
                span.set_attribute("output.value", json.dumps(content, default=str))

                if _TRACE_VERBOSE:
                    span.add_event(
                        "tool.output", {"result": json.dumps(content, default=str)[:_TRACE_VERBOSE_MAX_SIZE]}
                    )
                logger.info(
                    "[JSONRPC] tool_result tool=%s%s isError=False content=%s",
                    name,
                    _obj_tag,
                    json.dumps(content, default=str),
                )

                # After createApplication, seed the prefix into the new app's
                # context so subsequent calls with that appUuid get it.
                if name == "createApplication" and set_prefix:
                    data = _extract_text_result(content)
                    if data and data.get("uuid") and data.get("prefix"):
                        _seed_prefix(data["uuid"], data["prefix"])

                _emit_amp_metric(success=True)
                return JSONResponse(
                    {
                        "jsonrpc": "2.0",
                        "id": req_id,
                        "result": {"content": content, "isError": False},
                    }
                )
            except Exception as exc:
                span.set_status(StatusCode.ERROR, str(exc))
                span.record_exception(exc)
                span.set_attribute("output.value", f"ERROR: {exc}")
                logger.exception("[JSONRPC] tool_error tool=%s error=%s", name, exc)
                _emit_amp_metric(success=False)
                return JSONResponse(
                    {
                        "jsonrpc": "2.0",
                        "id": req_id,
                        "result": {
                            "content": [{"type": "text", "text": str(exc)}],
                            "isError": True,
                        },
                    }
                )

    async def handler(request: Request) -> JSONResponse:
        """Handle one JSON-RPC request, always releasing the logging context.

        `site_id_var` is bound partway through `_handle` and read by the log
        formatter; resetting here guarantees the binding is released on every
        exit path (tools/list, unknown method, and raises included).
        """
        site_id_token = site_id_var.set(site_id_var.get())
        try:
            return await _handle(request)
        finally:
            site_id_var.reset(site_id_token)

    return handler
