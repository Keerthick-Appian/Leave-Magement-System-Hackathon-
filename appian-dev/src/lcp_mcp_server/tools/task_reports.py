"""Task reports domain MCP tools.

A task report is its own object type, separate from a tempo report: it has its own tools,
and a uuid that names a tempo report is a 404 here.
"""

from typing import Annotated

from lcp_api_plugin_client.api.task_reports import (
    create_task_report,
    delete_task_report,
    get_task_report_by_uuid,
    list_task_reports,
    update_task_report,
)
from lcp_api_plugin_client.models.create_task_report_request import (
    CreateTaskReportRequest,
)
from lcp_api_plugin_client.models.update_task_report_request import (
    UpdateTaskReportRequest,
)
from lcp_api_plugin_client.types import UNSET
from mcp.types import ToolAnnotations
from pydantic import Field

from . import (
    _safe_to_dict,
    tool_error,
    unwrap_response,
)


async def _get_version_id(uuid: str, client) -> str | None:
    resp = await get_task_report_by_uuid.asyncio_detailed(uuid=uuid, client=client)
    return _safe_to_dict(unwrap_response(resp)).get("versionId")


def register_tools(mcp, client):
    @mcp.tool(
        meta={"object_type": "TaskReport", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="List Task Reports",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def listTaskReports(
        query: str | None = None,
        limit: int = 50,
        offset: int = 0,
    ) -> dict:
        """List Appian task reports, optionally filtered by name.

        Filtering happens over at most 500 reports read from the database, so `total`
        counts matches within that bound rather than every matching report.
        """
        try:
            resp = await list_task_reports.asyncio_detailed(
                client=client,
                query=query or UNSET,
                limit=limit,
                offset=offset,
            )
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "TaskReport", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="Get Task Report",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def getTaskReport(uuid: str) -> dict:
        """Get a single Appian task report by UUID.

        A task report points at one interface — a single `rule!` reference with no
        inputs — served under a URL stub of its own. It is a legal value for a
        TASK_REPORT constant, which is usually why you are looking one up. It is a
        distinct object type from a tempo report, not a flag on one.

        There is no `version` parameter. A report has no numbered version history (the
        platform refuses the query), so `versionId` in the response is the report's
        version UUID — a token for optimistic concurrency, to pass back to
        updateTaskReport or deleteTaskReport. Every update rotates it.

        A uuid that does not name a task report — including a tempo report's — is a 404.
        """
        try:
            resp = await get_task_report_by_uuid.asyncio_detailed(uuid=uuid, client=client)
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "TaskReport", "action_type": "CREATE"},
        annotations=ToolAnnotations(
            title="Create Task Report",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def createTaskReport(
        name: str,
        uiExpr: Annotated[
            str,
            Field(
                description="A single interface rule reference, e.g. 'rule!MyInterface()'. "
                "Required. A task report points at exactly one interface, and that interface "
                "cannot take rule inputs, so this must be a lone rule! reference with an empty "
                "argument list (an optional leading '=' is allowed). An arbitrary expression is "
                "rejected — it would create a report the Appian Designer cannot open."
            ),
        ],
        appUuid: Annotated[
            str,
            Field(
                description="Application UUID (see listApplications). Auto-adds created "
                "object to the app and applies the app's default security."
            ),
        ],
        description: str | None = None,
        urlStub: Annotated[
            str,
            Field(
                description="URL stub for the report, unique across the environment and "
                "limited to letters, digits, underscores and hyphens. Generated when "
                "omitted — the stored column is not nullable, so a report always has one."
            ),
        ] = None,
    ) -> dict:
        """Create a new Appian task report.

        The report is added to `appUuid`'s application and takes that application's
        security, using a report's own roles (administrator through viewer) rather than
        content roles.
        """
        try:
            body = CreateTaskReportRequest(
                name=name,
                ui_expr=uiExpr,
                app_uuid=appUuid,
                description=description or UNSET,
                url_stub=urlStub or UNSET,
            )
            resp = await create_task_report.asyncio_detailed(client=client, body=body)
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "TaskReport", "action_type": "UPDATE"},
        # destructiveHint=False matches updatePortal: a task report, like a portal, carries no
        # numbered history, but an update leaves the object in place and re-editable — only a
        # delete is destructive. Kept consistent with the sibling object rather than stricter.
        annotations=ToolAnnotations(
            title="Update Task Report",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def updateTaskReport(
        uuid: str,
        name: str | None = None,
        description: Annotated[
            str,
            Field(description='Description of the report. Pass "" to clear it.'),
        ] = None,
        urlStub: Annotated[
            str,
            Field(
                description="URL stub for the report. Changing this changes the report's "
                "address, so existing links and bookmarks stop resolving. Must not be "
                "used by any other report in the environment."
            ),
        ] = None,
        uiExpr: Annotated[
            str,
            Field(
                description="A single interface rule reference, e.g. 'rule!MyInterface()'. Must be "
                "a lone rule! reference with no inputs (an arbitrary expression is rejected). "
                "Replaces the current reference; it cannot be cleared."
            ),
        ] = None,
        versionId: Annotated[
            str,
            Field(
                description="Optimistic concurrency token from getTaskReport. When "
                "present, the update is refused with a 409 if the report changed since "
                "it was read. Omit to overwrite unconditionally."
            ),
        ] = None,
    ) -> dict:
        """Update an existing Appian task report. Only provided fields are changed.

        `name`, `urlStub` and `uiExpr` cannot be cleared — the stored columns are not
        nullable — so omitting one keeps its current value. `description` can be cleared
        by passing an empty string.

        A uuid that does not name a task report — including a tempo report's — is refused with a
        404 before the body is read.
        """
        try:
            body = UpdateTaskReportRequest(
                name=name or UNSET,
                # Passed through when present rather than falsy-tested, so that ""
                # reaches the server as the request to clear the description.
                description=description if description is not None else UNSET,
                url_stub=urlStub or UNSET,
                ui_expr=uiExpr or UNSET,
                version_id=versionId or UNSET,
            )
            previous_version_id = versionId or await _get_version_id(uuid, client)
            resp = await update_task_report.asyncio_detailed(uuid=uuid, client=client, body=body)
            result = _safe_to_dict(unwrap_response(resp))
            result["previousVersionId"] = previous_version_id
            return result
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "TaskReport", "action_type": "DELETE"},
        annotations=ToolAnnotations(
            title="Delete Task Report",
            readOnlyHint=False,
            destructiveHint=True,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def deleteTaskReport(
        uuid: str,
        versionId: Annotated[
            str,
            Field(
                description="Optimistic concurrency token from getTaskReport. When "
                "present, the delete is refused with a 409 if the report changed since "
                "it was read."
            ),
        ] = None,
    ) -> str:
        """Permanently delete an Appian task report design object.

        Anything pointing at the report keeps pointing at a uuid that no longer
        resolves — for example a TASK_REPORT constant. Check getObjectDependents
        before deleting one.
        """
        try:
            resp = await delete_task_report.asyncio_detailed(uuid=uuid, client=client, version_id=versionId or UNSET)
            unwrap_response(resp)
            return "Deleted successfully"
        except Exception as e:
            raise tool_error(e) from e
