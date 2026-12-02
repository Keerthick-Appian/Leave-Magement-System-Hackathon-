from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.mcp_feature_state import MCPFeatureState
from ...types import Response


def _get_kwargs(
    *,
    x_appian_api_version: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/configuration/features/mcp",
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | MCPFeatureState | None:
    if response.status_code == 200:
        response_200 = MCPFeatureState.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = ErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ErrorResponse.from_dict(response.json())

        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorResponse | MCPFeatureState]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    x_appian_api_version: str,
) -> Response[ErrorResponse | MCPFeatureState]:
    """Get MCP feature state

     Returns whether the MCP server feature is enabled on this instance and
    which tool categories are active. Used by the MCP server to determine
    what to advertise to connected clients.

    Args:
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | MCPFeatureState]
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
    client: AuthenticatedClient,
    x_appian_api_version: str,
) -> ErrorResponse | MCPFeatureState | None:
    """Get MCP feature state

     Returns whether the MCP server feature is enabled on this instance and
    which tool categories are active. Used by the MCP server to determine
    what to advertise to connected clients.

    Args:
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | MCPFeatureState
    """

    return sync_detailed(
        client=client,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    x_appian_api_version: str,
) -> Response[ErrorResponse | MCPFeatureState]:
    """Get MCP feature state

     Returns whether the MCP server feature is enabled on this instance and
    which tool categories are active. Used by the MCP server to determine
    what to advertise to connected clients.

    Args:
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | MCPFeatureState]
    """

    kwargs = _get_kwargs(
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    x_appian_api_version: str,
) -> ErrorResponse | MCPFeatureState | None:
    """Get MCP feature state

     Returns whether the MCP server feature is enabled on this instance and
    which tool categories are active. Used by the MCP server to determine
    what to advertise to connected clients.

    Args:
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | MCPFeatureState
    """

    return (
        await asyncio_detailed(
            client=client,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
