from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.list_releases_response_200 import ListReleasesResponse200
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    is_active: bool | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["isActive"] = is_active

    params["limit"] = limit

    params["offset"] = offset

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/releases",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ListReleasesResponse200 | None:
    if response.status_code == 200:
        response_200 = ListReleasesResponse200.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ListReleasesResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    is_active: bool | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
) -> Response[ListReleasesResponse200]:
    """List releases

     Per-release fields mirror the public Release Details REST API (GET /deployment-
    management/v3/releases). Response envelope uses the standard Dev MCP pagination shape
    (items/total/limit/offset).

    Args:
        is_active (bool | Unset):
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListReleasesResponse200]
    """

    kwargs = _get_kwargs(
        is_active=is_active,
        limit=limit,
        offset=offset,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    is_active: bool | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
) -> ListReleasesResponse200 | None:
    """List releases

     Per-release fields mirror the public Release Details REST API (GET /deployment-
    management/v3/releases). Response envelope uses the standard Dev MCP pagination shape
    (items/total/limit/offset).

    Args:
        is_active (bool | Unset):
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListReleasesResponse200
    """

    return sync_detailed(
        client=client,
        is_active=is_active,
        limit=limit,
        offset=offset,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    is_active: bool | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
) -> Response[ListReleasesResponse200]:
    """List releases

     Per-release fields mirror the public Release Details REST API (GET /deployment-
    management/v3/releases). Response envelope uses the standard Dev MCP pagination shape
    (items/total/limit/offset).

    Args:
        is_active (bool | Unset):
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListReleasesResponse200]
    """

    kwargs = _get_kwargs(
        is_active=is_active,
        limit=limit,
        offset=offset,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    is_active: bool | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
) -> ListReleasesResponse200 | None:
    """List releases

     Per-release fields mirror the public Release Details REST API (GET /deployment-
    management/v3/releases). Response envelope uses the standard Dev MCP pagination shape
    (items/total/limit/offset).

    Args:
        is_active (bool | Unset):
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListReleasesResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            is_active=is_active,
            limit=limit,
            offset=offset,
        )
    ).parsed
