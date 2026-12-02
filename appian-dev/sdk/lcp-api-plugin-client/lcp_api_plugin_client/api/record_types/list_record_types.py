from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.paginated_record_type_list import PaginatedRecordTypeList
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    uuids: str | Unset = UNSET,
    query: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    params: dict[str, Any] = {}

    params["uuids"] = uuids

    params["query"] = query

    params["limit"] = limit

    params["offset"] = offset

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/record-types",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | PaginatedRecordTypeList | None:
    if response.status_code == 200:
        response_200 = PaginatedRecordTypeList.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | PaginatedRecordTypeList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    uuids: str | Unset = UNSET,
    query: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | PaginatedRecordTypeList]:
    """List record types

     Retrieves detailed metadata for record types. If UUIDs are provided, only those
    specific record types are returned. If no UUIDs are provided, all record types
    in the system are returned. Returns comprehensive information including source
    configuration, field counts, and relationship counts for each record type.

    **Implementation**: Backed by RecordTypeHandler.listRecordTypes()

    **Note**: When no UUIDs are provided, this endpoint returns all record types in the
    system. To filter by application, use the `/applications/{appUuid}/record-types`
    endpoint instead.

    Args:
        uuids (str | Unset):
        query (str | Unset):
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PaginatedRecordTypeList]
    """

    kwargs = _get_kwargs(
        uuids=uuids,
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
    client: AuthenticatedClient | Client,
    uuids: str | Unset = UNSET,
    query: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | PaginatedRecordTypeList | None:
    """List record types

     Retrieves detailed metadata for record types. If UUIDs are provided, only those
    specific record types are returned. If no UUIDs are provided, all record types
    in the system are returned. Returns comprehensive information including source
    configuration, field counts, and relationship counts for each record type.

    **Implementation**: Backed by RecordTypeHandler.listRecordTypes()

    **Note**: When no UUIDs are provided, this endpoint returns all record types in the
    system. To filter by application, use the `/applications/{appUuid}/record-types`
    endpoint instead.

    Args:
        uuids (str | Unset):
        query (str | Unset):
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PaginatedRecordTypeList
    """

    return sync_detailed(
        client=client,
        uuids=uuids,
        query=query,
        limit=limit,
        offset=offset,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    uuids: str | Unset = UNSET,
    query: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | PaginatedRecordTypeList]:
    """List record types

     Retrieves detailed metadata for record types. If UUIDs are provided, only those
    specific record types are returned. If no UUIDs are provided, all record types
    in the system are returned. Returns comprehensive information including source
    configuration, field counts, and relationship counts for each record type.

    **Implementation**: Backed by RecordTypeHandler.listRecordTypes()

    **Note**: When no UUIDs are provided, this endpoint returns all record types in the
    system. To filter by application, use the `/applications/{appUuid}/record-types`
    endpoint instead.

    Args:
        uuids (str | Unset):
        query (str | Unset):
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PaginatedRecordTypeList]
    """

    kwargs = _get_kwargs(
        uuids=uuids,
        query=query,
        limit=limit,
        offset=offset,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    uuids: str | Unset = UNSET,
    query: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | PaginatedRecordTypeList | None:
    """List record types

     Retrieves detailed metadata for record types. If UUIDs are provided, only those
    specific record types are returned. If no UUIDs are provided, all record types
    in the system are returned. Returns comprehensive information including source
    configuration, field counts, and relationship counts for each record type.

    **Implementation**: Backed by RecordTypeHandler.listRecordTypes()

    **Note**: When no UUIDs are provided, this endpoint returns all record types in the
    system. To filter by application, use the `/applications/{appUuid}/record-types`
    endpoint instead.

    Args:
        uuids (str | Unset):
        query (str | Unset):
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PaginatedRecordTypeList
    """

    return (
        await asyncio_detailed(
            client=client,
            uuids=uuids,
            query=query,
            limit=limit,
            offset=offset,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
