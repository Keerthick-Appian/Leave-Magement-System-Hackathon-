from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.list_record_types_capabilities import ListRecordTypesCapabilities
from ...models.record_type_list import RecordTypeList
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    name: str | Unset = UNSET,
    capabilities: ListRecordTypesCapabilities | Unset = UNSET,
    sql_name: str | Unset = UNSET,
    application_id: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | None | Unset = 0,
    expand: str | Unset = UNSET,
    uuids: str | Unset = UNSET,
    x_appian_api_version: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Appian-Api-Version"] = x_appian_api_version

    params: dict[str, Any] = {}

    params["name"] = name

    json_capabilities: str | Unset = UNSET
    if not isinstance(capabilities, Unset):
        json_capabilities = capabilities.value

    params["capabilities"] = json_capabilities

    params["sqlName"] = sql_name

    params["applicationId"] = application_id

    params["limit"] = limit

    json_offset: int | None | Unset
    if isinstance(offset, Unset):
        json_offset = UNSET
    else:
        json_offset = offset
    params["offset"] = json_offset

    params["expand"] = expand

    params["uuids"] = uuids

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/design-objects/record-types",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | RecordTypeList | None:
    if response.status_code == 200:
        response_200 = RecordTypeList.from_dict(response.json())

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
) -> Response[ErrorResponse | RecordTypeList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    name: str | Unset = UNSET,
    capabilities: ListRecordTypesCapabilities | Unset = UNSET,
    sql_name: str | Unset = UNSET,
    application_id: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | None | Unset = 0,
    expand: str | Unset = UNSET,
    uuids: str | Unset = UNSET,
    x_appian_api_version: str,
) -> Response[ErrorResponse | RecordTypeList]:
    """List all record types

     Returns a paginated list of record types.

    Args:
        name (str | Unset):
        capabilities (ListRecordTypesCapabilities | Unset):
        sql_name (str | Unset):
        application_id (str | Unset):
        limit (int | Unset):  Default: 50.
        offset (int | None | Unset):  Default: 0.
        expand (str | Unset):
        uuids (str | Unset):
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | RecordTypeList]
    """

    kwargs = _get_kwargs(
        name=name,
        capabilities=capabilities,
        sql_name=sql_name,
        application_id=application_id,
        limit=limit,
        offset=offset,
        expand=expand,
        uuids=uuids,
        x_appian_api_version=x_appian_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    name: str | Unset = UNSET,
    capabilities: ListRecordTypesCapabilities | Unset = UNSET,
    sql_name: str | Unset = UNSET,
    application_id: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | None | Unset = 0,
    expand: str | Unset = UNSET,
    uuids: str | Unset = UNSET,
    x_appian_api_version: str,
) -> ErrorResponse | RecordTypeList | None:
    """List all record types

     Returns a paginated list of record types.

    Args:
        name (str | Unset):
        capabilities (ListRecordTypesCapabilities | Unset):
        sql_name (str | Unset):
        application_id (str | Unset):
        limit (int | Unset):  Default: 50.
        offset (int | None | Unset):  Default: 0.
        expand (str | Unset):
        uuids (str | Unset):
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | RecordTypeList
    """

    return sync_detailed(
        client=client,
        name=name,
        capabilities=capabilities,
        sql_name=sql_name,
        application_id=application_id,
        limit=limit,
        offset=offset,
        expand=expand,
        uuids=uuids,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    name: str | Unset = UNSET,
    capabilities: ListRecordTypesCapabilities | Unset = UNSET,
    sql_name: str | Unset = UNSET,
    application_id: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | None | Unset = 0,
    expand: str | Unset = UNSET,
    uuids: str | Unset = UNSET,
    x_appian_api_version: str,
) -> Response[ErrorResponse | RecordTypeList]:
    """List all record types

     Returns a paginated list of record types.

    Args:
        name (str | Unset):
        capabilities (ListRecordTypesCapabilities | Unset):
        sql_name (str | Unset):
        application_id (str | Unset):
        limit (int | Unset):  Default: 50.
        offset (int | None | Unset):  Default: 0.
        expand (str | Unset):
        uuids (str | Unset):
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | RecordTypeList]
    """

    kwargs = _get_kwargs(
        name=name,
        capabilities=capabilities,
        sql_name=sql_name,
        application_id=application_id,
        limit=limit,
        offset=offset,
        expand=expand,
        uuids=uuids,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    name: str | Unset = UNSET,
    capabilities: ListRecordTypesCapabilities | Unset = UNSET,
    sql_name: str | Unset = UNSET,
    application_id: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | None | Unset = 0,
    expand: str | Unset = UNSET,
    uuids: str | Unset = UNSET,
    x_appian_api_version: str,
) -> ErrorResponse | RecordTypeList | None:
    """List all record types

     Returns a paginated list of record types.

    Args:
        name (str | Unset):
        capabilities (ListRecordTypesCapabilities | Unset):
        sql_name (str | Unset):
        application_id (str | Unset):
        limit (int | Unset):  Default: 50.
        offset (int | None | Unset):  Default: 0.
        expand (str | Unset):
        uuids (str | Unset):
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | RecordTypeList
    """

    return (
        await asyncio_detailed(
            client=client,
            name=name,
            capabilities=capabilities,
            sql_name=sql_name,
            application_id=application_id,
            limit=limit,
            offset=offset,
            expand=expand,
            uuids=uuids,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
