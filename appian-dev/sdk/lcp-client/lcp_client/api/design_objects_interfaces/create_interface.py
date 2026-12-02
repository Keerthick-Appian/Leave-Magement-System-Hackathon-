from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.create_interface_request import CreateInterfaceRequest
from ...models.error_response import ErrorResponse
from ...models.interface_design_object import InterfaceDesignObject
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: CreateInterfaceRequest,
    auto_format: bool | Unset = True,
    x_appian_api_version: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Appian-Api-Version"] = x_appian_api_version

    params: dict[str, Any] = {}

    params["autoFormat"] = auto_format

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/design-objects/interfaces",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | InterfaceDesignObject | None:
    if response.status_code == 201:
        response_201 = InterfaceDesignObject.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ErrorResponse.from_dict(response.json())

        return response_403

    if response.status_code == 409:
        response_409 = ErrorResponse.from_dict(response.json())

        return response_409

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
    *,
    client: AuthenticatedClient,
    body: CreateInterfaceRequest,
    auto_format: bool | Unset = True,
    x_appian_api_version: str,
) -> Response[ErrorResponse | InterfaceDesignObject]:
    """Create a new interface

    Args:
        auto_format (bool | Unset):  Default: True.
        x_appian_api_version (str):  Example: 2026-01-08.
        body (CreateInterfaceRequest): Schema for creating a new interface (omits server-managed
            appianId field)

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | InterfaceDesignObject]
    """

    kwargs = _get_kwargs(
        body=body,
        auto_format=auto_format,
        x_appian_api_version=x_appian_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: CreateInterfaceRequest,
    auto_format: bool | Unset = True,
    x_appian_api_version: str,
) -> ErrorResponse | InterfaceDesignObject | None:
    """Create a new interface

    Args:
        auto_format (bool | Unset):  Default: True.
        x_appian_api_version (str):  Example: 2026-01-08.
        body (CreateInterfaceRequest): Schema for creating a new interface (omits server-managed
            appianId field)

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | InterfaceDesignObject
    """

    return sync_detailed(
        client=client,
        body=body,
        auto_format=auto_format,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateInterfaceRequest,
    auto_format: bool | Unset = True,
    x_appian_api_version: str,
) -> Response[ErrorResponse | InterfaceDesignObject]:
    """Create a new interface

    Args:
        auto_format (bool | Unset):  Default: True.
        x_appian_api_version (str):  Example: 2026-01-08.
        body (CreateInterfaceRequest): Schema for creating a new interface (omits server-managed
            appianId field)

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | InterfaceDesignObject]
    """

    kwargs = _get_kwargs(
        body=body,
        auto_format=auto_format,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: CreateInterfaceRequest,
    auto_format: bool | Unset = True,
    x_appian_api_version: str,
) -> ErrorResponse | InterfaceDesignObject | None:
    """Create a new interface

    Args:
        auto_format (bool | Unset):  Default: True.
        x_appian_api_version (str):  Example: 2026-01-08.
        body (CreateInterfaceRequest): Schema for creating a new interface (omits server-managed
            appianId field)

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | InterfaceDesignObject
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            auto_format=auto_format,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
