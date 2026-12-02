"""Applications domain MCP tools."""

from typing import Annotated

from fastmcp.exceptions import ToolError
from lcp_api_plugin_client.api.applications import (
    add_objects_to_application,
    create_application,
    delete_application,
    get_application,
    remove_objects_from_application,
    search_applications,
    update_application,
)
from lcp_api_plugin_client.models.create_application_request import (
    CreateApplicationRequest,
)
from lcp_api_plugin_client.models.add_objects_to_application_request import (
    AddObjectsToApplicationRequest,
)
from lcp_api_plugin_client.models.remove_objects_from_application_request import (
    RemoveObjectsFromApplicationRequest,
)
from lcp_api_plugin_client.models.update_application_request import (
    UpdateApplicationRequest,
)
from lcp_api_plugin_client.types import UNSET
from mcp.types import ToolAnnotations
from pydantic import BeforeValidator, Field

from . import (
    _coerce_json_str_to_list,
    _safe_to_dict,
    tool_error,
    unwrap_response,
)


def register_tools(mcp, client):
    @mcp.tool(
        meta={"object_type": "Application", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="List Applications",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def listApplications(
        query: str | None = None,
        limit: int = 50,
        offset: int = 0,
    ) -> dict:
        """List Appian applications with optional filtering."""
        try:
            resp = await search_applications.asyncio_detailed(
                client=client,
                query=query or UNSET,
                limit=limit,
                offset=offset,
            )
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Application", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="Get Application",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def getApplication(appUuid: str) -> dict:
        """Get a single Appian application by UUID, including default object UUIDs (administrator and user security groups)."""
        try:
            resp = await get_application.asyncio_detailed(app_uuid=appUuid, client=client)
            result = _safe_to_dict(unwrap_response(resp))
            return result
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Application", "action_type": "CREATE"},
        annotations=ToolAnnotations(
            title="Create Application",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def createApplication(
        name: str,
        prefix: Annotated[
            str | None,
            Field(
                description='Application prefix for object naming conventions (e.g. "CUST"). Auto-generated from the name if not provided.'
            ),
        ] = None,
        description: str | None = None,
    ) -> dict:
        """Create a new Appian application. The API automatically generates default objects (groups, folders, etc.) and associates them with the application."""
        try:
            body = CreateApplicationRequest(name=name, prefix=prefix or UNSET, description=description or UNSET)
            resp = await create_application.asyncio_detailed(client=client, body=body)
            result = _safe_to_dict(unwrap_response(resp))
            # API may return 200 with error in body
            if "Duplicate" in str(result.get("error", "")):
                raise ToolError(result["error"])
            return result
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Application", "action_type": "UPDATE"},
        annotations=ToolAnnotations(
            title="Add Objects to Application",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def addObjectsToApplication(
        appUuid: str,
        objectUuids: Annotated[
            list[str],
            BeforeValidator(_coerce_json_str_to_list),
        ],
    ) -> dict:
        """Add existing design objects to an Appian application by UUID. For a custom data type, pass its qualified name instead of a UUID."""
        try:
            body = AddObjectsToApplicationRequest(object_uuids=objectUuids)
            resp = await add_objects_to_application.asyncio_detailed(app_uuid=appUuid, client=client, body=body)
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Application", "action_type": "UPDATE"},
        annotations=ToolAnnotations(
            title="Remove Objects from Application",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def removeObjectsFromApplication(
        appUuid: str,
        objectUuids: Annotated[
            list[str],
            BeforeValidator(_coerce_json_str_to_list),
        ],
    ) -> dict:
        """Remove design objects from an Appian application by UUID. The objects are only unassociated from the application, not deleted. To MOVE an object between applications, remove it from the source application and add it to the target with addObjectsToApplication."""
        try:
            body = RemoveObjectsFromApplicationRequest(object_uuids=objectUuids)
            resp = await remove_objects_from_application.asyncio_detailed(app_uuid=appUuid, client=client, body=body)
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Application", "action_type": "UPDATE"},
        annotations=ToolAnnotations(
            title="Update Application",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def updateApplication(
        appUuid: str,
        name: str | None = None,
        description: str | None = None,
        prefix: Annotated[
            str | None,
            Field(
                description='New application prefix for object naming conventions (e.g. "BDC"). Does NOT automatically rename existing objects that use the old prefix.'
            ),
        ] = None,
    ) -> dict:
        """Update an existing Appian application's metadata. Only provided fields are changed, and the objects associated with the application are left untouched. Returns the application's metadata as stored; unlike getApplication it does not include defaultObjects. Note: changing the prefix does NOT automatically rename objects using the old prefix — those must be renamed individually. A 409 means another writer holds the application's lock and nothing was saved: retry."""
        try:
            body = UpdateApplicationRequest(
                name=name or UNSET,
                description=description or UNSET,
                prefix=prefix or UNSET,
            )
            resp = await update_application.asyncio_detailed(app_uuid=appUuid, client=client, body=body)
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Application", "action_type": "DELETE"},
        annotations=ToolAnnotations(
            title="Delete Application",
            readOnlyHint=False,
            destructiveHint=True,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def deleteApplication(appUuid: str) -> str:
        """Permanently delete an Appian application. This removes the application container only — all design objects (records, interfaces, process models, etc.) that were part of the application are preserved and become unassociated."""
        try:
            resp = await delete_application.asyncio_detailed(app_uuid=appUuid, client=client)
            unwrap_response(resp)
            return "Deleted successfully"
        except Exception as e:
            raise tool_error(e) from e
