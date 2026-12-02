from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.paginated_group_list import PaginatedGroupList
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    query: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    params: dict[str, Any] = {}

    params["query"] = query

    params["limit"] = limit

    params["offset"] = offset

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/groups",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | PaginatedGroupList | None:
    if response.status_code == 200:
        response_200 = PaginatedGroupList.from_dict(response.json())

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
) -> Response[Error | PaginatedGroupList]:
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
    limit: int | Unset = 50,
    offset: int | Unset = 0,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | PaginatedGroupList]:
    """List groups

     Retrieves a paginated list of groups in the Appian system with optional search filtering.
    Groups are collections of users used for security and access control. This function provides
    comprehensive group metadata including name, description, type, and membership information.

    The search parameter applies a case-insensitive "contains" match against the group name.
    Empty or null search returns all groups.

    **Implementation**: Backed by GroupHandler.listGroups()

    **Implementation Details**:
    - Uses GroupService.findGroupsPaging() so search and pagination are performed by the
    datastore rather than in memory
    - A query is translated to a GroupSearch with a case-insensitive CONTAINS operator on the
    group name
    - offset/limit map directly to the paging startIndex/batchSize; the total count comes from
    ResultPage.getAvailableItems()

    Args:
        query (str | Unset):
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PaginatedGroupList]
    """

    kwargs = _get_kwargs(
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
    query: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | PaginatedGroupList | None:
    """List groups

     Retrieves a paginated list of groups in the Appian system with optional search filtering.
    Groups are collections of users used for security and access control. This function provides
    comprehensive group metadata including name, description, type, and membership information.

    The search parameter applies a case-insensitive "contains" match against the group name.
    Empty or null search returns all groups.

    **Implementation**: Backed by GroupHandler.listGroups()

    **Implementation Details**:
    - Uses GroupService.findGroupsPaging() so search and pagination are performed by the
    datastore rather than in memory
    - A query is translated to a GroupSearch with a case-insensitive CONTAINS operator on the
    group name
    - offset/limit map directly to the paging startIndex/batchSize; the total count comes from
    ResultPage.getAvailableItems()

    Args:
        query (str | Unset):
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PaginatedGroupList
    """

    return sync_detailed(
        client=client,
        query=query,
        limit=limit,
        offset=offset,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    query: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | PaginatedGroupList]:
    """List groups

     Retrieves a paginated list of groups in the Appian system with optional search filtering.
    Groups are collections of users used for security and access control. This function provides
    comprehensive group metadata including name, description, type, and membership information.

    The search parameter applies a case-insensitive "contains" match against the group name.
    Empty or null search returns all groups.

    **Implementation**: Backed by GroupHandler.listGroups()

    **Implementation Details**:
    - Uses GroupService.findGroupsPaging() so search and pagination are performed by the
    datastore rather than in memory
    - A query is translated to a GroupSearch with a case-insensitive CONTAINS operator on the
    group name
    - offset/limit map directly to the paging startIndex/batchSize; the total count comes from
    ResultPage.getAvailableItems()

    Args:
        query (str | Unset):
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PaginatedGroupList]
    """

    kwargs = _get_kwargs(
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
    query: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | PaginatedGroupList | None:
    """List groups

     Retrieves a paginated list of groups in the Appian system with optional search filtering.
    Groups are collections of users used for security and access control. This function provides
    comprehensive group metadata including name, description, type, and membership information.

    The search parameter applies a case-insensitive "contains" match against the group name.
    Empty or null search returns all groups.

    **Implementation**: Backed by GroupHandler.listGroups()

    **Implementation Details**:
    - Uses GroupService.findGroupsPaging() so search and pagination are performed by the
    datastore rather than in memory
    - A query is translated to a GroupSearch with a case-insensitive CONTAINS operator on the
    group name
    - offset/limit map directly to the paging startIndex/batchSize; the total count comes from
    ResultPage.getAvailableItems()

    Args:
        query (str | Unset):
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PaginatedGroupList
    """

    return (
        await asyncio_detailed(
            client=client,
            query=query,
            limit=limit,
            offset=offset,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
