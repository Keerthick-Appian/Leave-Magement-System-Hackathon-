from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.interface_design_object import InterfaceDesignObject
from ...types import Response


def _get_kwargs(
    appian_id: str,
    version_number: int,
    *,
    x_appian_api_version: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/design-objects/interfaces/{appian_id}/versions/{version_number}".format(
            appian_id=quote(str(appian_id), safe=""),
            version_number=quote(str(version_number), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | InterfaceDesignObject | None:
    if response.status_code == 200:
        response_200 = InterfaceDesignObject.from_dict(response.json())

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
) -> Response[ErrorResponse | InterfaceDesignObject]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    appian_id: str,
    version_number: int,
    *,
    client: AuthenticatedClient,
    x_appian_api_version: str,
) -> Response[ErrorResponse | InterfaceDesignObject]:
    """Get a specific version of an interface

     Retrieve a specific version by number (1-n) or "-1" for latest

    Args:
        appian_id (str):
        version_number (int):
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | InterfaceDesignObject]
    """

    kwargs = _get_kwargs(
        appian_id=appian_id,
        version_number=version_number,
        x_appian_api_version=x_appian_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    appian_id: str,
    version_number: int,
    *,
    client: AuthenticatedClient,
    x_appian_api_version: str,
) -> ErrorResponse | InterfaceDesignObject | None:
    """Get a specific version of an interface

     Retrieve a specific version by number (1-n) or "-1" for latest

    Args:
        appian_id (str):
        version_number (int):
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | InterfaceDesignObject
    """

    return sync_detailed(
        appian_id=appian_id,
        version_number=version_number,
        client=client,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    appian_id: str,
    version_number: int,
    *,
    client: AuthenticatedClient,
    x_appian_api_version: str,
) -> Response[ErrorResponse | InterfaceDesignObject]:
    """Get a specific version of an interface

     Retrieve a specific version by number (1-n) or "-1" for latest

    Args:
        appian_id (str):
        version_number (int):
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | InterfaceDesignObject]
    """

    kwargs = _get_kwargs(
        appian_id=appian_id,
        version_number=version_number,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    appian_id: str,
    version_number: int,
    *,
    client: AuthenticatedClient,
    x_appian_api_version: str,
) -> ErrorResponse | InterfaceDesignObject | None:
    """Get a specific version of an interface

     Retrieve a specific version by number (1-n) or "-1" for latest

    Args:
        appian_id (str):
        version_number (int):
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | InterfaceDesignObject
    """

    return (
        await asyncio_detailed(
            appian_id=appian_id,
            version_number=version_number,
            client=client,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
