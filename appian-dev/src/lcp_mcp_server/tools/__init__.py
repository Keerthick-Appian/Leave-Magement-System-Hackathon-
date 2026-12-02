"""Tools package — helper utilities and per-domain tool modules."""

import json
from http import HTTPStatus
from pathlib import Path
from typing import Annotated, Any, Dict

import attrs
import httpx
from composer_logging import get_logger
from fastmcp.exceptions import ToolError
from lcp_api_plugin_client.types import Unset
from pydantic import BeforeValidator, Field

logger = get_logger(__name__)


class _RawWireDict(dict):
    """A wire dict standing in for a model instance the parser could not build.

    The generated ``from_dict`` wraps each nullable list-of-model-refs parse in
    ``try/except (TypeError, ValueError, AttributeError, KeyError)`` and falls back to
    the raw data, so one unparseable element degrades the whole list to wire dicts —
    a JSON ``null`` in an enum-typed field is enough, because generated enum parsing
    raises on None. ``to_dict`` has no matching guard: it calls ``item.to_dict()`` on
    every element unconditionally and raises ``AttributeError`` on a plain dict.

    Being a ``dict`` subclass with a ``to_dict``, this satisfies that call while
    serializing exactly as the dict it wraps — so the keys stay the camelCase ones the
    server sent. That matters because the keys an agent reads are the keys it echoes
    back on a write: a response re-keyed to snake_case has every field silently dropped
    by the ``extra='forbid'`` write models, including the flags that make the server
    refuse a write it cannot make faithfully.
    """

    def to_dict(self) -> dict:
        return dict(self)


def _wrap_unparsed_models(node, _seen=None):
    """Make every raw wire dict inside ``node``'s lists answer ``to_dict()``.

    Walks the attrs object graph in place. Only list *elements* are wrapped: those are
    the positions the generated ``to_dict`` calls ``to_dict()`` on. Wrapping is
    harmless where the list was free-form anyway, since the wrapper is still a dict.
    """
    _seen = _seen if _seen is not None else set()
    if id(node) in _seen:
        return node
    _seen.add(id(node))

    if isinstance(node, list):
        for i, item in enumerate(node):
            if type(item) is dict:
                node[i] = _RawWireDict(item)
            else:
                _wrap_unparsed_models(item, _seen)
    elif isinstance(node, dict):
        for value in node.values():
            _wrap_unparsed_models(value, _seen)
    elif attrs.has(type(node)):
        for field in attrs.fields(type(node)):
            _wrap_unparsed_models(getattr(node, field.name), _seen)
    return node


def _safe_to_dict(result):
    """Serialize an API result, preserving the server's own key spelling.

    An element the generated parser could not build degrades to a raw wire dict, which
    makes ``to_dict()`` raise. Repair those and retry, rather than falling back to
    ``attrs.asdict`` — that fallback renames every key in the response to its Python
    attribute name (``unsupportedFilter`` → ``unsupported_filter``) and leaks
    ``additional_properties``. See BUG-nullable-enum-key-flip.md.
    """
    if not result:
        return {}
    # A plain dict is already structured content (e.g. a response the SDK parsed
    # straight to dict, or one a caller pre-serialized) — return it unchanged
    # rather than calling .to_dict() on it, which would raise AttributeError.
    if isinstance(result, dict):
        return result
    try:
        return result.to_dict()
    except AttributeError:
        pass

    try:
        return _wrap_unparsed_models(result).to_dict()
    except AttributeError:
        # Nothing left to do but report *something*; the snake_case keys are wrong for
        # an echo, so say so loudly rather than returning them silently.
        logger.warning(
            "to_dict() failed for %s even after repair; falling back to attribute "
            "names, which are not the API's key spelling",
            type(result).__name__,
            exc_info=True,
        )
        from lcp_api_plugin_client.types import UNSET

        def _filter(_attr, value):
            return not isinstance(value, type(UNSET))

        return attrs.asdict(result, filter=_filter)


def _coerce_json_str_to_list(v):
    """Coerce a JSON string to a list. MCP tool calls may deliver list args as strings."""
    if isinstance(v, str):
        try:
            parsed = json.loads(v)
            if isinstance(parsed, list):
                return parsed
        except (json.JSONDecodeError, TypeError):
            pass
    return v


def _coerce_json_str_to_dict(v):
    """Coerce a JSON string to a dict. MCP tool calls may deliver dict/object args as strings.

    Used for locale map fields that can be either a plain string or a dict of locale->string mappings.
    """
    if isinstance(v, str):
        try:
            parsed = json.loads(v)
            if isinstance(parsed, dict):
                return parsed
        except (json.JSONDecodeError, TypeError):
            pass
    return v


JsonListOfDicts = Annotated[list[dict], BeforeValidator(_coerce_json_str_to_list)]

# Shared description for the optional optimistic-concurrency ``versionId`` on update/configure
# tools. One definition so the text cannot drift between tools. Tools whose guard targets a
# specific object or tool (e.g. record data, custom record fields) keep bespoke descriptions.
VersionIdGuard = Annotated[
    str | None,
    Field(
        description=(
            "Optimistic-concurrency guard. Pass the version ID field returned by the object's "
            "get tool: the write is rejected with an error if it no longer matches, i.e. if the "
            "object changed since you read it. If omitted, the write overwrites whatever is there "
            "now, silently clobbering any concurrent change."
        )
    ),
]

# ── Expression file helpers ───────────────────────────────────────────────────
# Expressions can be exchanged as local files so AI agents can edit them with
# efficient line-based patches rather than regenerating entire expressions.
#
# The agent controls the file location by passing expressionFilePath to
# get* (write target) and create*/update* (read source).


def write_expression_to_path(file_path: str, expression: str | None) -> None:
    """Write expression content to an agent-specified path."""
    path = Path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(expression or "", encoding="utf-8")


def read_expression_from_file(file_path: str) -> str:
    """Read expression content from a file path.

    Raises ToolError if the file is missing or empty.
    """
    path = Path(file_path)
    if not path.is_file():
        raise ToolError(f"expressionFilePath not found: {file_path}")
    text = path.read_text(encoding="utf-8")
    if not text.strip():
        raise ToolError(f"expressionFilePath is empty: {file_path}")
    return text


def resolve_expression(expression: str | None, expressionFilePath: str | None) -> str | None:
    """Resolve expression from either inline string or file path.

    expressionFilePath takes precedence if both are provided.
    Returns None if neither is provided (caller decides whether that's an error).

    Applies auto-fixups (e.g., quoting unquoted record type references with spaces)
    before returning the expression text.
    """
    from lcp_mcp_server.tools.expression_fixups import (
        auto_quote_record_type_refs,
        reject_no_uuid_record_refs,
    )

    resolved: str | None = None
    if expressionFilePath:
        resolved = read_expression_from_file(expressionFilePath)
    elif expression:
        resolved = expression

    if resolved is not None:
        resolved = auto_quote_record_type_refs(resolved)
        reject_no_uuid_record_refs(resolved)

    return resolved


def write_back_expression(expressionFilePath: str | None, resolved: str | None, result: dict | None = None) -> None:
    """Write the saved expression back to the file on success.

    Call this ONLY after the API call succeeds. The file is rewritten with the
    expression Appian returned in ``result`` when there is one, since what Appian
    stored can differ from what was sent; otherwise with ``resolved``, the text that
    was sent after auto-fixups (e.g., quoting record type refs). Either way the file
    matches what Appian stored, as it does after a get with expressionFilePath.

    No-op if expressionFilePath is None or there is no expression to write.
    """
    saved = result.get("expression") if isinstance(result, dict) else None
    expression = saved if isinstance(saved, str) and saved else resolved
    if expressionFilePath and expression:
        write_expression_to_path(expressionFilePath, expression)


class LCPResponseError(Exception):
    """Raised when the LCP API returns an unparseable or error response."""

    def __init__(self, status_code: int, content_type: str, body_preview: str):
        self.status_code = status_code
        self.content_type = content_type
        self.body_preview = body_preview
        super().__init__(f"LCP API error: HTTP {status_code} ({content_type}). Response: {body_preview}")


def unwrap_response(response) -> Any:
    """Extract the parsed result from an SDK detailed response.

    Raises LCPResponseError when the response is an error (4xx/5xx parsed as an
    SDK Error object) or when the response cannot be parsed at all.
    """
    from lcp_api_plugin_client.models.error import Error as SDKError

    if response.parsed is not None:
        # SDK parses 400/403/500 into Error attrs objects — raise, don't return.
        if isinstance(response.parsed, SDKError):
            status_code = (
                response.status_code.value
                if isinstance(response.status_code, HTTPStatus)
                else int(response.status_code)
            )
            # Include validation details if present (e.g., discovery errors)
            body_preview = response.parsed.error
            if response.parsed.details and not isinstance(response.parsed.details, Unset):
                detail_msgs = [
                    f"{d.source}: {d.message}" if getattr(d, "source", None) else d.message
                    for d in response.parsed.details
                ]
                body_preview = f"{body_preview} — {'; '.join(detail_msgs)}"
            raise LCPResponseError(
                status_code,
                response.headers.get("content-type", "unknown"),
                body_preview,
            )
        return response.parsed

    # parsed is None — either a successful response with no body to parse, or one we could
    # not read. A delete returns 2xx with an empty body, and treating that as unparseable is
    # how a successful delete came back to the agent as "API error (HTTP 200): " with nothing
    # after the colon, rendering a red Failed step for work that had already happened.
    status_code = (
        response.status_code.value if isinstance(response.status_code, HTTPStatus) else int(response.status_code)
    )
    # 2xx with empty body (e.g., 204 No Content from deletes) is success
    if 200 <= status_code < 300 and not response.content.strip():
        return None

    content_type = response.headers.get("content-type", "unknown")
    body_preview = response.content.decode(errors="replace")[:200]
    raise LCPResponseError(status_code, content_type, body_preview)


def unwrap_delete_response(response) -> None:
    """Validate a DELETE response, raising LCPResponseError on any failure.

    DELETE endpoints return 204 No Content on success, which leaves
    ``response.parsed`` as None.  Handing that to ``unwrap_response``
    directly would misread success as an unparseable error, so 2xx is
    treated as success here and everything else is delegated to
    ``unwrap_response`` to build the structured error.

    Accepts the whole 2xx range rather than 204 alone so a handler that
    returns 200 with a body does not surface as a false failure.
    """
    status_code = (
        response.status_code.value if isinstance(response.status_code, HTTPStatus) else int(response.status_code)
    )
    if 200 <= status_code < 300:
        logger.debug("[DELETE] success: HTTP %d", status_code)
        return

    # Non-2xx — let unwrap_response raise from the SDK Error model or raw body.
    logger.warning(
        "[DELETE] failure: HTTP %d (content-type=%s)",
        status_code,
        response.headers.get("content-type", "unknown"),
    )
    unwrap_response(response)

    # Defensive: unwrap_response *returns* when a non-2xx body happens to
    # parse into a model that isn't SDK Error.  Never report success here.
    raise LCPResponseError(
        status_code,
        response.headers.get("content-type", "unknown"),
        f"DELETE failed with HTTP {status_code}",
    )


def _exception_chain(e: Exception) -> str:
    """Walk the __cause__ chain and return repr of each, joined with ' -> '.

    httpx network exceptions often have an empty str() (e.g. ConnectError(''))
    while the root cause (an OSError) carries the actual message.  Including
    every layer preserves the full picture for debugging.
    """
    parts: list[str] = []
    seen: set[int] = set()
    cur: BaseException | None = e
    while cur and id(cur) not in seen:
        seen.add(id(cur))
        parts.append(repr(cur))
        cur = cur.__cause__
    return " -> ".join(parts)


def handle_tool_error(e: Exception, tool_name: str) -> Dict[str, Any]:
    """Handle tool execution errors with structured responses.

    .. deprecated::
        Use ``raise tool_error(e)`` instead for MCP protocol-compliant error signaling.
    """
    if isinstance(e, LCPResponseError):
        logger.error(f"[{tool_name}] LCP response error: {e}", exc_info=True)
        return {
            "success": False,
            "error": str(e),
            "error_type": "api_error",
            "status_code": e.status_code,
        }
    elif isinstance(e, httpx.HTTPStatusError):
        status_code = e.response.status_code
        logger.error(f"[{tool_name}] HTTP error {status_code}: {e}", exc_info=True)
        try:
            error_detail = e.response.json().get("error", str(e))
        except Exception:
            error_detail = str(e)
        return {
            "success": False,
            "error": f"HTTP {status_code}: {error_detail}",
            "error_type": "http_error",
            "status_code": status_code,
        }
    elif isinstance(e, (httpx.ConnectError, httpx.TimeoutException, httpx.NetworkError)):
        detail = _exception_chain(e)
        logger.error(f"[{tool_name}] Network error: {detail}", exc_info=True)
        return {
            "success": False,
            "error": f"Network error: {detail}",
            "error_type": "network_error",
        }
    else:
        logger.error(f"[{tool_name}] Unexpected error: {e}", exc_info=True)
        return {"success": False, "error": str(e), "error_type": "api_error"}


def tool_error(e: Exception) -> ToolError:
    """Build a ToolError with a classified, LLM-friendly message.

    Raises via the MCP protocol's isError flag so hosts can distinguish
    tool failures from successful results.
    """
    if isinstance(e, ToolError):
        return e
    if isinstance(e, LCPResponseError):
        msg = f"API error (HTTP {e.status_code}): {e.body_preview}"
    elif isinstance(e, httpx.HTTPStatusError):
        status_code = e.response.status_code
        try:
            error_detail = e.response.json().get("error", str(e))
        except Exception:
            error_detail = e.response.text[:200]
        msg = f"HTTP {status_code}: {error_detail}"
    elif isinstance(e, (httpx.ConnectError, httpx.TimeoutException, httpx.NetworkError)):
        msg = f"Network error: {_exception_chain(e)}"
    else:
        msg = f"Unexpected error: {e}"
    return ToolError(msg)
