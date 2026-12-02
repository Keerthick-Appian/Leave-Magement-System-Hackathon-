"""Releases domain MCP tools."""

from typing import Annotated

from lcp_api_plugin_client.api.releases import (
    create_release,
    delete_release,
    get_release,
    list_releases,
    update_release,
)
from lcp_api_plugin_client.models.create_release_request import CreateReleaseRequest
from lcp_api_plugin_client.models.update_release_request import UpdateReleaseRequest
from lcp_api_plugin_client.types import UNSET
from mcp.types import ToolAnnotations
from pydantic import Field

from . import _safe_to_dict, tool_error, unwrap_response


def register_tools(mcp, client):
    @mcp.tool(
        meta={"object_type": "Release", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="List Releases",
            readOnlyHint=True,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def listReleases(
        isActive: Annotated[
            bool | None,
            Field(description="Filter by active/inactive status. Omit for both."),
        ] = None,
        limit: int = 50,
        offset: int = 0,
    ) -> dict:
        """List Appian releases with optional active/inactive filter.

        Per-release fields mirror the public Release Details REST API,
        including name, description, isActive, targetReleaseDate,
        numberOfPackages, and timestamps.
        """
        try:
            resp = await list_releases.asyncio_detailed(
                client=client,
                is_active=isActive if isActive is not None else UNSET,
                limit=limit,
                offset=offset,
            )
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Release", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="Get Release",
            readOnlyHint=True,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def getRelease(uuid: str) -> dict:
        """Get a single Appian release by UUID, including package count."""
        try:
            resp = await get_release.asyncio_detailed(uuid=uuid, client=client)
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Release", "action_type": "CREATE"},
        annotations=ToolAnnotations(
            title="Create Release",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def createRelease(
        name: str,
        description: str | None = None,
        isActive: Annotated[
            bool | None,
            Field(description="Whether the release is active. Defaults to true."),
        ] = None,
        targetReleaseDate: Annotated[
            str | None,
            Field(description="Target release date (YYYY-MM-DD)."),
        ] = None,
    ) -> dict:
        """Create a new Appian release."""
        try:
            body = CreateReleaseRequest(
                name=name,
                description=description if description is not None else UNSET,
                is_active=isActive if isActive is not None else UNSET,
                target_release_date=targetReleaseDate if targetReleaseDate is not None else UNSET,
            )
            resp = await create_release.asyncio_detailed(client=client, body=body)
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Release", "action_type": "UPDATE"},
        annotations=ToolAnnotations(
            title="Update Release",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def updateRelease(
        uuid: str,
        name: str | None = None,
        description: str | None = None,
        isActive: Annotated[
            bool | None,
            Field(description="Whether the release is active."),
        ] = None,
        targetReleaseDate: Annotated[
            str | None,
            Field(description="Target release date (YYYY-MM-DD). Empty string to clear."),
        ] = None,
    ) -> dict:
        """Update an existing Appian release. Only provided fields are changed."""
        try:
            body = UpdateReleaseRequest(
                name=name or UNSET,
                description=description if description is not None else UNSET,
                is_active=isActive if isActive is not None else UNSET,
                target_release_date=targetReleaseDate if targetReleaseDate is not None else UNSET,
            )
            resp = await update_release.asyncio_detailed(uuid=uuid, client=client, body=body)
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Release", "action_type": "DELETE"},
        annotations=ToolAnnotations(
            title="Delete Release",
            readOnlyHint=False,
            destructiveHint=True,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def deleteRelease(uuid: str) -> dict:
        """Delete an Appian release."""
        try:
            resp = await delete_release.asyncio_detailed(uuid=uuid, client=client)
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e
