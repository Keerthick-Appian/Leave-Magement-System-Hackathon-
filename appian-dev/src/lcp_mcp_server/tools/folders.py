"""Folders domain MCP tools."""

from typing import Annotated

from lcp_api_plugin_client.api.applications import list_application_folders
from lcp_api_plugin_client.api.folders import (
    create_folder,
    delete_folder,
    get_folder,
    list_folder_contents,
    move_objects_to_folder,
    search_folders,
    update_folder,
)
from lcp_api_plugin_client.models.create_folder_request import CreateFolderRequest
from lcp_api_plugin_client.models.create_folder_request_folder_type import (
    CreateFolderRequestFolderType,
)
from lcp_api_plugin_client.models.list_application_folders_folder_type import (
    ListApplicationFoldersFolderType,
)
from lcp_api_plugin_client.models.move_objects_request import MoveObjectsRequest
from lcp_api_plugin_client.models.update_folder_request import UpdateFolderRequest
from lcp_api_plugin_client.types import UNSET
from mcp.types import ToolAnnotations
from pydantic import Field

from . import _safe_to_dict, tool_error, unwrap_response


def register_tools(mcp, client):
    @mcp.tool(
        meta={"object_type": "Folder", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="List Folders",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def listFolders(
        appUuid: str,
        query: str | None = None,
        folderType: Annotated[
            str | None,
            Field(
                description="Filter by folder type: DOCUMENT_FOLDER, KNOWLEDGE_CENTER, PROCESS_MODEL_FOLDER, "
                "or RULES_FOLDER. Omit for all types."
            ),
        ] = None,
        limit: int = 50,
        offset: int = 0,
    ) -> dict:
        """List Appian folders with optional filtering. Use appUuid to scope to an application."""
        try:
            if appUuid:
                mapped_folder_type = UNSET
                if folderType is not None:
                    mapped_folder_type = ListApplicationFoldersFolderType(folderType)
                resp = await list_application_folders.asyncio_detailed(
                    app_uuid=appUuid,
                    client=client,
                    query=query or UNSET,
                    limit=limit,
                    offset=offset,
                    folder_type=mapped_folder_type,
                )
            else:
                resp = await search_folders.asyncio_detailed(
                    client=client,
                    query=query or UNSET,
                    limit=limit,
                    offset=offset,
                )
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Folder", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="Get Folder",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def getFolder(uuid: str) -> dict:
        """Get a single Appian folder by UUID."""
        try:
            resp = await get_folder.asyncio_detailed(uuid=uuid, client=client)
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Folder", "action_type": "CREATE"},
        annotations=ToolAnnotations(
            title="Create Folder",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def createFolder(
        name: str,
        appUuid: Annotated[
            str,
            Field(
                description="Application UUID (see listApplications). Auto-adds created object to the app and applies the app's default security."
            ),
        ],
        parentFolderUuid: Annotated[
            str | None,
            Field(
                description="UUID of the parent folder, which determines the folder's type. Required for a document folder (which must live in a Knowledge Center or another document folder). Omit it to create a top-level RULES_FOLDER or PROCESS_MODEL_FOLDER — the folder is placed at the system rules root or process-model root (which has no user-visible UUID, matching how the Designer creates a top-level folder); appUuid, if given, only adds the created folder to that application, it does not change where the folder lives. When omitted, pass folderType. If you pass both, folderType must match the parent's type."
            ),
        ] = None,
        description: str | None = None,
        folderType: Annotated[
            str | None,
            Field(
                description="The folder type. Optional with a parentFolderUuid — the type comes from the parent, and if you also pass folderType it must match the parent's type or the request is rejected. Required when parentFolderUuid is omitted (a top-level folder): only RULES_FOLDER and PROCESS_MODEL_FOLDER can be created at the top level; a DOCUMENT_FOLDER always needs a parent."
            ),
        ] = None,
    ) -> dict:
        """Create a new Appian folder.

        The parent determines the folder's type. parentFolderUuid is required for a document
        folder; it is optional only for creating a top-level RULES_FOLDER or PROCESS_MODEL_FOLDER,
        in which case you pass folderType instead and the system fills in the rules or
        process-model root. folderType may be passed alongside a parent, but must match the type
        the parent implies — a mismatch is rejected.
        """
        try:
            body = CreateFolderRequest(
                name=name,
                parent_folder_uuid=parentFolderUuid if parentFolderUuid else UNSET,
                app_uuid=appUuid,
                description=description or UNSET,
                folder_type=(CreateFolderRequestFolderType(folderType.strip().upper()) if folderType else UNSET),
            )
            resp = await create_folder.asyncio_detailed(client=client, body=body)
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Folder", "action_type": "UPDATE"},
        annotations=ToolAnnotations(
            title="Update Folder",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def updateFolder(uuid: str, name: str | None = None, description: str | None = None) -> dict:
        """Update an existing Appian folder. Only provided fields are changed."""
        try:
            body = UpdateFolderRequest(name=name or UNSET, description=description or UNSET)
            resp = await update_folder.asyncio_detailed(uuid=uuid, client=client, body=body)
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Folder", "action_type": "DELETE"},
        annotations=ToolAnnotations(
            title="Delete Folder",
            readOnlyHint=False,
            destructiveHint=True,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def deleteFolder(uuid: str) -> str:
        """Permanently delete an Appian folder."""
        try:
            resp = await delete_folder.asyncio_detailed(uuid=uuid, client=client)
            unwrap_response(resp)
            return "Deleted successfully"
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Folder", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="List Folder Contents",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def listFolderContents(uuid: str) -> dict:
        """List the contents of an Appian folder.

        Returns three arrays: documents, folders (subfolders), and objects
        (design objects — interfaces, expression rules, constants, decisions,
        integrations).
        """
        try:
            resp = await list_folder_contents.asyncio_detailed(uuid=uuid, client=client)
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Folder", "action_type": "UPDATE"},
        annotations=ToolAnnotations(
            title="Move Objects to Folder",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def moveObjectsToFolder(
        uuid: Annotated[str, Field(description="UUID of the destination folder.")],
        objectUuids: Annotated[
            list[str],
            Field(
                description=(
                    "UUIDs of the objects to move into the folder. Movable objects are: documents, "
                    "document folders, interfaces, expression rules, constants, decisions, and "
                    "integrations (into a document or rules folder as appropriate); and process models "
                    "and process model folders (into a process model folder)."
                )
            ),
        ],
    ) -> dict:
        """Move one or more design objects or documents into a folder.

        Uses the same move operation as the Appian Designer. All UUIDs are resolved
        before any move, so a bad UUID fails the whole batch without moving any object.

        Folder containment is enforced: a document folder holds documents and other document
        folders; a Knowledge Center (the top of the document hierarchy) holds document folders
        only, not loose documents; a rules folder holds rule objects (interfaces, expression
        rules, constants, decisions, integrations) and other rules folders; a process model
        folder holds process models and process model subfolders. A move that would violate
        containment returns a 400.
        """
        try:
            body = MoveObjectsRequest(object_uuids=objectUuids)
            resp = await move_objects_to_folder.asyncio_detailed(uuid=uuid, client=client, body=body)
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e
