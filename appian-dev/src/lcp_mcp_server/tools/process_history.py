"""Process History domain MCP tools.

Exposes the runtime process instances (process history) of a process model, along
with a single instance's details, audit-trail events, and current variable values.
Backed by the plugin's ProcessHistoryHandler endpoints.
"""

from typing import Annotated

from lcp_api_plugin_client.api.process_history import (
    get_process_instance,
    list_process_events,
    list_process_instances,
    list_process_variables,
)
from lcp_api_plugin_client.models.list_process_instances_status_filter import (
    ListProcessInstancesStatusFilter,
)
from lcp_api_plugin_client.types import UNSET
from pydantic import Field

from . import _safe_to_dict, tool_error, unwrap_response
from mcp.types import ToolAnnotations


def _to_dict(result):
    if isinstance(result, (dict, list)):
        return result
    return _safe_to_dict(result)


def register_tools(mcp, client):
    @mcp.tool(
        meta={"object_type": "Process Instance", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="List Process Instances",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def listProcessInstances(
        processModelUuid: Annotated[
            str,
            Field(description="UUID of the process model whose instances to list (see listProcessModels)."),
        ],
        statusFilter: Annotated[
            str | None,
            Field(
                description="Filter instances by status. One of: RUNNING, COMPLETED, "
                "CANCELLED, PAUSED. Omit to return instances in any state. Note the filter "
                "vocabulary differs from the `status` reported on each result: RUNNING "
                "matches instances whose reported status is ACTIVE, and PAUSED matches "
                "reported status PAUSED (not PAUSED_BY_EXCEPTION, which is a distinct "
                "reported status with no filter equivalent)."
            ),
        ] = None,
        limit: int = 50,
        offset: int = 0,
    ) -> dict:
        """List the runtime process instances (process history) of a process model.

        Returns a paginated envelope of instance summaries sorted newest-first by start time.
        """
        try:
            status = UNSET
            if statusFilter:
                try:
                    status = ListProcessInstancesStatusFilter(statusFilter.upper())
                except ValueError as e:
                    raise tool_error(
                        Exception(
                            f"Invalid statusFilter '{statusFilter}'. Must be one of: "
                            "RUNNING, COMPLETED, CANCELLED, PAUSED."
                        )
                    ) from e
            resp = await list_process_instances.asyncio_detailed(
                uuid=processModelUuid,
                client=client,
                status_filter=status,
                limit=limit,
                offset=offset,
            )
            return _to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Process Instance", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="Get Process Instance",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def getProcessInstance(
        processId: Annotated[
            int,
            Field(description="Runtime process instance id (see listProcessInstances)."),
        ],
    ) -> dict:
        """Get details of a single process instance, including status, timing, ownership, any current error, and runtime variable values."""
        try:
            resp = await get_process_instance.asyncio_detailed(process_id=processId, client=client)
            return _to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Process Instance", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="List Process Events",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def listProcessEvents(
        processId: Annotated[
            int,
            Field(description="Runtime process instance id (see listProcessInstances)."),
        ],
        limit: int = 50,
        offset: int = 0,
    ) -> dict:
        """List the audit-trail events (history records) of a process instance.

        Returns a paginated envelope of events (who did what to which object and when),
        sorted newest-first by timestamp.
        """
        try:
            resp = await list_process_events.asyncio_detailed(
                process_id=processId, client=client, limit=limit, offset=offset
            )
            return _to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Process Instance", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="List Process Variables",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def listProcessVariables(
        processId: Annotated[
            int,
            Field(description="Runtime process instance id (see listProcessInstances)."),
        ],
    ) -> dict:
        """Get the current runtime process-variable values of a process instance, keyed by variable name."""
        try:
            resp = await list_process_variables.asyncio_detailed(process_id=processId, client=client)
            return _to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e
