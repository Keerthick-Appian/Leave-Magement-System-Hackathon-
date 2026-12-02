"""Documents domain MCP tools.

There is no tool here for a document's extracted text: the plugin's GET
/documents/{uuid}/text is a 501 stub, so a tool over it could only ever report "not yet
implemented". The OpenAPI spec and the generated client still carry the operation; add the
tool back when the handler exists.
"""

import base64
import os
from typing import Annotated

from mcp.types import ToolAnnotations

from lcp_api_plugin_client.api.applications import list_application_documents
from lcp_api_plugin_client.api.documents import (
    delete_document,
    get_document,
    get_document_content,
    replace_document_content,
    search_documents,
    update_document,
    upload_document,
)
from lcp_api_plugin_client.models.create_document_request import CreateDocumentRequest
from lcp_api_plugin_client.models.replace_document_content_request import (
    ReplaceDocumentContentRequest,
)
from lcp_api_plugin_client.models.update_document_request import UpdateDocumentRequest
from lcp_api_plugin_client.types import UNSET
from pydantic import Field

from . import _safe_to_dict, tool_error, unwrap_response


_MAX_FILE_SIZE = 1 * 1024 * 1024 * 1024  # 1 GB


def _read_file_as_base64(file_path: str) -> str:
    """Read a local file and return its contents as a base64-encoded string.

    Raises ValueError with a clear message for missing files, permission errors,
    and files exceeding the 1 GB limit.
    """
    if not os.path.exists(file_path):
        raise ValueError(f"File not found: {file_path!r}")
    if not os.path.isfile(file_path):
        raise ValueError(f"Path is not a file: {file_path!r}")
    size = os.path.getsize(file_path)
    if size > _MAX_FILE_SIZE:
        raise ValueError(f"File is too large to upload ({size / (1024**3):.2f} GB). Maximum allowed size is 1 GB.")
    try:
        with open(file_path, "rb") as f:
            return base64.b64encode(f.read()).decode()
    except PermissionError:
        raise ValueError(f"Permission denied reading file: {file_path!r}")


def register_tools(mcp, client):
    @mcp.tool(
        meta={"object_type": "Document", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="List Documents",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def listDocuments(
        appUuid: str,
        query: str | None = None,
        limit: int = 50,
        offset: int = 0,
    ) -> dict:
        """List Appian documents with optional filtering. Use appUuid to scope to an application."""
        try:
            if appUuid:
                resp = await list_application_documents.asyncio_detailed(
                    app_uuid=appUuid,
                    client=client,
                    query=query or UNSET,
                    limit=limit,
                    offset=offset,
                )
            else:
                resp = await search_documents.asyncio_detailed(
                    client=client,
                    query=query or UNSET,
                    limit=limit,
                    offset=offset,
                )
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Document", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="Get Document",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def getDocument(
        uuid: str,
        version: Annotated[
            str | None,
            Field(
                description="Retrieve a past version instead of the current one. Pass a "
                "`version` token from listObjectVersions verbatim. Omit for the current version."
            ),
        ] = None,
    ) -> dict:
        """Get a single Appian document by UUID, or by the numeric id a process variable or sail reports
        (pass it as uuid, e.g. "4588").

        Pass `version` (a token from listObjectVersions) to retrieve a past version.
        """
        try:
            resp = await get_document.asyncio_detailed(uuid=uuid, client=client, version=version if version else UNSET)
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Document", "action_type": "UPDATE"},
        annotations=ToolAnnotations(
            title="Update Document",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def updateDocument(uuid: str, name: str | None = None, description: str | None = None) -> dict:
        """Update an existing Appian document. Only provided fields are changed."""
        try:
            body = UpdateDocumentRequest(name=name or UNSET, description=description or UNSET)
            resp = await update_document.asyncio_detailed(uuid=uuid, client=client, body=body)
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Document", "action_type": "DELETE"},
        annotations=ToolAnnotations(
            title="Delete Document",
            readOnlyHint=False,
            destructiveHint=True,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def deleteDocument(uuid: str) -> str:
        """Permanently delete an Appian document."""
        try:
            resp = await delete_document.asyncio_detailed(uuid=uuid, client=client)
            unwrap_response(resp)
            return "Deleted successfully"
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Document", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="Get Document Content",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def getDocumentContent(
        uuid: str,
        savePath: Annotated[
            str,
            Field(
                description="Absolute path to the local directory where the downloaded file will be saved. "
                "The file is written as savePath/<document-name> and the full path is returned."
            ),
        ],
    ) -> dict:
        """Get the binary content of an Appian document.

        Decodes the file from Appian and writes it to the given directory. Returns the
        path of the saved file along with its name, extension, and size.

        Raises an error if:
        - savePath is not an absolute path
        - a file already exists at the target path (will not overwrite)
        - the document is larger than 1 GB"""
        try:
            resp = await get_document_content.asyncio_detailed(uuid=uuid, client=client)
            result = unwrap_response(resp)

            file_content_b64: str = result.file_content
            name: str = result.name
            extension = result.extension if result.extension is not UNSET else ""
            size: int = result.size

            # Ensure the target directory exists.
            if not os.path.isabs(savePath):
                raise ValueError(f"savePath must be an absolute path, got: {savePath!r}")
            os.makedirs(savePath, exist_ok=True)

            # Build filename: strip the Appian-supplied name to just its basename to
            # prevent path traversal (e.g. "../../../etc/passwd"), then append the
            # extension when the name doesn't already carry it (case-insensitive check
            # avoids "report.PDF.pdf").
            raw_name = name.strip() if name.strip() else uuid
            filename = os.path.basename(raw_name)
            if not filename or filename in (".", ".."):
                filename = uuid
            if extension and not filename.lower().endswith(f".{extension.lower()}"):
                filename = f"{filename}.{extension}"

            # Containment check: reject any path that escapes savePath.
            real_save = os.path.realpath(savePath)
            full_path = os.path.realpath(os.path.join(real_save, filename))
            if not full_path.startswith(real_save + os.sep) and full_path != real_save:
                raise ValueError(f"Resolved path {full_path!r} is outside the requested save directory {savePath!r}")

            if os.path.exists(full_path):
                raise ValueError(
                    f"File already exists at {full_path!r}. Remove it first or choose a different savePath."
                )

            file_bytes = base64.b64decode(file_content_b64)
            with open(full_path, "xb") as f:
                f.write(file_bytes)

            return {
                "savedPath": full_path,
                "name": name,
                "extension": extension,
                "size": size,
            }
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Document", "action_type": "UPDATE"},
        annotations=ToolAnnotations(
            title="Replace Document Content",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def replaceDocumentContent(
        uuid: str,
        filePath: Annotated[
            str,
            Field(
                description="Absolute path to the local file whose contents will replace the document. Maximum file size: 1 GB."
            ),
        ],
    ) -> dict:
        """Replace the content of an Appian document. Content is read from a local file path and base64-encoded automatically.

        Supports both text and binary formats (ZIP, PDF, etc.)."""
        try:
            encoded = _read_file_as_base64(filePath)
            body = ReplaceDocumentContentRequest(file_content=encoded)
            resp = await replace_document_content.asyncio_detailed(uuid=uuid, client=client, body=body)
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Document", "action_type": "CREATE"},
        annotations=ToolAnnotations(
            title="Upload Document",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def uploadDocument(
        name: Annotated[
            str,
            Field(description='The document name including extension (max 255 characters), e.g. "Annual Report.pdf".'),
        ],
        parentFolderUuid: Annotated[str, Field(description="The UUID of the parent document folder: a DOCUMENT_FOLDER inside a Knowledge Center, never the Knowledge Center itself, as Appian Designer places documents. Create one with createFolder if the application has none.")],
        filePath: Annotated[
            str,
            Field(
                description="Absolute path to the local file to upload. Supports any file type including binary formats such as ZIP. Maximum file size: 1 GB."
            ),
        ],
        appUuid: Annotated[
            str,
            Field(
                description="Application UUID (see listApplications). Auto-adds created object to the app and applies the app's default security."
            ),
        ],
        description: str | None = None,
        extension: Annotated[
            str,
            Field(
                description='Optional file extension without dot (auto-detected from name if not provided), e.g. "pdf".'
            ),
        ] = None,
    ) -> dict:
        """Upload a new document with file content to a folder.

        Content is read from filePath and base64-encoded automatically. Supports any
        file type including binary formats such as ZIP."""
        try:
            encoded = _read_file_as_base64(filePath)
            body = CreateDocumentRequest(
                name=name,
                parent_folder_uuid=parentFolderUuid,
                file_content=encoded,
                app_uuid=appUuid,
                description=description or UNSET,
                extension=extension or UNSET,
            )
            resp = await upload_document.asyncio_detailed(client=client, body=body)
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e
