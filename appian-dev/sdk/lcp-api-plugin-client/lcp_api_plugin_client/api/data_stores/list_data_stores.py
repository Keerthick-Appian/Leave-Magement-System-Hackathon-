from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.paginated_data_store_list import PaginatedDataStoreList
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    query: str | Unset = UNSET,
    published_only: bool | Unset = False,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    params: dict[str, Any] = {}

    params["query"] = query

    params["publishedOnly"] = published_only

    params["limit"] = limit

    params["offset"] = offset

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/data-stores",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | PaginatedDataStoreList | None:
    if response.status_code == 200:
        response_200 = PaginatedDataStoreList.from_dict(response.json())

        return response_200

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | PaginatedDataStoreList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    query: str | Unset = UNSET,
    published_only: bool | Unset = False,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | PaginatedDataStoreList]:
    """List all data stores

     Retrieves a paginated list of the data stores in the environment.

    Each item reports ``entityCount`` rather than the entities themselves, because resolving an entity's
    type reference costs a type-service lookup per entity. Use GET /data-stores/{uuid} for the entities
    of one store.

    The full set is read to satisfy one page and then sorted by name, so ``total`` is a true count
    rather than a fetch cap, and ``offset`` is meaningful.

    **Implementation**: Backed by DataStoreHandler.listDataStores()

    Args:
        query (str | Unset):
        published_only (bool | Unset):  Default: False.
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PaginatedDataStoreList]
    """

    kwargs = _get_kwargs(
        query=query,
        published_only=published_only,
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
    query: str | Unset = UNSET,
    published_only: bool | Unset = False,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | PaginatedDataStoreList | None:
    """List all data stores

     Retrieves a paginated list of the data stores in the environment.

    Each item reports ``entityCount`` rather than the entities themselves, because resolving an entity's
    type reference costs a type-service lookup per entity. Use GET /data-stores/{uuid} for the entities
    of one store.

    The full set is read to satisfy one page and then sorted by name, so ``total`` is a true count
    rather than a fetch cap, and ``offset`` is meaningful.

    **Implementation**: Backed by DataStoreHandler.listDataStores()

    Args:
        query (str | Unset):
        published_only (bool | Unset):  Default: False.
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PaginatedDataStoreList
    """

    return sync_detailed(
        client=client,
        query=query,
        published_only=published_only,
        limit=limit,
        offset=offset,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    query: str | Unset = UNSET,
    published_only: bool | Unset = False,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | PaginatedDataStoreList]:
    """List all data stores

     Retrieves a paginated list of the data stores in the environment.

    Each item reports ``entityCount`` rather than the entities themselves, because resolving an entity's
    type reference costs a type-service lookup per entity. Use GET /data-stores/{uuid} for the entities
    of one store.

    The full set is read to satisfy one page and then sorted by name, so ``total`` is a true count
    rather than a fetch cap, and ``offset`` is meaningful.

    **Implementation**: Backed by DataStoreHandler.listDataStores()

    Args:
        query (str | Unset):
        published_only (bool | Unset):  Default: False.
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PaginatedDataStoreList]
    """

    kwargs = _get_kwargs(
        query=query,
        published_only=published_only,
        limit=limit,
        offset=offset,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    query: str | Unset = UNSET,
    published_only: bool | Unset = False,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | PaginatedDataStoreList | None:
    """List all data stores

     Retrieves a paginated list of the data stores in the environment.

    Each item reports ``entityCount`` rather than the entities themselves, because resolving an entity's
    type reference costs a type-service lookup per entity. Use GET /data-stores/{uuid} for the entities
    of one store.

    The full set is read to satisfy one page and then sorted by name, so ``total`` is a true count
    rather than a fetch cap, and ``offset`` is meaningful.

    **Implementation**: Backed by DataStoreHandler.listDataStores()

    Args:
        query (str | Unset):
        published_only (bool | Unset):  Default: False.
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PaginatedDataStoreList
    """

    return (
        await asyncio_detailed(
            client=client,
            query=query,
            published_only=published_only,
            limit=limit,
            offset=offset,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
