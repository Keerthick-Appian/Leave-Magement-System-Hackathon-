from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.plugin_meta import PluginMeta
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
        "url": "/meta",
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | PluginMeta | None:
    if response.status_code == 200:
        response_200 = PluginMeta.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | PluginMeta]:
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
) -> Response[Error | PluginMeta]:
    """Get plugin identity and build provenance

     Identifies the deployed DevMCP plugin: its name, version, key, the build it came
    from, whether it is the read-only build, and whether a newer version is listed on the
    Appian App Market.

    DevMCP ships as two independently-installed halves — this plugin and a downloaded MCP
    server. Comparing `mcpSrcSha` here against the MCP server's own build stamp detects the
    most common cause of confusing bug reports: the two halves coming from different builds.

    This endpoint takes no required parameters and never will, so a client of any age can
    always ask a plugin of any age to identify itself.

    Args:
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PluginMeta]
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
) -> Error | PluginMeta | None:
    """Get plugin identity and build provenance

     Identifies the deployed DevMCP plugin: its name, version, key, the build it came
    from, whether it is the read-only build, and whether a newer version is listed on the
    Appian App Market.

    DevMCP ships as two independently-installed halves — this plugin and a downloaded MCP
    server. Comparing `mcpSrcSha` here against the MCP server's own build stamp detects the
    most common cause of confusing bug reports: the two halves coming from different builds.

    This endpoint takes no required parameters and never will, so a client of any age can
    always ask a plugin of any age to identify itself.

    Args:
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PluginMeta
    """

    return sync_detailed(
        client=client,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | PluginMeta]:
    """Get plugin identity and build provenance

     Identifies the deployed DevMCP plugin: its name, version, key, the build it came
    from, whether it is the read-only build, and whether a newer version is listed on the
    Appian App Market.

    DevMCP ships as two independently-installed halves — this plugin and a downloaded MCP
    server. Comparing `mcpSrcSha` here against the MCP server's own build stamp detects the
    most common cause of confusing bug reports: the two halves coming from different builds.

    This endpoint takes no required parameters and never will, so a client of any age can
    always ask a plugin of any age to identify itself.

    Args:
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PluginMeta]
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
) -> Error | PluginMeta | None:
    """Get plugin identity and build provenance

     Identifies the deployed DevMCP plugin: its name, version, key, the build it came
    from, whether it is the read-only build, and whether a newer version is listed on the
    Appian App Market.

    DevMCP ships as two independently-installed halves — this plugin and a downloaded MCP
    server. Comparing `mcpSrcSha` here against the MCP server's own build stamp detects the
    most common cause of confusing bug reports: the two halves coming from different builds.

    This endpoint takes no required parameters and never will, so a client of any age can
    always ask a plugin of any age to identify itself.

    Args:
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PluginMeta
    """

    return (
        await asyncio_detailed(
            client=client,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
