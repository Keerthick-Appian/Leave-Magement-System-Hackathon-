from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.data_source_list import DataSourceList
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/data-sources",
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> DataSourceList | Error | None:
    if response.status_code == 200:
        response_200 = DataSourceList.from_dict(response.json())

        return response_200

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[DataSourceList | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[DataSourceList | Error]:
    """List the data sources record types can be built on

     Returns the data sources available to record types — the same set `POST /record-types` and `PUT
    /record-types/{uuid}/source` accept for `dataSourceName`.

    Record-type-specific sources (the internal ones Appian creates for its own synced record types) are
    excluded, because they cannot back a new record type.

    **Implementation**: Backed by DataSourceHandler.listDataSources(). Metadata only: no rows are read
    and no SQL is accepted.

    Args:
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DataSourceList | Error]
    """

    kwargs = _get_kwargs(
        x_appian_api_version=x_appian_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    x_appian_api_version: str | Unset = UNSET,
) -> DataSourceList | Error | None:
    """List the data sources record types can be built on

     Returns the data sources available to record types — the same set `POST /record-types` and `PUT
    /record-types/{uuid}/source` accept for `dataSourceName`.

    Record-type-specific sources (the internal ones Appian creates for its own synced record types) are
    excluded, because they cannot back a new record type.

    **Implementation**: Backed by DataSourceHandler.listDataSources(). Metadata only: no rows are read
    and no SQL is accepted.

    Args:
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DataSourceList | Error
    """

    return sync_detailed(
        client=client,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[DataSourceList | Error]:
    """List the data sources record types can be built on

     Returns the data sources available to record types — the same set `POST /record-types` and `PUT
    /record-types/{uuid}/source` accept for `dataSourceName`.

    Record-type-specific sources (the internal ones Appian creates for its own synced record types) are
    excluded, because they cannot back a new record type.

    **Implementation**: Backed by DataSourceHandler.listDataSources(). Metadata only: no rows are read
    and no SQL is accepted.

    Args:
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DataSourceList | Error]
    """

    kwargs = _get_kwargs(
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    x_appian_api_version: str | Unset = UNSET,
) -> DataSourceList | Error | None:
    """List the data sources record types can be built on

     Returns the data sources available to record types — the same set `POST /record-types` and `PUT
    /record-types/{uuid}/source` accept for `dataSourceName`.

    Record-type-specific sources (the internal ones Appian creates for its own synced record types) are
    excluded, because they cannot back a new record type.

    **Implementation**: Backed by DataSourceHandler.listDataSources(). Metadata only: no rows are read
    and no SQL is accepted.

    Args:
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DataSourceList | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
