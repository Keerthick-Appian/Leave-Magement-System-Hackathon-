"""MCP server implementation for LCP API."""

import logging

import httpx
from fastmcp import FastMCP
from lcp_client.client import AuthenticatedClient as LCPAuthenticatedClient
from lcp_api_plugin_client.client import Client as LCPPluginClient

from .config import LCPConfig
from .dynamic_client import DynamicLcpClient, DynamicPluginClient
from .tool_profiles import apply_tool_profile
from .tools import (
    ai_agents,
    ai_skills,
    applications,
    connected_systems,
    constants,
    custom_data_types,
    data_sources,
    data_stores,
    decisions,
    diagnostics,
    documents,
    expression_rules,
    folders,
    groups,
    integrations,
    interfaces,
    objects,
    packages,
    portals,
    process_history,
    process_models,
    record_data,
    record_types,
    releases,
    robotic_tasks,
    session,
    sites,
    task_reports,
    tasks,
    tempo_reports,
    test_rule,
    translation_sets,
    users,
    validation,
    web_apis,
)

logger = logging.getLogger(__name__)

# Domains using plugin client (Basic Auth)
_PLUGIN_CLIENT_DOMAINS = [
    applications,
    connected_systems,
    constants,
    custom_data_types,
    data_sources,
    data_stores,
    decisions,
    diagnostics,
    documents,
    expression_rules,
    folders,
    groups,
    integrations,
    interfaces,
    packages,
    portals,
    process_history,
    process_models,
    record_data,
    record_types,
    releases,
    sites,
    task_reports,
    tasks,
    tempo_reports,
    test_rule,
    translation_sets,
    users,
    validation,
    web_apis,
]


def create_lcp_mcp_server(config: LCPConfig, *, enforce_generate_interface_sail: bool = True) -> FastMCP:
    """Create Appian DevMCP server with explicit tools over generated SDK.

    ``enforce_generate_interface_sail`` (default True, external server) makes
    createInterface/updateInterface reject an inline SAIL ``expression`` in pipeline
    mode so the agent must go through generate_interface_sail. The internal
    (sub-agent) server passes False so sail-mcp's own pipeline can still save.
    """
    logger.info("Initializing Appian DevMCP Server")
    logger.info(f"Base URL: {config.base_url}")
    logger.info(f"Auth: {config.auth_method}")
    # Read up front so an unknown profile fails before any client or browser session is
    # built, rather than after the expensive half of startup has already happened.
    tool_profile = config.tool_profile
    logger.info(f"Tool profile: {tool_profile}")
    if config.username:
        logger.info(f"Username: {config.username}")

    # Plugin client auth: Basic (default) or browser-captured SSO session cookie.
    # Browser mode targets SSO-only sites that don't accept Basic — the servlet
    # endpoint accepts a session cookie, so we replay one captured via the browser.
    if config.auth_method == "browser":
        from .browser_auth import BrowserSessionAuth

        plugin_auth = BrowserSessionAuth(
            base_url=config.lcp_url,
            signin_path=config.signin_path,
            cookie_path=config.cookie_path or None,
            browser_profile_path=config.browser_profile_path or None,
            auth_landing_path=config.auth_landing_path or None,
            username=config.username or None,
            channel=config.browser_channel or None,
        )
    else:
        username = config.username
        password = config.password
        plugin_auth = (
            httpx.BasicAuth(username, password) if username and password else None
        )

    plugin_httpx_args = {"auth": plugin_auth} if plugin_auth else {}

    plugin_client = DynamicPluginClient(
        LCPPluginClient(
            base_url=config.base_url,
            timeout=httpx.Timeout(60.0),
            httpx_args=plugin_httpx_args,
        )
    )

    # LCP client — per-request JWT from tool_auth is used at call time
    lcp_client = DynamicLcpClient(
        LCPAuthenticatedClient(
            base_url=config.lcp_base_url,
            token="per-request",
            timeout=httpx.Timeout(60.0),
        )
    )

    mcp = FastMCP("Appian-DevMCP-Server")

    from .middleware import ConfigValidationMiddleware, ToolLoggingMiddleware
    from .version_gate import VersionGateMiddleware

    mcp.add_middleware(ConfigValidationMiddleware(error_message=config.config_error))
    mcp.add_middleware(ToolLoggingMiddleware())
    # After logging, so a refused call is still logged and counted.
    mcp.add_middleware(VersionGateMiddleware(plugin_client))

    # Register plugin client domains
    for domain in _PLUGIN_CLIENT_DOMAINS:
        if domain is interfaces:
            # Only the external server enforces the inline-SAIL guard; the internal
            # (sub-agent) server must let sail-mcp's pipeline save expressions.
            domain.register_tools(
                mcp,
                plugin_client,
                enforce_generate_interface_sail=enforce_generate_interface_sail,
            )
        else:
            domain.register_tools(mcp, plugin_client)

    # Robotic tasks uses both the LCP client and the plugin client
    robotic_tasks.register_tools(mcp, lcp_client, plugin_client)

    # Objects uses the plugin client + the LCP client (for AI Skills)
    objects.register_tools(mcp, plugin_client, lcp_client=lcp_client)

    # AI agents uses both the LCP client and the plugin client
    ai_agents.register_tools(mcp, lcp_client, plugin_client)

    # AI skills uses both the LCP client and the plugin client (app-scoped listing)
    ai_skills.register_tools(mcp, lcp_client, plugin_client)

    # Session management (logout) operates on local cookie files, so it takes config
    session.register_tools(mcp, config)

    # Last, so it applies to everything registered above: hide the tools the active
    # profile does not name. The 'local' profile drops the ones DevMCP Local owns, so an
    # agent with both servers has one way to edit an object rather than two.
    apply_tool_profile(mcp, tool_profile)


    logger.info("Appian DevMCP Server initialization complete")
    return mcp


def create_lcp_internal_server(config: LCPConfig) -> FastMCP:
    """Create internal Appian DevMCP server with all tools including sub-agent-only ones.

    The inline-SAIL guard is OFF here: this mount is sub-agent-only and is what
    sail-mcp's own generation pipeline uses (via lcp_client() → /internal/sse) to
    persist SAIL through updateInterface(expression). Enforcing the guard here
    would reject the pipeline's legitimate saves; the external server keeps it on.
    """
    mcp = create_lcp_mcp_server(config, enforce_generate_interface_sail=False)

    logger.info("LCP Internal MCP Server initialization complete")
    return mcp
