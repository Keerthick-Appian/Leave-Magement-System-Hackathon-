from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.site import Site
from ...types import UNSET, Response, Unset


def _get_kwargs(
    uuid: str,
    *,
    version: str | Unset = UNSET,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    params: dict[str, Any] = {}

    params["version"] = version

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/sites/{uuid}".format(
            uuid=quote(str(uuid), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | Site | None:
    if response.status_code == 200:
        response_200 = Site.from_dict(response.json())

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | Site]:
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
    version: str | Unset = UNSET,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | Site]:
    """Get site by UUID

     Retrieves detailed information about a specific Appian Site by its UUID.
    Returns complete site metadata including name, display name, web address identifier,
    description, and application UUID.

    **Implementation**: Backed by SiteHandler.getSite()

    **Note**: The UUID is a standard UUID format (e.g., "abc-123-def-456").

    Args:
        uuid (str):
        version (str | Unset):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Site]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        version=version,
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
    version: str | Unset = UNSET,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | Site | None:
    """Get site by UUID

     Retrieves detailed information about a specific Appian Site by its UUID.
    Returns complete site metadata including name, display name, web address identifier,
    description, and application UUID.

    **Implementation**: Backed by SiteHandler.getSite()

    **Note**: The UUID is a standard UUID format (e.g., "abc-123-def-456").

    Args:
        uuid (str):
        version (str | Unset):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Site
    """

    return sync_detailed(
        uuid=uuid,
        client=client,
        version=version,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    uuid: str,
    *,
    client: AuthenticatedClient | Client,
    version: str | Unset = UNSET,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | Site]:
    """Get site by UUID

     Retrieves detailed information about a specific Appian Site by its UUID.
    Returns complete site metadata including name, display name, web address identifier,
    description, and application UUID.

    **Implementation**: Backed by SiteHandler.getSite()

    **Note**: The UUID is a standard UUID format (e.g., "abc-123-def-456").

    Args:
        uuid (str):
        version (str | Unset):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Site]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        version=version,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    uuid: str,
    *,
    client: AuthenticatedClient | Client,
    version: str | Unset = UNSET,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | Site | None:
    """Get site by UUID

     Retrieves detailed information about a specific Appian Site by its UUID.
    Returns complete site metadata including name, display name, web address identifier,
    description, and application UUID.

    **Implementation**: Backed by SiteHandler.getSite()

    **Note**: The UUID is a standard UUID format (e.g., "abc-123-def-456").

    Args:
        uuid (str):
        version (str | Unset):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Site
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            version=version,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
