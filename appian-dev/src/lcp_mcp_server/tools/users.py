"""Users domain MCP tools."""

from typing import Annotated

from lcp_api_plugin_client.api.users import create_user
from lcp_api_plugin_client.models.create_user_request import CreateUserRequest
from lcp_api_plugin_client.types import UNSET
from mcp.types import ToolAnnotations
from pydantic import Field

from . import _safe_to_dict, tool_error, unwrap_response


def register_tools(mcp, client):
    @mcp.tool(
        meta={"object_type": "User", "action_type": "CREATE"},
        annotations=ToolAnnotations(
            title="Create User",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def createUser(
        username: str,
        password: str,
        firstName: str | None = None,
        lastName: str | None = None,
        email: str | None = None,
        userType: Annotated[
            str | None,
            Field(description="BASIC (default) or SYS_ADMIN"),
        ] = None,
        temporaryPassword: Annotated[
            bool,
            Field(description="When true, the user will be prompted to change password on first login."),
        ] = False,
    ) -> dict:
        """Create a new Appian user."""
        try:
            body = CreateUserRequest(
                username=username,
                password=password,
                first_name=firstName or UNSET,
                last_name=lastName or UNSET,
                email=email or UNSET,
                user_type=userType or UNSET,
                temporary_password=temporaryPassword,
            )
            resp = await create_user.asyncio_detailed(body=body, client=client)
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e
