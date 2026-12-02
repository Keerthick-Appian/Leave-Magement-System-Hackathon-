"""AI Agents domain MCP tools."""

from typing import Annotated

from lcp_api_plugin_client.api.applications import list_application_agents
from lcp_api_plugin_client.types import UNSET as PLUGIN_UNSET
from lcp_client.api.design_objects_agents import (
    get_agent,
)
from lcp_client.types import UNSET
from mcp.types import ToolAnnotations
from pydantic import Field

from . import _safe_to_dict, tool_error, unwrap_response
from .ai_skills import _unwrap_lcp_response

# Temporary: "beta" is a deprecated server-side alias for "unreleased", and the
# only value that needs no knowledge of the target site's carried versions. See
# the note on ai_skills._API_VERSION for why, and what replaces it.
_API_VERSION = "beta"


def register_tools(mcp, client, plugin_client):
    @mcp.tool(
        meta={"object_type": "AI Agent", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="List AI Agents",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def listAgents(
        appUuid: Annotated[
            str,
            Field(
                description="Application UUID to scope the agent list to. Required: the "
                "environment-wide agent list is served only by the native LCP API, which "
                "Dev MCP cannot authenticate to, so a scope is always needed."
            ),
        ],
        name: str | None = None,
        limit: int = 50,
        offset: int = 0,
    ) -> dict:
        """List Appian AI agents in an application, with optional name filtering."""
        try:
            resp = await list_application_agents.asyncio_detailed(
                app_uuid=appUuid,
                query=name or PLUGIN_UNSET,
                limit=limit,
                offset=offset,
                client=plugin_client,
            )
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "AI Agent", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="Get AI Agent",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def getAgent(
        uuid: str,
        expand: Annotated[
            str | None,
            Field(description="Comma-separated sub-resources to expand: variables, tools, testCases"),
        ] = None,
    ) -> dict:
        """Get a single Appian AI agent by UUID."""
        try:
            resp = await get_agent.asyncio_detailed(
                uuid=uuid,
                client=client,
                expand=expand or UNSET,
                x_appian_api_version=_API_VERSION,
            )
            return _safe_to_dict(_unwrap_lcp_response(resp))
        except Exception as e:
            raise tool_error(e) from e
