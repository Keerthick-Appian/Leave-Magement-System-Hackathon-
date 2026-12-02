import datetime
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.paginated_design_object_list import PaginatedDesignObjectList
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    types: str | Unset = UNSET,
    query: str | Unset = UNSET,
    last_modified_by: str | Unset = UNSET,
    last_modified_from: datetime.date | Unset = UNSET,
    last_modified_to: datetime.date | Unset = UNSET,
    app_uuid: str | Unset = UNSET,
    limit: int | Unset = 25,
    offset: int | Unset = 0,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    params: dict[str, Any] = {}

    params["types"] = types

    params["query"] = query

    params["lastModifiedBy"] = last_modified_by

    json_last_modified_from: str | Unset = UNSET
    if not isinstance(last_modified_from, Unset):
        json_last_modified_from = last_modified_from.isoformat()
    params["lastModifiedFrom"] = json_last_modified_from

    json_last_modified_to: str | Unset = UNSET
    if not isinstance(last_modified_to, Unset):
        json_last_modified_to = last_modified_to.isoformat()
    params["lastModifiedTo"] = json_last_modified_to

    params["appUuid"] = app_uuid

    params["limit"] = limit

    params["offset"] = offset

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/objects",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | PaginatedDesignObjectList | None:
    if response.status_code == 200:
        response_200 = PaginatedDesignObjectList.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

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
) -> Response[Error | PaginatedDesignObjectList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    types: str | Unset = UNSET,
    query: str | Unset = UNSET,
    last_modified_by: str | Unset = UNSET,
    last_modified_from: datetime.date | Unset = UNSET,
    last_modified_to: datetime.date | Unset = UNSET,
    app_uuid: str | Unset = UNSET,
    limit: int | Unset = 25,
    offset: int | Unset = 0,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | PaginatedDesignObjectList]:
    """List design objects

     Lists design objects across applications, mirroring the Appian Designer "All Objects" view. Supports
    filtering by object type, last-modified user, last-modified date range, a name/description search,
    and (optionally) a single application. Results are ordered most-recently-modified first, matching
    the Designer grid's default.

    Args:
        types (str | Unset):
        query (str | Unset):
        last_modified_by (str | Unset):
        last_modified_from (datetime.date | Unset):
        last_modified_to (datetime.date | Unset):
        app_uuid (str | Unset):
        limit (int | Unset):  Default: 25.
        offset (int | Unset):  Default: 0.
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PaginatedDesignObjectList]
    """

    kwargs = _get_kwargs(
        types=types,
        query=query,
        last_modified_by=last_modified_by,
        last_modified_from=last_modified_from,
        last_modified_to=last_modified_to,
        app_uuid=app_uuid,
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
    types: str | Unset = UNSET,
    query: str | Unset = UNSET,
    last_modified_by: str | Unset = UNSET,
    last_modified_from: datetime.date | Unset = UNSET,
    last_modified_to: datetime.date | Unset = UNSET,
    app_uuid: str | Unset = UNSET,
    limit: int | Unset = 25,
    offset: int | Unset = 0,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | PaginatedDesignObjectList | None:
    """List design objects

     Lists design objects across applications, mirroring the Appian Designer "All Objects" view. Supports
    filtering by object type, last-modified user, last-modified date range, a name/description search,
    and (optionally) a single application. Results are ordered most-recently-modified first, matching
    the Designer grid's default.

    Args:
        types (str | Unset):
        query (str | Unset):
        last_modified_by (str | Unset):
        last_modified_from (datetime.date | Unset):
        last_modified_to (datetime.date | Unset):
        app_uuid (str | Unset):
        limit (int | Unset):  Default: 25.
        offset (int | Unset):  Default: 0.
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PaginatedDesignObjectList
    """

    return sync_detailed(
        client=client,
        types=types,
        query=query,
        last_modified_by=last_modified_by,
        last_modified_from=last_modified_from,
        last_modified_to=last_modified_to,
        app_uuid=app_uuid,
        limit=limit,
        offset=offset,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    types: str | Unset = UNSET,
    query: str | Unset = UNSET,
    last_modified_by: str | Unset = UNSET,
    last_modified_from: datetime.date | Unset = UNSET,
    last_modified_to: datetime.date | Unset = UNSET,
    app_uuid: str | Unset = UNSET,
    limit: int | Unset = 25,
    offset: int | Unset = 0,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | PaginatedDesignObjectList]:
    """List design objects

     Lists design objects across applications, mirroring the Appian Designer "All Objects" view. Supports
    filtering by object type, last-modified user, last-modified date range, a name/description search,
    and (optionally) a single application. Results are ordered most-recently-modified first, matching
    the Designer grid's default.

    Args:
        types (str | Unset):
        query (str | Unset):
        last_modified_by (str | Unset):
        last_modified_from (datetime.date | Unset):
        last_modified_to (datetime.date | Unset):
        app_uuid (str | Unset):
        limit (int | Unset):  Default: 25.
        offset (int | Unset):  Default: 0.
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PaginatedDesignObjectList]
    """

    kwargs = _get_kwargs(
        types=types,
        query=query,
        last_modified_by=last_modified_by,
        last_modified_from=last_modified_from,
        last_modified_to=last_modified_to,
        app_uuid=app_uuid,
        limit=limit,
        offset=offset,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    types: str | Unset = UNSET,
    query: str | Unset = UNSET,
    last_modified_by: str | Unset = UNSET,
    last_modified_from: datetime.date | Unset = UNSET,
    last_modified_to: datetime.date | Unset = UNSET,
    app_uuid: str | Unset = UNSET,
    limit: int | Unset = 25,
    offset: int | Unset = 0,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | PaginatedDesignObjectList | None:
    """List design objects

     Lists design objects across applications, mirroring the Appian Designer "All Objects" view. Supports
    filtering by object type, last-modified user, last-modified date range, a name/description search,
    and (optionally) a single application. Results are ordered most-recently-modified first, matching
    the Designer grid's default.

    Args:
        types (str | Unset):
        query (str | Unset):
        last_modified_by (str | Unset):
        last_modified_from (datetime.date | Unset):
        last_modified_to (datetime.date | Unset):
        app_uuid (str | Unset):
        limit (int | Unset):  Default: 25.
        offset (int | Unset):  Default: 0.
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PaginatedDesignObjectList
    """

    return (
        await asyncio_detailed(
            client=client,
            types=types,
            query=query,
            last_modified_by=last_modified_by,
            last_modified_from=last_modified_from,
            last_modified_to=last_modified_to,
            app_uuid=app_uuid,
            limit=limit,
            offset=offset,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
