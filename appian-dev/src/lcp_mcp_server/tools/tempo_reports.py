"""Tempo reports domain MCP tools."""

from typing import Annotated

from lcp_api_plugin_client.api.tempo_reports import (
    create_tempo_report,
    delete_tempo_report,
    get_tempo_report_by_uuid,
    list_tempo_reports,
    update_tempo_report,
)
from lcp_api_plugin_client.models.create_tempo_report_request import (
    CreateTempoReportRequest,
)
from lcp_api_plugin_client.models.update_tempo_report_request import (
    UpdateTempoReportRequest,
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
    resp = await get_tempo_report_by_uuid.asyncio_detailed(uuid=uuid, client=client)
    return _safe_to_dict(unwrap_response(resp)).get("versionId")


def register_tools(mcp, client):
    @mcp.tool(
        meta={"object_type": "TempoReport", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="List Tempo Reports",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def listTempoReports(
        query: str | None = None,
        limit: int = 50,
        offset: int = 0,
    ) -> dict:
        """List Appian tempo reports, optionally filtered by name.

        Filtering happens over at most 500 reports read from the database, so `total`
        counts matches within that bound rather than every matching report.

        Task reports are excluded. A tempo report and a task report are one stored
        object distinguished by a flag, so this filters on the flag rather than
        returning every report in the environment. Each item still carries
        `isTaskReport` (false), so the kind never has to be inferred from the route.
        """
        try:
            resp = await list_tempo_reports.asyncio_detailed(
                client=client,
                query=query or UNSET,
                limit=limit,
                offset=offset,
            )
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "TempoReport", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="Get Tempo Report",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def getTempoReport(uuid: str) -> dict:
        """Get a single Appian tempo report by UUID.

        A tempo report points at one interface — a single `rule!` reference with no
        inputs — served under a URL stub of its own. It is a legal site page target
        and a legal constant value, which is usually why you are looking one up: a site
        page of type TEMPO_REPORT names a report here in its `targetUuid`.

        There is no `version` parameter. A report has no numbered version history (the
        platform refuses the query), so `versionId` in the response is the report's
        version UUID — a token for optimistic concurrency, to pass back to
        updateTempoReport or deleteTempoReport. Every update rotates it.

        A uuid that does not name a tempo report is a 404. One that belongs to a TASK
        report is a 404 that says so rather than a bare not-found: the two kinds share
        one table, and this endpoint serves tempo reports only.
        """
        try:
            resp = await get_tempo_report_by_uuid.asyncio_detailed(uuid=uuid, client=client)
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "TempoReport", "action_type": "CREATE"},
        annotations=ToolAnnotations(
            title="Create Tempo Report",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def createTempoReport(
        name: str,
        uiExpr: Annotated[
            str,
            Field(
                description="A single interface rule reference, e.g. 'rule!MyInterface()'. "
                "Required. A tempo report points at exactly one interface, and that interface "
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
        """Create a new Appian tempo report.

        The report is added to `appUuid`'s application and takes that application's
        security, using a report's own roles (administrator through viewer) rather than
        content roles.

        Creates a TEMPO report. The kind is fixed at creation and cannot be changed
        afterwards, so there is no way to turn this into a task report later and
        `isTaskReport` is not accepted in the request.
        """
        try:
            body = CreateTempoReportRequest(
                name=name,
                ui_expr=uiExpr,
                app_uuid=appUuid,
                description=description or UNSET,
                url_stub=urlStub or UNSET,
            )
            resp = await create_tempo_report.asyncio_detailed(client=client, body=body)
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "TempoReport", "action_type": "UPDATE"},
        # destructiveHint=False matches updatePortal: a tempo report, like a portal, carries no
        # numbered history, but an update leaves the object in place and re-editable — only a
        # delete is destructive. Kept consistent with the sibling object rather than stricter.
        annotations=ToolAnnotations(
            title="Update Tempo Report",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def updateTempoReport(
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
                description="Optimistic concurrency token from getTempoReport. When "
                "present, the update is refused with a 409 if the report changed since "
                "it was read. Omit to overwrite unconditionally."
            ),
        ] = None,
    ) -> dict:
        """Update an existing Appian tempo report. Only provided fields are changed.

        `name`, `urlStub` and `uiExpr` cannot be cleared — the stored columns are not
        nullable — so omitting one keeps its current value. `description` can be cleared
        by passing an empty string.

        A uuid that does not name a tempo report is refused with a 404 before the body is read.
        A report's kind is fixed at creation, so `isTaskReport` is not accepted here either.
        """
        try:
            body = UpdateTempoReportRequest(
                name=name or UNSET,
                # Passed through when present rather than falsy-tested, so that ""
                # reaches the server as the request to clear the description.
                description=description if description is not None else UNSET,
                url_stub=urlStub or UNSET,
                ui_expr=uiExpr or UNSET,
                version_id=versionId or UNSET,
            )
            previous_version_id = versionId or await _get_version_id(uuid, client)
            resp = await update_tempo_report.asyncio_detailed(uuid=uuid, client=client, body=body)
            result = _safe_to_dict(unwrap_response(resp))
            result["previousVersionId"] = previous_version_id
            return result
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "TempoReport", "action_type": "DELETE"},
        annotations=ToolAnnotations(
            title="Delete Tempo Report",
            readOnlyHint=False,
            destructiveHint=True,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def deleteTempoReport(
        uuid: str,
        versionId: Annotated[
            str,
            Field(
                description="Optimistic concurrency token from getTempoReport. When "
                "present, the delete is refused with a 409 if the report changed since "
                "it was read."
            ),
        ] = None,
    ) -> str:
        """Permanently delete an Appian tempo report design object.

        Anything pointing at the report keeps pointing at a uuid that no longer
        resolves — a site page of type TEMPO_REPORT, or a TEMPO_REPORT constant. Check
        getObjectDependents before deleting one.
        """
        try:
            resp = await delete_tempo_report.asyncio_detailed(uuid=uuid, client=client, version_id=versionId or UNSET)
            unwrap_response(resp)
            return "Deleted successfully"
        except Exception as e:
            raise tool_error(e) from e
