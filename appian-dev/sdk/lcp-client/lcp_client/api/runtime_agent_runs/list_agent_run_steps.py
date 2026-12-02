from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.agent_run_step_list import AgentRunStepList
from ...models.error_response import ErrorResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: str,
    *,
    stream: bool | Unset = False,
    limit: int | Unset = 50,
    offset: int | None | Unset = 0,
    agent_uuid: str | Unset = UNSET,
    x_appian_api_version: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Appian-Api-Version"] = x_appian_api_version

    params: dict[str, Any] = {}

    params["stream"] = stream

    params["limit"] = limit

    json_offset: int | None | Unset
    if isinstance(offset, Unset):
        json_offset = UNSET
    else:
        json_offset = offset
    params["offset"] = json_offset

    params["agentUuid"] = agent_uuid

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/runtime/agent-runs/{id}/steps".format(
            id=quote(str(id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AgentRunStepList | ErrorResponse | str | None:
    if response.status_code == 200:
        response_200 = AgentRunStepList.from_dict(response.json())

        return response_200

    if response.status_code == 202:
        response_202 = response.text
        return response_202

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ErrorResponse.from_dict(response.json())

        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AgentRunStepList | ErrorResponse | str]:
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
    stream: bool | Unset = False,
    limit: int | Unset = 50,
    offset: int | None | Unset = 0,
    agent_uuid: str | Unset = UNSET,
    x_appian_api_version: str,
) -> Response[AgentRunStepList | ErrorResponse | str]:
    """List or stream steps for an agent run

     Retrieve all execution steps for a specific agent run.

    SSE event types (when streaming):
    - `step` — an AgentRunStep object (created or updated)
    - `step_delta` — a token-level text chunk for a step currently being streamed (see AgentRunStepDelta
    schema)
    - `status` — an AgentRun status change (e.g., `{"status":"AWAITING_INPUT"}`)

    Args:
        id (str):
        stream (bool | Unset):  Default: False.
        limit (int | Unset):  Default: 50.
        offset (int | None | Unset):  Default: 0.
        agent_uuid (str | Unset):
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentRunStepList | ErrorResponse | str]
    """

    kwargs = _get_kwargs(
        id=id,
        stream=stream,
        limit=limit,
        offset=offset,
        agent_uuid=agent_uuid,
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
    stream: bool | Unset = False,
    limit: int | Unset = 50,
    offset: int | None | Unset = 0,
    agent_uuid: str | Unset = UNSET,
    x_appian_api_version: str,
) -> AgentRunStepList | ErrorResponse | str | None:
    """List or stream steps for an agent run

     Retrieve all execution steps for a specific agent run.

    SSE event types (when streaming):
    - `step` — an AgentRunStep object (created or updated)
    - `step_delta` — a token-level text chunk for a step currently being streamed (see AgentRunStepDelta
    schema)
    - `status` — an AgentRun status change (e.g., `{"status":"AWAITING_INPUT"}`)

    Args:
        id (str):
        stream (bool | Unset):  Default: False.
        limit (int | Unset):  Default: 50.
        offset (int | None | Unset):  Default: 0.
        agent_uuid (str | Unset):
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentRunStepList | ErrorResponse | str
    """

    return sync_detailed(
        id=id,
        client=client,
        stream=stream,
        limit=limit,
        offset=offset,
        agent_uuid=agent_uuid,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient,
    stream: bool | Unset = False,
    limit: int | Unset = 50,
    offset: int | None | Unset = 0,
    agent_uuid: str | Unset = UNSET,
    x_appian_api_version: str,
) -> Response[AgentRunStepList | ErrorResponse | str]:
    """List or stream steps for an agent run

     Retrieve all execution steps for a specific agent run.

    SSE event types (when streaming):
    - `step` — an AgentRunStep object (created or updated)
    - `step_delta` — a token-level text chunk for a step currently being streamed (see AgentRunStepDelta
    schema)
    - `status` — an AgentRun status change (e.g., `{"status":"AWAITING_INPUT"}`)

    Args:
        id (str):
        stream (bool | Unset):  Default: False.
        limit (int | Unset):  Default: 50.
        offset (int | None | Unset):  Default: 0.
        agent_uuid (str | Unset):
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentRunStepList | ErrorResponse | str]
    """

    kwargs = _get_kwargs(
        id=id,
        stream=stream,
        limit=limit,
        offset=offset,
        agent_uuid=agent_uuid,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: str,
    *,
    client: AuthenticatedClient,
    stream: bool | Unset = False,
    limit: int | Unset = 50,
    offset: int | None | Unset = 0,
    agent_uuid: str | Unset = UNSET,
    x_appian_api_version: str,
) -> AgentRunStepList | ErrorResponse | str | None:
    """List or stream steps for an agent run

     Retrieve all execution steps for a specific agent run.

    SSE event types (when streaming):
    - `step` — an AgentRunStep object (created or updated)
    - `step_delta` — a token-level text chunk for a step currently being streamed (see AgentRunStepDelta
    schema)
    - `status` — an AgentRun status change (e.g., `{"status":"AWAITING_INPUT"}`)

    Args:
        id (str):
        stream (bool | Unset):  Default: False.
        limit (int | Unset):  Default: 50.
        offset (int | None | Unset):  Default: 0.
        agent_uuid (str | Unset):
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentRunStepList | ErrorResponse | str
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            stream=stream,
            limit=limit,
            offset=offset,
            agent_uuid=agent_uuid,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
