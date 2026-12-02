from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.agent_run_instance import AgentRunInstance
from ...models.agent_run_outputs_request import AgentRunOutputsRequest
from ...models.error_response import ErrorResponse
from ...types import Response


def _get_kwargs(
    id: str,
    *,
    body: AgentRunOutputsRequest,
    x_appian_api_version: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/runtime/agent-runs/{id}/outputs".format(
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AgentRunInstance | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = AgentRunInstance.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ErrorResponse.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = ErrorResponse.from_dict(response.json())

        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AgentRunInstance | ErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: str,
    *,
    client: AuthenticatedClient,
    body: AgentRunOutputsRequest,
    x_appian_api_version: str,
) -> Response[AgentRunInstance | ErrorResponse]:
    """Set output variable values for an agent run

     Replace the output variable values for an agent run. This is used by the
    set_variable_value MCP tool to write structured output from agents.

    Args:
        id (str):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (AgentRunOutputsRequest): Request body for setting agent run output variables

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentRunInstance | ErrorResponse]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
        x_appian_api_version=x_appian_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: str,
    *,
    client: AuthenticatedClient,
    body: AgentRunOutputsRequest,
    x_appian_api_version: str,
) -> AgentRunInstance | ErrorResponse | None:
    """Set output variable values for an agent run

     Replace the output variable values for an agent run. This is used by the
    set_variable_value MCP tool to write structured output from agents.

    Args:
        id (str):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (AgentRunOutputsRequest): Request body for setting agent run output variables

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentRunInstance | ErrorResponse
    """

    return sync_detailed(
        id=id,
        client=client,
        body=body,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient,
    body: AgentRunOutputsRequest,
    x_appian_api_version: str,
) -> Response[AgentRunInstance | ErrorResponse]:
    """Set output variable values for an agent run

     Replace the output variable values for an agent run. This is used by the
    set_variable_value MCP tool to write structured output from agents.

    Args:
        id (str):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (AgentRunOutputsRequest): Request body for setting agent run output variables

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentRunInstance | ErrorResponse]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: str,
    *,
    client: AuthenticatedClient,
    body: AgentRunOutputsRequest,
    x_appian_api_version: str,
) -> AgentRunInstance | ErrorResponse | None:
    """Set output variable values for an agent run

     Replace the output variable values for an agent run. This is used by the
    set_variable_value MCP tool to write structured output from agents.

    Args:
        id (str):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (AgentRunOutputsRequest): Request body for setting agent run output variables

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentRunInstance | ErrorResponse
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
