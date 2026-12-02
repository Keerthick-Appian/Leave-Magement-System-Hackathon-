"""Tasks domain MCP tools."""

from lcp_api_plugin_client.api.tasks import complete_task, list_my_tasks
from lcp_api_plugin_client.models.complete_task_request import CompleteTaskRequest
from lcp_api_plugin_client.models.complete_task_request_inputs_item import (
    CompleteTaskRequestInputsItem,
)
from lcp_api_plugin_client.types import UNSET

from . import _safe_to_dict, tool_error, unwrap_response
from mcp.types import ToolAnnotations


def register_tools(mcp, client):
    @mcp.tool(
        meta={"object_type": "Task", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="List My Tasks",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def listMyTasks(limit: int = 50, offset: int = 0) -> dict:
        """List the current user's assigned Appian tasks."""
        try:
            resp = await list_my_tasks.asyncio_detailed(
                client=client,
                limit=limit,
                offset=offset,
            )
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Task", "action_type": "UPDATE"},
        annotations=ToolAnnotations(
            title="Complete Task",
            readOnlyHint=False,
            destructiveHint=True,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def completeTask(taskId: int, inputs: list[dict] | None = None) -> dict:
        """Complete an Appian task by ID, optionally passing input variable values."""
        try:
            body = UNSET
            if inputs:
                input_items = [CompleteTaskRequestInputsItem.from_dict(i) for i in inputs]
                body = CompleteTaskRequest(inputs=input_items)

            resp = await complete_task.asyncio_detailed(
                task_id=taskId,
                client=client,
                body=body,
            )
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e
