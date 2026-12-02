from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    uuid: str,
    *,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    params: dict[str, Any] = {}

    params["limit"] = limit

    params["offset"] = offset

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/record-types/{uuid}/data".format(
            uuid=quote(str(uuid), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | str | None:
    if response.status_code == 200:
        response_200 = response.text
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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | str]:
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
    limit: int | Unset = 50,
    offset: int | Unset = 0,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | str]:
    """List record data

     Retrieves paginated record data from the specified record type as CSV.
    The response body is RFC 4180 CSV with field names as column headers.
    Pagination metadata is returned via custom response headers.

    Rows are returned in ascending order of the record type's identifier field, so successive pages
    partition the table: page N+1 continues where page N ended, with no row repeated and none skipped. A
    record type with no identifier field — a CDT-backed one, for instance — has no such guarantee, and a
    caller reading it whole must not assume that successive pages are disjoint.

    Read the whole table by paging until the rows returned are fewer than the limit, or until offset +
    limit reaches X-Total-Count.

    Args:
        uuid (str):
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | str]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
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
    limit: int | Unset = 50,
    offset: int | Unset = 0,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | str | None:
    """List record data

     Retrieves paginated record data from the specified record type as CSV.
    The response body is RFC 4180 CSV with field names as column headers.
    Pagination metadata is returned via custom response headers.

    Rows are returned in ascending order of the record type's identifier field, so successive pages
    partition the table: page N+1 continues where page N ended, with no row repeated and none skipped. A
    record type with no identifier field — a CDT-backed one, for instance — has no such guarantee, and a
    caller reading it whole must not assume that successive pages are disjoint.

    Read the whole table by paging until the rows returned are fewer than the limit, or until offset +
    limit reaches X-Total-Count.

    Args:
        uuid (str):
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | str
    """

    return sync_detailed(
        uuid=uuid,
        client=client,
        limit=limit,
        offset=offset,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    uuid: str,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | str]:
    """List record data

     Retrieves paginated record data from the specified record type as CSV.
    The response body is RFC 4180 CSV with field names as column headers.
    Pagination metadata is returned via custom response headers.

    Rows are returned in ascending order of the record type's identifier field, so successive pages
    partition the table: page N+1 continues where page N ended, with no row repeated and none skipped. A
    record type with no identifier field — a CDT-backed one, for instance — has no such guarantee, and a
    caller reading it whole must not assume that successive pages are disjoint.

    Read the whole table by paging until the rows returned are fewer than the limit, or until offset +
    limit reaches X-Total-Count.

    Args:
        uuid (str):
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | str]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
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
    limit: int | Unset = 50,
    offset: int | Unset = 0,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | str | None:
    """List record data

     Retrieves paginated record data from the specified record type as CSV.
    The response body is RFC 4180 CSV with field names as column headers.
    Pagination metadata is returned via custom response headers.

    Rows are returned in ascending order of the record type's identifier field, so successive pages
    partition the table: page N+1 continues where page N ended, with no row repeated and none skipped. A
    record type with no identifier field — a CDT-backed one, for instance — has no such guarantee, and a
    caller reading it whole must not assume that successive pages are disjoint.

    Read the whole table by paging until the rows returned are fewer than the limit, or until offset +
    limit reaches X-Total-Count.

    Args:
        uuid (str):
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | str
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            limit=limit,
            offset=offset,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
