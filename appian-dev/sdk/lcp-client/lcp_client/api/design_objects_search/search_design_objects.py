from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.design_object_search_result_list import DesignObjectSearchResultList
from ...models.error_response import ErrorResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    query: str,
    object_type: str | Unset = UNSET,
    capability: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | None | Unset = 0,
    x_appian_api_version: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Appian-Api-Version"] = x_appian_api_version

    params: dict[str, Any] = {}

    params["query"] = query

    params["objectType"] = object_type

    params["capability"] = capability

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
        "url": "/design-objects",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> DesignObjectSearchResultList | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = DesignObjectSearchResultList.from_dict(response.json())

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
) -> Response[DesignObjectSearchResultList | ErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    query: str,
    object_type: str | Unset = UNSET,
    capability: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | None | Unset = 0,
    x_appian_api_version: str,
) -> Response[DesignObjectSearchResultList | ErrorResponse]:
    """Search design objects across types

     Returns design objects across types, filtered by the query, objectType and capability parameters.

    Args:
        query (str):
        object_type (str | Unset):
        capability (str | Unset):
        limit (int | Unset):  Default: 50.
        offset (int | None | Unset):  Default: 0.
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DesignObjectSearchResultList | ErrorResponse]
    """

    kwargs = _get_kwargs(
        query=query,
        object_type=object_type,
        capability=capability,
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
    query: str,
    object_type: str | Unset = UNSET,
    capability: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | None | Unset = 0,
    x_appian_api_version: str,
) -> DesignObjectSearchResultList | ErrorResponse | None:
    """Search design objects across types

     Returns design objects across types, filtered by the query, objectType and capability parameters.

    Args:
        query (str):
        object_type (str | Unset):
        capability (str | Unset):
        limit (int | Unset):  Default: 50.
        offset (int | None | Unset):  Default: 0.
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DesignObjectSearchResultList | ErrorResponse
    """

    return sync_detailed(
        client=client,
        query=query,
        object_type=object_type,
        capability=capability,
        limit=limit,
        offset=offset,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    query: str,
    object_type: str | Unset = UNSET,
    capability: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | None | Unset = 0,
    x_appian_api_version: str,
) -> Response[DesignObjectSearchResultList | ErrorResponse]:
    """Search design objects across types

     Returns design objects across types, filtered by the query, objectType and capability parameters.

    Args:
        query (str):
        object_type (str | Unset):
        capability (str | Unset):
        limit (int | Unset):  Default: 50.
        offset (int | None | Unset):  Default: 0.
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DesignObjectSearchResultList | ErrorResponse]
    """

    kwargs = _get_kwargs(
        query=query,
        object_type=object_type,
        capability=capability,
        limit=limit,
        offset=offset,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    query: str,
    object_type: str | Unset = UNSET,
    capability: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | None | Unset = 0,
    x_appian_api_version: str,
) -> DesignObjectSearchResultList | ErrorResponse | None:
    """Search design objects across types

     Returns design objects across types, filtered by the query, objectType and capability parameters.

    Args:
        query (str):
        object_type (str | Unset):
        capability (str | Unset):
        limit (int | Unset):  Default: 50.
        offset (int | None | Unset):  Default: 0.
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DesignObjectSearchResultList | ErrorResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            query=query,
            object_type=object_type,
            capability=capability,
            limit=limit,
            offset=offset,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
