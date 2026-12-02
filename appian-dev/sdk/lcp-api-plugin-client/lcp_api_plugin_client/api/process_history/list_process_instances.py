from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.list_process_instances_status_filter import ListProcessInstancesStatusFilter
from ...models.paginated_process_instance_list import PaginatedProcessInstanceList
from ...types import UNSET, Response, Unset


def _get_kwargs(
    uuid: str,
    *,
    status_filter: ListProcessInstancesStatusFilter | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    params: dict[str, Any] = {}

    json_status_filter: str | Unset = UNSET
    if not isinstance(status_filter, Unset):
        json_status_filter = status_filter.value

    params["statusFilter"] = json_status_filter

    params["limit"] = limit

    params["offset"] = offset

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/process-models/{uuid}/processes".format(
            uuid=quote(str(uuid), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | PaginatedProcessInstanceList | None:
    if response.status_code == 200:
        response_200 = PaginatedProcessInstanceList.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | PaginatedProcessInstanceList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    uuid: str,
    *,
    client: AuthenticatedClient | Client,
    status_filter: ListProcessInstancesStatusFilter | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | PaginatedProcessInstanceList]:
    """List process instances for a process model

     Retrieves a paginated list of the runtime process instances (process history) started from a process
    model, identified by its UUID. Optionally filter by status.
    Results are sorted newest-first by start time.

    **Implementation**: Backed by ProcessHistoryHandler.listProcessInstances()

    Args:
        uuid (str):
        status_filter (ListProcessInstancesStatusFilter | Unset):
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PaginatedProcessInstanceList]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        status_filter=status_filter,
        limit=limit,
        offset=offset,
        x_appian_api_version=x_appian_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    uuid: str,
    *,
    client: AuthenticatedClient | Client,
    status_filter: ListProcessInstancesStatusFilter | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | PaginatedProcessInstanceList | None:
    """List process instances for a process model

     Retrieves a paginated list of the runtime process instances (process history) started from a process
    model, identified by its UUID. Optionally filter by status.
    Results are sorted newest-first by start time.

    **Implementation**: Backed by ProcessHistoryHandler.listProcessInstances()

    Args:
        uuid (str):
        status_filter (ListProcessInstancesStatusFilter | Unset):
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PaginatedProcessInstanceList
    """

    return sync_detailed(
        uuid=uuid,
        client=client,
        status_filter=status_filter,
        limit=limit,
        offset=offset,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    uuid: str,
    *,
    client: AuthenticatedClient | Client,
    status_filter: ListProcessInstancesStatusFilter | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | PaginatedProcessInstanceList]:
    """List process instances for a process model

     Retrieves a paginated list of the runtime process instances (process history) started from a process
    model, identified by its UUID. Optionally filter by status.
    Results are sorted newest-first by start time.

    **Implementation**: Backed by ProcessHistoryHandler.listProcessInstances()

    Args:
        uuid (str):
        status_filter (ListProcessInstancesStatusFilter | Unset):
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PaginatedProcessInstanceList]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        status_filter=status_filter,
        limit=limit,
        offset=offset,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    uuid: str,
    *,
    client: AuthenticatedClient | Client,
    status_filter: ListProcessInstancesStatusFilter | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | PaginatedProcessInstanceList | None:
    """List process instances for a process model

     Retrieves a paginated list of the runtime process instances (process history) started from a process
    model, identified by its UUID. Optionally filter by status.
    Results are sorted newest-first by start time.

    **Implementation**: Backed by ProcessHistoryHandler.listProcessInstances()

    Args:
        uuid (str):
        status_filter (ListProcessInstancesStatusFilter | Unset):
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PaginatedProcessInstanceList
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            status_filter=status_filter,
            limit=limit,
            offset=offset,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
