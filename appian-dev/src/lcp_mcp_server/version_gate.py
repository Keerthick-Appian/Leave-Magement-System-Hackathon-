"""Refuse every tool call while this MCP server and the site's plugin come from different builds.

The two halves of DevMCP are installed separately and have to match: the MCP server's
generated client is built from the same spec as the plugin it talks to, and a plugin from
another build answers in shapes that client misreads. That surfaces far from its cause —
an old plugin's ``"createdAt": null`` reached ``listApplications`` as "fromisoformat:
argument must be str" — and each such report costs a debugging session to trace back to
a version skew. ``getDevMcpVersionInfo`` already detects the skew, but only when an agent
thinks to call it. This middleware applies the same comparison before every call.

The comparison is the one the diagnostic makes: the plugin's ``/meta`` reports the
``mcp_src_sha`` of the bundle built alongside it, and this server's BUILD-INFO.txt carries
its own. Equal means same build; anything else is refused, including a plugin too old to
report one at all.

What it deliberately does not refuse over:

- **No local build stamp.** A source checkout has no BUILD-INFO.txt and is a legitimate
  developer setup; there is nothing to compare.
- **A /meta it could not read** for a reason unrelated to versions — unreachable site,
  401, a login page. The tool call is let through to fail with its own, more specific
  error, and nothing is cached, so the next call checks again.
- **The tools that diagnose or repair the install**: ``getDevMcpVersionInfo`` (which
  reports the skew in full) and ``logout`` (which fixes a stale session, and touches no
  plugin API).

A match is cached per site for ``ttl`` seconds, because the plugin client resolves its site
per request and one server can front several. A mismatch is never cached, so upgrading
either half takes effect on the next call. A plugin redeployed under a running server is
therefore caught at the first call after its site's cached match expires: up to ``ttl``
late. A failed call does not re-check, because most failures have nothing to do with
versions and each re-check is a plugin round-trip; if in-flight plugin upgrades turn out
to matter in the field, shorten the ttl.
"""

import logging
import time
from urllib.parse import urlsplit

import mcp.types as mt
from fastmcp.exceptions import ToolError
from fastmcp.server.middleware import CallNext, Middleware, MiddlewareContext

from .build_info import mcp_build_info, mcp_src_sha
from .tools.diagnostics import _bundle_url, _value, fetch_plugin_meta_with_status

logger = logging.getLogger(__name__)

# Tools that must keep working while the halves disagree — see the module docstring.
EXEMPT_TOOLS = frozenset({"getDevMcpVersionInfo", "logout"})

DEFAULT_TTL_SECONDS = 300.0


class VersionGateMiddleware(Middleware):
    def __init__(self, client, *, ttl: float = DEFAULT_TTL_SECONDS, clock=time.monotonic):
        super().__init__()
        self._client = client
        self._ttl = ttl
        self._clock = clock
        # site origin -> monotonic time its build was last confirmed to match ours
        self._matched_at: dict[str, float] = {}

    async def on_call_tool(
        self, context: MiddlewareContext[mt.CallToolRequestParams], call_next: CallNext
    ):
        if context.message.name in EXEMPT_TOOLS or not mcp_src_sha():
            return await call_next(context)

        site = self._site()
        if site is None:
            return await call_next(context)

        if not self._recently_matched(site):
            refusal = await self._check(site)
            if refusal:
                raise ToolError(refusal)

        return await call_next(context)

    def _site(self) -> str | None:
        """The origin this request's plugin calls go to, or None if it cannot be resolved.

        Unresolvable is left for the tool call to report — ``LCP_REQUIRE_CALLBACK_URL``
        without a callback URL, say, already has an error of its own.
        """
        try:
            url = self._client.get_async_httpx_client().build_request("get", "/").url
        except Exception as e:  # noqa: BLE001 - the call itself will say what is wrong
            logger.debug("Version gate could not resolve the plugin site: %s", e)
            return None
        parts = urlsplit(str(url))
        return f"{parts.scheme}://{parts.netloc}" if parts.netloc else None

    def _recently_matched(self, site: str) -> bool:
        at = self._matched_at.get(site)
        return at is not None and self._clock() - at < self._ttl

    async def _check(self, site: str) -> str | None:
        """Compare builds against ``site``'s plugin; return a refusal, or None to proceed."""
        plugin, error, status = await fetch_plugin_meta_with_status(self._client)
        local = mcp_src_sha()
        bundle_url = _bundle_url(self._client)

        if plugin is None:
            if status == 404:
                return _refusal_plugin_unversioned(site, local, bundle_url, error)
            # Not a version finding; let the tool call report the real problem.
            return None

        plugin_sha = _value(plugin.mcp_src_sha)
        if not plugin_sha or plugin_sha == "unknown":
            return _refusal_plugin_unversioned(site, local, bundle_url, None)
        if plugin_sha != local:
            return _refusal_mismatch(site, plugin, plugin_sha, local, bundle_url)

        self._matched_at[site] = self._clock()
        return None


_FOOTER = (
    "Mismatched halves misread each other's responses in ways that look like DevMCP "
    "bugs, so every tool is refused until they match; getDevMcpVersionInfo still works "
    "and reports both halves in full."
)


def _refusal_mismatch(site, plugin, plugin_sha, local, bundle_url) -> str:
    plugin_built = _value(plugin.build_timestamp) or "unknown"
    local_built = mcp_build_info().get("build_timestamp", "unknown")
    return (
        f"Refused: this MCP server and the DevMCP plugin on {site} come from different "
        f"builds. The plugin (version {_value(plugin.version) or 'unknown'}, built "
        f"{plugin_built}) expects MCP bundle {plugin_sha}; this server is bundle {local}, "
        f"built {local_built}.\n\n"
        "To fix: install the MCP server bundle this plugin serves, from "
        f"{bundle_url} — it always matches the installed plugin. If the plugin is the "
        "older half, upgrade the plugin first, then download its bundle.\n\n" + _FOOTER
    )


def _refusal_plugin_unversioned(site, local, bundle_url, error) -> str:
    detail = f" ({error})" if error else ""
    return (
        f"Refused: the DevMCP plugin on {site} does not report which MCP bundle it was "
        f"built with{detail}, so this MCP server (bundle {local}) cannot confirm the two "
        "match. That means a plugin older than this server, or one not built by the "
        "plugin factory.\n\n"
        "To fix: upgrade the DevMCP plugin on the site, then install the MCP server "
        f"bundle it serves from {bundle_url}.\n\n" + _FOOTER
    )
