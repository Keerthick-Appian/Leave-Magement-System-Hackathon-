from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.dashboard_filter import DashboardFilter
from ...models.error_response import ErrorResponse
from ...types import Response


def _get_kwargs(
    appian_id: str,
    *,
    x_appian_api_version: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/design-objects/dashboards/{appian_id}/filters".format(
            appian_id=quote(str(appian_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | list[DashboardFilter] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = DashboardFilter.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

    if response.status_code == 401:
        response_401 = ErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ErrorResponse.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = ErrorResponse.from_dict(response.json())

        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorResponse | list[DashboardFilter]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    appian_id: str,
    *,
    client: AuthenticatedClient,
    x_appian_api_version: str,
) -> Response[ErrorResponse | list[DashboardFilter]]:
    """Get dashboard filters

    Args:
        appian_id (str):
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | list[DashboardFilter]]
    """

    kwargs = _get_kwargs(
        appian_id=appian_id,
        x_appian_api_version=x_appian_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    appian_id: str,
    *,
    client: AuthenticatedClient,
    x_appian_api_version: str,
) -> ErrorResponse | list[DashboardFilter] | None:
    """Get dashboard filters

    Args:
        appian_id (str):
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | list[DashboardFilter]
    """

    return sync_detailed(
        appian_id=appian_id,
        client=client,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    appian_id: str,
    *,
    client: AuthenticatedClient,
    x_appian_api_version: str,
) -> Response[ErrorResponse | list[DashboardFilter]]:
    """Get dashboard filters

    Args:
        appian_id (str):
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | list[DashboardFilter]]
    """

    kwargs = _get_kwargs(
        appian_id=appian_id,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    appian_id: str,
    *,
    client: AuthenticatedClient,
    x_appian_api_version: str,
) -> ErrorResponse | list[DashboardFilter] | None:
    """Get dashboard filters

    Args:
        appian_id (str):
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | list[DashboardFilter]
    """

    return (
        await asyncio_detailed(
            appian_id=appian_id,
            client=client,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
