"""Packages domain MCP tools."""

from typing import Annotated

from lcp_api_plugin_client.api.packages import (
    add_db_script_to_package,
    add_objects_to_package,
    create_package,
    delete_package,
    get_package,
    list_package_db_scripts,
    list_packages,
    remove_db_script_from_package,
    remove_objects_from_package,
    reorder_package_db_scripts,
    update_package,
)
from lcp_api_plugin_client.models.add_db_script_request import AddDbScriptRequest
from lcp_api_plugin_client.models.create_package_request import CreatePackageRequest
from lcp_api_plugin_client.models.package_object_ref import PackageObjectRef
from lcp_api_plugin_client.models.package_objects_request import PackageObjectsRequest
from lcp_api_plugin_client.models.reorder_db_scripts_request import ReorderDbScriptsRequest
from lcp_api_plugin_client.models.update_package_request import UpdatePackageRequest
from lcp_api_plugin_client.types import UNSET
from mcp.types import ToolAnnotations
from pydantic import BeforeValidator, Field

from . import _coerce_json_str_to_list, _safe_to_dict, tool_error, unwrap_response
from .models import PackageObjectReference

# A typed list that still tolerates a JSON string. The model gives agents a real schema for
# each entry (which bare list[dict] does not), and the BeforeValidator keeps the coercion
# that protected-patterns.md requires of every agent-facing list parameter: MCP clients
# sometimes deliver list arguments already serialised.
PackageObjectRefList = Annotated[list[PackageObjectReference], BeforeValidator(_coerce_json_str_to_list)]


def _to_sdk_refs(objects: list[PackageObjectReference]) -> list[PackageObjectRef]:
    """Map the tool's object references onto the SDK's model."""
    return [PackageObjectRef(uuid=obj.uuid, type_=obj.type) for obj in objects]


def register_tools(mcp, client):
    @mcp.tool(
        meta={"object_type": "Package", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="List Packages",
            readOnlyHint=True,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def listPackages(
        appUuid: Annotated[
            str,
            Field(description="Application UUID to list packages for (see listApplications)."),
        ],
        limit: int = 50,
        offset: int = 0,
    ) -> dict:
        """List all packages in an Appian application, most recently modified first.

        Per-package fields mirror the public Application Package Details REST API,
        including ticketLink, objectCount, databaseScriptCount, pluginCount,
        hasCustomizationFile, datasourceUuid, releaseName, releaseUuid, and ISO-8601
        createdTimestamp/lastModifiedTimestamp.
        """
        try:
            resp = await list_packages.asyncio_detailed(client=client, app_uuid=appUuid, limit=limit, offset=offset)
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Package", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="Get Package",
            readOnlyHint=True,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def getPackage(uuid: str) -> dict:
        """Get a single package by UUID, including its objects.

        Object entries carry the stored type QName plus a resolved name and description.
        Groups are not name-resolved here — call getGroup for those.
        """
        try:
            resp = await get_package.asyncio_detailed(uuid=uuid, client=client)
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Package", "action_type": "CREATE"},
        annotations=ToolAnnotations(
            title="Create Package",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def createPackage(
        name: str,
        appUuid: Annotated[
            str,
            Field(description="Application UUID to create the package in (see listApplications)."),
        ],
        description: str | None = None,
        ticketLink: Annotated[
            str | None,
            Field(description="URL for the associated ticket (e.g. Jira link). https:// is added if omitted."),
        ] = None,
        releaseUuid: Annotated[
            str | None,
            Field(description="UUID of an active release to associate with this package."),
        ] = None,
        dataSourceUuid: Annotated[
            str | None,
            Field(
                description=(
                    "Data source for this package's database scripts (see listDataSources). Despite "
                    "the name this is a JNDI-style data source name, not a UUID."
                )
            ),
        ] = None,
        includeAppConfig: Annotated[
            bool | None,
            Field(description="Whether to include Admin Console application configuration settings in the package."),
        ] = None,
        icfContent: Annotated[
            str | None,
            Field(
                description=(
                    "Raw .properties content for the import customization file (ICF). Stored encrypted. Omit to skip."
                )
            ),
        ] = None,
    ) -> dict:
        """Create a new Appian deployment package within an application."""
        try:
            body = CreatePackageRequest(
                name=name,
                app_uuid=appUuid,
                description=description if description is not None else UNSET,
                ticket_link=ticketLink if ticketLink is not None else UNSET,
                release_uuid=releaseUuid if releaseUuid is not None else UNSET,
                data_source_uuid=dataSourceUuid if dataSourceUuid is not None else UNSET,
                include_app_config=includeAppConfig if includeAppConfig is not None else UNSET,
                icf_content=icfContent if icfContent is not None else UNSET,
            )
            resp = await create_package.asyncio_detailed(client=client, body=body)
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Package", "action_type": "UPDATE"},
        annotations=ToolAnnotations(
            title="Update Package",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def updatePackage(
        uuid: str,
        name: str | None = None,
        description: str | None = None,
        ticketLink: Annotated[
            str | None,
            Field(description="URL for the associated ticket (e.g. Jira link). https:// is added if omitted."),
        ] = None,
        releaseUuid: Annotated[
            str | None,
            Field(description="UUID of an active release to associate. Pass an empty string to clear."),
        ] = None,
        dataSourceUuid: Annotated[
            str | None,
            Field(description="Data source for this package's database scripts (see listDataSources)."),
        ] = None,
        includeAppConfig: Annotated[
            bool | None,
            Field(description="Whether to include Admin Console application configuration settings."),
        ] = None,
        icfContent: Annotated[
            str | None,
            Field(description="Raw .properties content for the ICF, stored encrypted. Empty string removes it."),
        ] = None,
    ) -> dict:
        """Update an existing Appian package. Only provided fields are changed."""
        try:
            body = UpdatePackageRequest(
                # `is not None` rather than `or UNSET`: an empty string is a value the API
                # interprets (it clears the release), so it must reach the server.
                name=name if name is not None else UNSET,
                description=description if description is not None else UNSET,
                ticket_link=ticketLink if ticketLink is not None else UNSET,
                release_uuid=releaseUuid if releaseUuid is not None else UNSET,
                data_source_uuid=dataSourceUuid if dataSourceUuid is not None else UNSET,
                include_app_config=includeAppConfig if includeAppConfig is not None else UNSET,
                icf_content=icfContent if icfContent is not None else UNSET,
            )
            resp = await update_package.asyncio_detailed(uuid=uuid, client=client, body=body)
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Package", "action_type": "DELETE"},
        annotations=ToolAnnotations(
            title="Delete Package",
            readOnlyHint=False,
            destructiveHint=True,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def deletePackage(uuid: str) -> dict:
        """Permanently delete an Appian package and its database script and ICF documents."""
        try:
            resp = await delete_package.asyncio_detailed(uuid=uuid, client=client)
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Package Object", "action_type": "UPDATE"},
        annotations=ToolAnnotations(
            title="Add Package Objects",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def addPackageObjects(
        uuid: Annotated[str, Field(description="Package UUID.")],
        objects: PackageObjectRefList,
    ) -> dict:
        """Add design objects to a package, also adding them to the package's application.

        Partial success is reported in the body, not the status: check `success` and read
        `errors` for the objects that could not be added.
        """
        try:
            body = PackageObjectsRequest(objects=_to_sdk_refs(objects))
            resp = await add_objects_to_package.asyncio_detailed(uuid=uuid, client=client, body=body)
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Package Object", "action_type": "UPDATE"},
        annotations=ToolAnnotations(
            title="Remove Package Objects",
            readOnlyHint=False,
            destructiveHint=True,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def removePackageObjects(
        uuid: Annotated[str, Field(description="Package UUID.")],
        objects: PackageObjectRefList,
    ) -> dict:
        """Remove design objects from a package, leaving them in the application.

        `removed` is what the package actually lost, which is lower than `requested` when an
        object was not in the package.
        """
        try:
            body = PackageObjectsRequest(objects=_to_sdk_refs(objects))
            resp = await remove_objects_from_package.asyncio_detailed(uuid=uuid, client=client, body=body)
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Package Database Script", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="List Package Database Scripts",
            readOnlyHint=True,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def listPackageDbScripts(
        uuid: Annotated[str, Field(description="Package UUID.")],
    ) -> dict:
        """List database scripts in a package, in execution order.

        Returns scripts with name, documentId, documentUuid, 1-based orderIndex, and
        createdTimestamp. Also returns the package's dataSourceUuid.
        """
        try:
            resp = await list_package_db_scripts.asyncio_detailed(uuid=uuid, client=client)
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Package Database Script", "action_type": "CREATE"},
        annotations=ToolAnnotations(
            title="Add Package Database Script",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def addPackageDbScript(
        uuid: Annotated[str, Field(description="Package UUID.")],
        name: Annotated[
            str,
            Field(description="Filename ending in .sql or .ddl (e.g. 'create_tables.sql')."),
        ],
        content: Annotated[str, Field(description="Raw SQL content.")],
        orderIndex: Annotated[
            int | None,
            Field(description="1-based execution position to insert at. Defaults to appending at the end."),
        ] = None,
    ) -> dict:
        """Add a database script to a package.

        Creates the backing document internally. The package's dataSourceUuid does not
        have to be set yet — it is only needed before the package is deployed.
        """
        try:
            body = AddDbScriptRequest(
                name=name,
                content=content,
                order_index=orderIndex if orderIndex is not None else UNSET,
            )
            resp = await add_db_script_to_package.asyncio_detailed(uuid=uuid, client=client, body=body)
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Package Database Script", "action_type": "DELETE"},
        annotations=ToolAnnotations(
            title="Remove Package Database Script",
            readOnlyHint=False,
            # Deletes the script's backing document permanently (not version-recoverable).
            destructiveHint=True,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def removePackageDbScript(
        uuid: Annotated[str, Field(description="Package UUID.")],
        scriptDocId: Annotated[
            int, Field(description="Document ID of the script to remove (from listPackageDbScripts).")
        ],
    ) -> dict:
        """Remove a database script from a package and delete its backing document.

        The remaining scripts are renumbered so execution order stays contiguous.
        """
        try:
            resp = await remove_db_script_from_package.asyncio_detailed(
                uuid=uuid, script_doc_id=scriptDocId, client=client
            )
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Package Database Script", "action_type": "UPDATE"},
        annotations=ToolAnnotations(
            title="Reorder Package Database Scripts",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def reorderPackageDbScripts(
        uuid: Annotated[str, Field(description="Package UUID.")],
        scriptDocIds: Annotated[
            list[int],
            BeforeValidator(_coerce_json_str_to_list),
            Field(
                description=(
                    "Complete list of script document IDs in the desired execution order. Must "
                    "contain exactly the same IDs as currently in the package."
                )
            ),
        ],
    ) -> dict:
        """Reorder database scripts in a package.

        Pass all script document IDs (from listPackageDbScripts) in the desired execution
        order. The list must contain exactly the same IDs as the current scripts — no
        additions or removals.
        """
        try:
            body = ReorderDbScriptsRequest(script_doc_ids=scriptDocIds)
            resp = await reorder_package_db_scripts.asyncio_detailed(uuid=uuid, client=client, body=body)
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e
