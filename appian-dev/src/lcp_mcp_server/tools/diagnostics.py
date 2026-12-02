"""Diagnostics domain MCP tools — version and provenance of both DevMCP halves.

DevMCP ships as two independently-installed pieces: a plugin JAR loaded into Appian, and
this MCP server downloaded to a developer's machine. They can drift — the usual causes of
a puzzling bug report are an old plugin, an old MCP server, or the two from different
builds. This tool reads both halves' provenance and says plainly what to do about it, so
an agent can check before spending a debugging session on an already-fixed bug.
"""

import logging
from http import HTTPStatus
from urllib.parse import urlsplit

import httpx
from fastmcp.exceptions import ToolError
from lcp_api_plugin_client.api.diagnostics import get_plugin_meta
from lcp_api_plugin_client.models.app_market_status_status import AppMarketStatusStatus
from lcp_api_plugin_client.models.plugin_meta import PluginMeta
from lcp_api_plugin_client.types import Unset

from ..build_info import mcp_build_info, mcp_src_sha
from ..tool_profiles import FULL, LOCAL_MODE_TOOLS, local_mode_summary, resolve_profile
from . import _safe_to_dict, tool_error
from mcp.types import ToolAnnotations


logger = logging.getLogger(__name__)

# Where the plugin serves its embedded MCP bundle. A fixed path registered by the plugin
# descriptor, not an API route, so it isn't in the OpenAPI spec and isn't in the generated
# client — keep it in step with the url-pattern in overlay.gradle. The plugin registers two
# aliases for the same servlet; use the dev-mcp-bundle one — it's what the downloads page
# links and the current name. The older lcp-mcp-bundle path still works but is legacy.
BUNDLE_PATH = "/suite/plugins/servlet/stateless/dev-mcp-bundle"


def register_tools(mcp, client):
    @mcp.tool(
        meta={"object_type": "Diagnostics", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="Get DevMCP Version Info",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def getDevMcpVersionInfo() -> dict:
        """Report DevMCP plugin and MCP server versions, and whether either needs updating.

        Fetches the plugin's /meta endpoint and compares it against this MCP server's own
        build stamp. Use this when a DevMCP tool misbehaves, when a fix is expected but not
        taking effect, or before filing a bug — it distinguishes a real bug from running
        stale code. Returns the two halves' versions, the active tool profile, and a list
        of recommended actions.
        """
        try:
            plugin, plugin_error = await _fetch_plugin_meta(client)
            mcp_info = mcp_build_info()
            return {
                "plugin": _safe_to_dict(plugin) if plugin is not None else {"available": False, "detail": plugin_error},
                "mcpServer": mcp_info,
                "toolProfile": _tool_profile_report(),
                "recommendations": _recommendations(
                    plugin, plugin_error, mcp_info, _bundle_url(client)
                ),
            }
        except ToolError:
            raise
        except Exception as e:
            raise tool_error(e) from e


def _tool_profile_report() -> dict:
    """Name the tool surface this server is exposing, and say what is missing from it.

    Reported because "that tool does not exist" is otherwise indistinguishable from an
    old server or a broken install — the three diagnoses this tool exists to separate.
    An agent that finds no updateInterface needs to be told the tool was hidden on
    purpose and where the capability went, not left to conclude it is unsupported.
    """
    profile = resolve_profile()
    if profile == FULL:
        return {"profile": profile, "toolsExposed": "all"}
    return {
        "profile": profile,
        "toolsExposed": len(LOCAL_MODE_TOOLS),
        "detail": (
            "Object create/read/update tools are hidden in this profile: DevMCP Local "
            "owns them. Download the application to YAML and edit the files, then save "
            "them back (download_project / new_object / save_project). What remains here "
            "is what DevMCP Local cannot do: " + local_mode_summary() + ". "
            "Running an object's cases is `appian-dev test`, runtime rows and group "
            "membership are `push_data`, and deleting anything is removing its file and "
            "saving. Set LCP_TOOL_PROFILE=full to expose everything."
        ),
    }


async def _fetch_plugin_meta(client) -> tuple[PluginMeta | None, str | None]:
    """GET /meta via the generated client, returning the parsed model or a reason string.

    Errors come back as a value rather than an exception: a diagnostic whose job is to
    report on a possibly-broken install must still answer when the plugin is unreachable —
    "I could not reach it" is the finding, not a failure.
    """
    meta, error, _status = await fetch_plugin_meta_with_status(client)
    return meta, error


async def fetch_plugin_meta_with_status(client) -> tuple[PluginMeta | None, str | None, int | None]:
    """As ``_fetch_plugin_meta``, plus the HTTP status, or None if no response arrived.

    The version gate needs the status the reason string was written from: a 404 means a
    plugin too old to identify itself, which it refuses over, while an unreachable site or
    a 401 means nothing about versions, and the tool call should fail with its own error.
    """
    # Send the request, then interpret the status before touching the body. The generated
    # asyncio_detailed does both at once, but it calls from_dict(response.json()) on every
    # status the spec declares — so a 401 carrying a login page instead of JSON would raise
    # a parse error and hide the status. Deciding on the status first keeps "not authorized"
    # distinguishable from "that wasn't the plugin answering", which is the whole point of
    # this tool.
    #
    # _get_kwargs is private to the generated module, and openapi-python-client is run
    # unpinned via uvx, so an upgrade could rename it. That surfaces as an ImportError or a
    # TypeError here rather than a wrong answer, and test_diagnostics_version_info asserts
    # the request still goes to GET /meta — keep that test as the tripwire. It is used
    # anyway so the method and URL stay owned by the spec instead of restated here.
    try:
        response = await client.get_async_httpx_client().request(**get_plugin_meta._get_kwargs())
    except httpx.HTTPError as e:
        logger.debug("Could not fetch plugin /meta: %s", e)
        return None, f"Could not reach the Appian plugin: {e}", None

    status = response.status_code.value if isinstance(response.status_code, HTTPStatus) else int(response.status_code)

    if status == 404:
        return None, (
            "The plugin's /meta endpoint returned 404. The DevMCP plugin is either not "
            "installed, disabled, or too old to report its version."
        ), status
    if status in (401, 403):
        return None, (
            f"Not authorized to read the plugin's /meta endpoint (HTTP {status}). Check "
            "the configured DevMCP credentials."
        ), status
    if status >= 400:
        return None, f"Plugin /meta returned HTTP {status}.", status

    try:
        parsed = PluginMeta.from_dict(response.json())
    except (ValueError, TypeError, KeyError) as e:
        # A 200 whose body isn't the plugin's metadata means something else answered —
        # typically a login page or proxy intercepting the request.
        logger.debug("Plugin /meta returned an unparseable body: %s", e)
        return None, (
            "Plugin /meta did not return the expected metadata. The request may have been "
            "intercepted by a login page or proxy rather than reaching the plugin."
        ), status
    return parsed, None, status


def _bundle_url(client) -> str:
    """Absolute URL of the MCP bundle this plugin serves, or the bare path if unresolvable.

    Derived from the client's own base URL rather than configuration, so it names the site
    actually being talked to — which is the one whose plugin the recommendations are about.
    """
    try:
        base = str(client.get_async_httpx_client().build_request("get", "/").url)
        origin = urlsplit(base)
        if origin.scheme and origin.netloc:
            return f"{origin.scheme}://{origin.netloc}{BUNDLE_PATH}"
    except Exception as e:  # noqa: BLE001 - a URL is a convenience, never worth failing over
        logger.debug("Could not derive the MCP bundle URL: %s", e)
    return BUNDLE_PATH


def _value(field):
    """Normalize an optional model field to a plain value or None.

    Generated models use UNSET for absent fields; treating UNSET as None keeps the checks
    below about presence rather than about the SDK's sentinel type.
    """
    return None if isinstance(field, Unset) else field


def _recommendations(
    plugin: PluginMeta | None,
    plugin_error: str | None,
    mcp_info: dict,
    bundle_url: str = BUNDLE_PATH,
) -> list[str]:
    """Turn the two version reports into concrete actions, most important first.

    Informational notes are tracked separately from actions so that a purely informational
    note (a branch build, say) doesn't suppress the "both halves are fine" all-clear — the
    all-clear is the useful signal when someone is deciding whether to keep debugging.
    """
    actions: list[str] = []
    notes: list[str] = []

    if plugin is None:
        detail = (plugin_error or "No detail available.").rstrip()
        if not detail.endswith("."):
            detail += "."
        return [
            f"Could not determine the plugin version. {detail} Resolve this first: "
            "without it, neither half's version can be trusted."
        ]

    # 1. Is the plugin itself out of date on the App Market?
    app_market = _value(plugin.app_market)
    status = _value(app_market.status) if app_market is not None else None
    latest = _value(app_market.latest_version) if app_market is not None else None
    installed = _value(plugin.version)

    if status == AppMarketStatusStatus.UPDATE_AVAILABLE:
        actions.append(
            f"Update the DevMCP plugin: version {latest} is available on the Appian App "
            f"Market, but {installed} is installed. Upgrade it in the Appian Admin "
            f"Console (Plug-ins), then re-download the MCP server from {bundle_url} — the "
            "new plugin ships a matching bundle."
        )
    elif status == AppMarketStatusStatus.UPDATE_REQUIRES_NEWER_APPIAN:
        actions.append(
            f"A newer DevMCP plugin ({latest}) exists but requires a newer Appian version "
            f"than this site runs, so it cannot be installed here. Installed: {installed}."
        )
    elif status == AppMarketStatusStatus.AHEAD_OF_APP_MARKET:
        # Informational, not an action: being ahead of the listing is the normal state for
        # a dev build and there is nothing to update.
        notes.append(
            f"The installed plugin ({installed}) is newer than the App Market's published "
            f"version ({latest}) — expected for a development or pre-release build."
        )
    elif status == AppMarketStatusStatus.UNKNOWN:
        detail = _value(app_market.detail) or "no detail given"
        actions.append(
            f"Could not check the App Market for a newer plugin: {detail}. "
            "Verify the plugin version manually if a fix seems to be missing."
        )

    # 2. Did the two halves come from the same build?
    plugin_mcp_sha = _value(plugin.mcp_src_sha)
    local_mcp_sha = mcp_src_sha()
    if not mcp_info.get("available"):
        actions.append(
            "This MCP server has no build stamp, so it cannot be compared against the "
            "plugin. That is expected when running from a source checkout; if this is a "
            f"normal install, re-download the MCP server bundle from {bundle_url}."
        )
    elif not plugin_mcp_sha or plugin_mcp_sha == "unknown":
        actions.append(
            "The plugin does not report an MCP bundle version, so drift cannot be "
            "detected. The plugin predates this check — update the plugin to compare."
        )
    elif plugin_mcp_sha != local_mcp_sha:
        actions.append(
            "Update the MCP server: it is out of sync with the plugin (plugin bundle "
            f"{plugin_mcp_sha}, local {local_mcp_sha}). Re-download the bundle from "
            f"{bundle_url} and reinstall it, so both halves come from the same build."
        )

    # 3. Flag a branch build — worth knowing before trusting behavior as mainline. The
    # plugin only reports this field for a non-mainline build, so its presence is the signal.
    branch = _value(plugin.composer_branch)
    if branch:
        notes.append(
            f"This plugin was built from branch '{branch}', not the mainline. Its behavior "
            "may not match released DevMCP, which matters when reporting a bug."
        )

    if not actions:
        actions.append(
            "No action needed: both halves are up to date and came from the same build. If "
            "something is still wrong, it is not a version-drift problem."
        )
    return actions + notes
