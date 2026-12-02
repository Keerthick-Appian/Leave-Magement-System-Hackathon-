"""Pre-write checkpoint for mutating MCP tool calls.

Before any UPDATE or DELETE tool executes, this module creates a checkpoint
snapshot of the target object via the LCP /design-objects/checkpoint API.
The checkpoint UUID is returned in the tool result so that rollback logic
in developer-copilot can restore unplanned modifications.

Feature detection: calls GET /lcp/api/versions to check if the site supports
any of the checkpoint API versions (2026-07-20, 2026-07-17). The best
available version is used in X-Appian-Api-Version headers. Successful results
are cached with a 1-hour TTL; transient errors (network, auth) are not cached.

Non-blocking: checkpoint failures are logged and swallowed — they never
prevent the underlying tool operation from proceeding.
"""

from __future__ import annotations

import asyncio
import contextvars
import time

import httpx
from composer_logging import get_logger
from shared_mcp_utils.jsonrpc import get_auth_token, get_callback_url

logger = get_logger(__name__)

# Supported checkpoint API versions in preference order (newest first).
_CHECKPOINT_VERSIONS = ["2026-07-20", "2026-07-17"]


# Cache stores (best_version: str | None, expires_at: float) per callback_url.
_VERSION_CACHE_TTL_SECONDS = 3600  # 1 hour
_version_cache: dict[str, tuple[str | None, float]] = {}
_version_cache_lock = asyncio.Lock()


async def _is_checkpoint_enabled(token: str, callback_url: str) -> bool:
    """Check if the checkpoint feature is available on the target site.

    Calls GET /lcp/api/versions on the target site and checks if any
    supported checkpoint version is present. The result is cached per
    callback_url with a 1-hour TTL.

    Args:
        token: JWT bearer token for authenticating with the LCP API.
        callback_url: The site's base callback URL (e.g. from X-Callback-Api-Url).

    Returns:
        True if checkpoints are available, False otherwise.
    """
    version = await _get_best_version_cached(token, callback_url)
    return version is not None


async def _get_checkpoint_api_version(token: str, callback_url: str) -> str | None:
    """Return the best checkpoint API version supported by the site.

    Checks site versions against _CHECKPOINT_VERSIONS in preference order.
    Returns the first match, or None if no supported version is found.
    Cached alongside the _is_checkpoint_enabled check.
    """
    return await _get_best_version_cached(token, callback_url)


class _VersionFetchError(Exception):
    """Raised when the /versions request fails due to a transient error.

    Used internally to distinguish network/auth errors (should not be cached)
    from a successful response that contains no supported version (should be cached).
    """


async def _get_best_version_cached(token: str, callback_url: str) -> str | None:
    """Get the best supported version with per-site caching and TTL.

    Successful results (including None meaning "no supported version") are
    cached for _VERSION_CACHE_TTL_SECONDS. Transient errors (network, auth)
    are NOT cached so the next request retries immediately.
    """
    now = time.monotonic()
    cached = _version_cache.get(callback_url)
    if cached is not None:
        result, expires_at = cached
        if now < expires_at:
            return result

    async with _version_cache_lock:
        # Double-check after acquiring lock
        cached = _version_cache.get(callback_url)
        if cached is not None:
            result, expires_at = cached
            if now < expires_at:
                return result

        try:
            result = await _fetch_best_version(token, callback_url)
        except _VersionFetchError:
            # Transient error — don't cache, return None (fail-closed)
            return None
        _version_cache[callback_url] = (result, now + _VERSION_CACHE_TTL_SECONDS)
        return result


async def _fetch_best_version(token: str, callback_url: str) -> str | None:
    """Call GET /lcp/api/versions and return the best supported checkpoint version.

    Checks site versions against _CHECKPOINT_VERSIONS in preference order
    (newest first). Returns the first match, or None if no supported
    version is found.

    Raises:
        _VersionFetchError: On network, auth, or unexpected errors (transient).
    """
    base_url = callback_url.rstrip("/") + "/suite/lcp/api"
    url = f"{base_url}/versions"
    headers = {
        "Authorization": f"Bearer {token}",
        "Accept": "application/json",
    }
    try:
        async with httpx.AsyncClient(timeout=10.0) as client:
            resp = await client.get(url, headers=headers)
            resp.raise_for_status()
        data = resp.json()
        site_versions = {v.get("version") for v in data.get("versions", [])}
        # Pick the first (most preferred) version the site supports
        for version in _CHECKPOINT_VERSIONS:
            if version in site_versions:
                logger.info(
                    "[TOOL_CHECKPOINT] Version check for %s: using %s",
                    callback_url[:40],
                    version,
                )
                return version
        logger.info(
            "[TOOL_CHECKPOINT] Version check for %s: no supported version found (site has: %s)",
            callback_url[:40],
            sorted(site_versions),
        )
        return None
    except Exception as exc:
        logger.warning(
            "[TOOL_CHECKPOINT] Version check failed for %s: %s — defaulting to disabled",
            callback_url[:40],
            exc,
        )
        raise _VersionFetchError(str(exc)) from exc


# Object types supported by the LCP checkpoint API (CheckpointObjectType enum).
# Source of truth: ~/repo/ae/api-specs/lcp-planned.openapi.yaml
# Maps MCP tool object_type string → LCP checkpoint API objectType value.
_CHECKPOINT_OBJECT_TYPES: dict[str, str] = {
    "Connected System": "ConnectedSystem",
    "Constant": "Constant",
    "Expression Rule": "ExpressionRule",
    "Integration": "Integration",
    "Interface": "Interface",
    "Record Type": "RecordType",
    "Site": "Site",
    "Web API": "WebApi",
    "AI Agent": "AiAgent",
    "Process Model": "ProcessModel",
}

# Shared httpx client — created lazily on first use with a lock to prevent
# concurrent coroutines from creating duplicate clients (matches the
# CheckpointService pattern in developer-copilot).
_client: httpx.AsyncClient | None = None
_client_lock = asyncio.Lock()


# What the in-flight write targets, as its caller named it: a sub-object tool returns the
# sub-object's uuid while the object being versioned is the parent record type.
_write_target: contextvars.ContextVar[tuple[str, str] | None] = contextvars.ContextVar("_write_target", default=None)


def get_write_target() -> tuple[str, str] | None:
    """The (object_type, uuid) the current write targets, or None."""
    return _write_target.get()


async def _get_client() -> httpx.AsyncClient:
    """Return the shared async HTTP client, creating it lazily.

    Uses a lock to prevent concurrent coroutines from creating duplicate
    clients during the initial creation window (TOCTOU guard).
    """
    global _client
    if _client is not None and not _client.is_closed:
        return _client
    async with _client_lock:
        # Double-check after acquiring lock
        if _client is None or _client.is_closed:
            _client = httpx.AsyncClient(timeout=10.0)
    return _client


async def checkpoint_before_write(
    object_type: str,
    uuid: str,
) -> str | None:
    """Create a checkpoint snapshot of the target object before mutation.

    Args:
        object_type: MCP tool meta object_type (e.g. "Interface", "Record Type")
        uuid: The appianId of the object being modified

    Returns:
        The checkpoint UUID on success, or None on failure/disabled.
        Never raises — failures are logged and swallowed.
    """
    logger.debug("[TOOL_CHECKPOINT] PRE-WRITE called: object_type=%s uuid=%s", object_type, uuid)
    if uuid:
        _write_target.set((object_type, uuid))
    if not uuid:
        logger.debug("[TOOL_CHECKPOINT] PRE-WRITE: no uuid provided")
        return None

    checkpoint_type = _CHECKPOINT_OBJECT_TYPES.get(object_type)
    if not checkpoint_type:
        logger.debug("[TOOL_CHECKPOINT] PRE-WRITE: unsupported type %s", object_type)
        return None

    token = get_auth_token()
    callback_url = get_callback_url()
    if not token or not callback_url:
        logger.debug(
            "[TOOL_CHECKPOINT] PRE-WRITE: missing auth (token=%s, callback_url=%s)",
            bool(token),
            bool(callback_url),
        )
        return None

    if not await _is_checkpoint_enabled(token, callback_url):
        logger.debug("[TOOL_CHECKPOINT] PRE-WRITE: feature disabled")
        return None

    api_version = await _get_checkpoint_api_version(token, callback_url)
    if not api_version:
        return None
    base_url = f"{callback_url.rstrip('/')}/suite/lcp/api"
    url = f"{base_url}/design-objects/checkpoint"
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
        "X-Appian-Api-Version": api_version,
    }
    body = {
        "objects": [{"objectType": checkpoint_type, "appianId": uuid}],
    }

    try:
        client = await _get_client()
        resp = await client.post(url, json=body, headers=headers)
        resp.raise_for_status()
        data = resp.json()
        checkpoint_uuid = data.get("uuid")
        if checkpoint_uuid:
            logger.info(
                "[TOOL_CHECKPOINT] Snapshot created: checkpoint=%s object=%s/%s",
                checkpoint_uuid[:8],
                checkpoint_type,
                uuid[:8] if len(uuid) >= 8 else uuid,
            )
        return checkpoint_uuid
    except httpx.HTTPStatusError as exc:
        logger.warning(
            "[TOOL_CHECKPOINT] Checkpoint API returned %s for %s/%s: %s",
            exc.response.status_code,
            checkpoint_type,
            uuid[:8] if len(uuid) >= 8 else uuid,
            exc.response.text[:200],
        )
        return None
    except Exception as exc:
        logger.warning(
            "[TOOL_CHECKPOINT] Checkpoint failed for %s/%s: %s",
            checkpoint_type,
            uuid[:8] if len(uuid) >= 8 else uuid,
            exc,
        )
        return None


def inject_checkpoint_uuid(result: dict, checkpoint_uuid: str | None) -> dict:
    """Add checkpoint_uuid to a tool result dict if a checkpoint was taken.

    Modifies result in-place and returns it for convenience.
    """
    if checkpoint_uuid:
        result["_checkpoint_uuid"] = checkpoint_uuid
    return result


async def checkpoint_after_write(
    object_type: str,
    uuid: str,
) -> str | None:
    """Create a post-write checkpoint for status comparison.

    Called after a tool successfully modifies an object. This captures the
    version *after* the planned modification so the rollback-details endpoint
    can accurately determine if the object was changed by someone else after
    the agent's edit (rather than always showing "modified" because the
    pre-write checkpoint has the old version).

    The pre-write checkpoint is used for actual restoration.
    The post-write checkpoint is used for status display in the dialog.

    Returns the checkpoint UUID on success, or None on failure/disabled.
    Never raises — failures are logged and swallowed.
    """
    logger.debug("[TOOL_CHECKPOINT] POST-WRITE called: object_type=%s uuid=%s", object_type, uuid)
    if uuid:
        # A create has no uuid before the write, so this is the first point it is known.
        _write_target.set((object_type, uuid))
    if not uuid:
        logger.debug("[TOOL_CHECKPOINT] POST-WRITE: no uuid provided")
        return None

    checkpoint_type = _CHECKPOINT_OBJECT_TYPES.get(object_type)
    if not checkpoint_type:
        logger.debug("[TOOL_CHECKPOINT] POST-WRITE: unsupported type %s", object_type)
        return None

    token = get_auth_token()
    callback_url = get_callback_url()
    if not token or not callback_url:
        logger.debug(
            "[TOOL_CHECKPOINT] POST-WRITE: missing auth (token=%s, callback_url=%s)",
            bool(token),
            bool(callback_url),
        )
        return None

    if not await _is_checkpoint_enabled(token, callback_url):
        logger.debug("[TOOL_CHECKPOINT] POST-WRITE: feature disabled")
        return None

    api_version = await _get_checkpoint_api_version(token, callback_url)
    if not api_version:
        return None
    base_url = f"{callback_url.rstrip('/')}/suite/lcp/api"
    url = f"{base_url}/design-objects/checkpoint"
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
        "X-Appian-Api-Version": api_version,
    }
    body = {
        "objects": [{"objectType": checkpoint_type, "appianId": uuid}],
    }

    try:
        client = await _get_client()
        resp = await client.post(url, json=body, headers=headers)
        resp.raise_for_status()
        data = resp.json()
        checkpoint_uuid = data.get("uuid")
        if checkpoint_uuid:
            logger.info(
                "[POST_WRITE_CHECKPOINT] Status snapshot created: checkpoint=%s object=%s/%s",
                checkpoint_uuid[:8],
                checkpoint_type,
                uuid[:8] if len(uuid) >= 8 else uuid,
            )
            # Fire-and-forget: release the lock without blocking the tool response.
            # We already have the UUID (the version record we need); completion only
            # releases the design-object lock. If it fails, the 24h cleanup handles it.
            asyncio.ensure_future(
                _complete_checkpoint_best_effort(client, base_url, token, checkpoint_uuid, api_version)
            )
        return checkpoint_uuid
    except Exception as exc:
        logger.warning(
            "[POST_WRITE_CHECKPOINT] Checkpoint failed for %s/%s: %s",
            checkpoint_type,
            uuid[:8] if len(uuid) >= 8 else uuid,
            exc,
        )
        return None


async def _complete_checkpoint_best_effort(
    client: httpx.AsyncClient,
    base_url: str,
    token: str,
    checkpoint_uuid: str,
    api_version: str,
) -> None:
    """Complete a checkpoint to release its lock. Best-effort, never raises."""
    try:
        await client.post(
            f"{base_url}/design-objects/checkpoint/{checkpoint_uuid}/complete",
            headers={
                "Authorization": f"Bearer {token}",
                "Content-Type": "application/json",
                "X-Appian-Api-Version": api_version,
            },
        )
    except Exception as exc:
        logger.warning(
            "[POST_WRITE_CHECKPOINT] Complete failed for checkpoint=%s: %s (lock expires in 24h)",
            checkpoint_uuid[:8],
            exc,
        )


def inject_checkpoint_uuids(result: dict, pre_write_uuid: str | None, post_write_uuid: str | None) -> dict:
    """Add both checkpoint UUIDs to a tool result dict.

    - _checkpoint_uuid: pre-write checkpoint (used for restoration)
    - _status_checkpoint_uuid: post-write checkpoint (used for status display)

    Modifies result in-place and returns it for convenience.
    """
    logger.debug(
        "[TOOL_CHECKPOINT] inject_uuids: pre=%s post=%s",
        pre_write_uuid,
        post_write_uuid,
    )
    if pre_write_uuid:
        result["_checkpoint_uuid"] = pre_write_uuid
    if post_write_uuid:
        result["_status_checkpoint_uuid"] = post_write_uuid

    # Every versioned design object write returns through here, carrying both version ids.
    _spawn_version_record(result)
    return result


def _spawn_version_record(result: dict) -> None:
    """Record the version pair on the running task, without blocking the tool result."""
    try:
        from shared_build_tasks.version_recorder import record_version_pair

        asyncio.get_running_loop()
    except (ImportError, RuntimeError):
        logger.warning(
            "[TASK_VERSIONS] cannot spawn recorder (no loop or import failed)",
            exc_info=True,
        )
        return

    target = get_write_target()
    object_type, object_uuid = target if target else ("", None)

    async def _run() -> None:
        try:
            await record_version_pair(result, object_type, object_uuid)
        except Exception:
            logger.warning("[TASK_VERSIONS] recording failed", exc_info=True)

    # create_task copies the context, so the recorder still sees the per-request vars.
    asyncio.create_task(_run())
