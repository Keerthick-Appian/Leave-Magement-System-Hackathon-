import datetime
from http import HTTPStatus
from typing import Any
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.agent_run_list import AgentRunList
from ...models.error_response import ErrorResponse
from ...models.list_agent_runs_sort import ListAgentRunsSort
from ...models.list_agent_runs_status import ListAgentRunsStatus
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    status: ListAgentRunsStatus | Unset = UNSET,
    agent_uuid: list[UUID] | Unset = UNSET,
    start_time_after: datetime.datetime | Unset = UNSET,
    start_time_before: datetime.datetime | Unset = UNSET,
    sort: ListAgentRunsSort | Unset = ListAgentRunsSort.VALUE_0,
    query: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | None | Unset = 0,
    x_appian_api_version: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Appian-Api-Version"] = x_appian_api_version

    params: dict[str, Any] = {}

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status.value

    params["status"] = json_status

    json_agent_uuid: list[str] | Unset = UNSET
    if not isinstance(agent_uuid, Unset):
        json_agent_uuid = []
        for agent_uuid_item_data in agent_uuid:
            agent_uuid_item = str(agent_uuid_item_data)
            json_agent_uuid.append(agent_uuid_item)

    params["agentUuid"] = json_agent_uuid

    json_start_time_after: str | Unset = UNSET
    if not isinstance(start_time_after, Unset):
        json_start_time_after = start_time_after.isoformat()
    params["startTimeAfter"] = json_start_time_after

    json_start_time_before: str | Unset = UNSET
    if not isinstance(start_time_before, Unset):
        json_start_time_before = start_time_before.isoformat()
    params["startTimeBefore"] = json_start_time_before

    json_sort: str | Unset = UNSET
    if not isinstance(sort, Unset):
        json_sort = sort.value

    params["sort"] = json_sort

    params["query"] = query

    params["limit"] = limit

    json_offset: int | None | Unset
    if isinstance(offset, Unset):
        json_offset = UNSET
    else:
        json_offset = offset
    params["offset"] = json_offset

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/runtime/agent-runs",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AgentRunList | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = AgentRunList.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ErrorResponse.from_dict(response.json())

        return response_401

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AgentRunList | ErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    status: ListAgentRunsStatus | Unset = UNSET,
    agent_uuid: list[UUID] | Unset = UNSET,
    start_time_after: datetime.datetime | Unset = UNSET,
    start_time_before: datetime.datetime | Unset = UNSET,
    sort: ListAgentRunsSort | Unset = ListAgentRunsSort.VALUE_0,
    query: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | None | Unset = 0,
    x_appian_api_version: str,
) -> Response[AgentRunList | ErrorResponse]:
    """List all agent runs

    Args:
        status (ListAgentRunsStatus | Unset):
        agent_uuid (list[UUID] | Unset):
        start_time_after (datetime.datetime | Unset):
        start_time_before (datetime.datetime | Unset):
        sort (ListAgentRunsSort | Unset):  Default: ListAgentRunsSort.VALUE_0.
        query (str | Unset):
        limit (int | Unset):  Default: 50.
        offset (int | None | Unset):  Default: 0.
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentRunList | ErrorResponse]
    """

    kwargs = _get_kwargs(
        status=status,
        agent_uuid=agent_uuid,
        start_time_after=start_time_after,
        start_time_before=start_time_before,
        sort=sort,
        query=query,
        limit=limit,
        offset=offset,
        x_appian_api_version=x_appian_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    status: ListAgentRunsStatus | Unset = UNSET,
    agent_uuid: list[UUID] | Unset = UNSET,
    start_time_after: datetime.datetime | Unset = UNSET,
    start_time_before: datetime.datetime | Unset = UNSET,
    sort: ListAgentRunsSort | Unset = ListAgentRunsSort.VALUE_0,
    query: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | None | Unset = 0,
    x_appian_api_version: str,
) -> AgentRunList | ErrorResponse | None:
    """List all agent runs

    Args:
        status (ListAgentRunsStatus | Unset):
        agent_uuid (list[UUID] | Unset):
        start_time_after (datetime.datetime | Unset):
        start_time_before (datetime.datetime | Unset):
        sort (ListAgentRunsSort | Unset):  Default: ListAgentRunsSort.VALUE_0.
        query (str | Unset):
        limit (int | Unset):  Default: 50.
        offset (int | None | Unset):  Default: 0.
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentRunList | ErrorResponse
    """

    return sync_detailed(
        client=client,
        status=status,
        agent_uuid=agent_uuid,
        start_time_after=start_time_after,
        start_time_before=start_time_before,
        sort=sort,
        query=query,
        limit=limit,
        offset=offset,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    status: ListAgentRunsStatus | Unset = UNSET,
    agent_uuid: list[UUID] | Unset = UNSET,
    start_time_after: datetime.datetime | Unset = UNSET,
    start_time_before: datetime.datetime | Unset = UNSET,
    sort: ListAgentRunsSort | Unset = ListAgentRunsSort.VALUE_0,
    query: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | None | Unset = 0,
    x_appian_api_version: str,
) -> Response[AgentRunList | ErrorResponse]:
    """List all agent runs

    Args:
        status (ListAgentRunsStatus | Unset):
        agent_uuid (list[UUID] | Unset):
        start_time_after (datetime.datetime | Unset):
        start_time_before (datetime.datetime | Unset):
        sort (ListAgentRunsSort | Unset):  Default: ListAgentRunsSort.VALUE_0.
        query (str | Unset):
        limit (int | Unset):  Default: 50.
        offset (int | None | Unset):  Default: 0.
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentRunList | ErrorResponse]
    """

    kwargs = _get_kwargs(
        status=status,
        agent_uuid=agent_uuid,
        start_time_after=start_time_after,
        start_time_before=start_time_before,
        sort=sort,
        query=query,
        limit=limit,
        offset=offset,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    status: ListAgentRunsStatus | Unset = UNSET,
    agent_uuid: list[UUID] | Unset = UNSET,
    start_time_after: datetime.datetime | Unset = UNSET,
    start_time_before: datetime.datetime | Unset = UNSET,
    sort: ListAgentRunsSort | Unset = ListAgentRunsSort.VALUE_0,
    query: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | None | Unset = 0,
    x_appian_api_version: str,
) -> AgentRunList | ErrorResponse | None:
    """List all agent runs

    Args:
        status (ListAgentRunsStatus | Unset):
        agent_uuid (list[UUID] | Unset):
        start_time_after (datetime.datetime | Unset):
        start_time_before (datetime.datetime | Unset):
        sort (ListAgentRunsSort | Unset):  Default: ListAgentRunsSort.VALUE_0.
        query (str | Unset):
        limit (int | Unset):  Default: 50.
        offset (int | None | Unset):  Default: 0.
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentRunList | ErrorResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            status=status,
            agent_uuid=agent_uuid,
            start_time_after=start_time_after,
            start_time_before=start_time_before,
            sort=sort,
            query=query,
            limit=limit,
            offset=offset,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
