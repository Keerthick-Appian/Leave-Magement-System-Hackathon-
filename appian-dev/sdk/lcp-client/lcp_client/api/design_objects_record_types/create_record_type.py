from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.record_type_design_object import RecordTypeDesignObject
from ...types import Response


def _get_kwargs(
    *,
    body: RecordTypeDesignObject,
    x_appian_api_version: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/design-objects/record-types",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | RecordTypeDesignObject | None:
    if response.status_code == 201:
        response_201 = RecordTypeDesignObject.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 409:
        response_409 = ErrorResponse.from_dict(response.json())

        return response_409

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorResponse | RecordTypeDesignObject]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: RecordTypeDesignObject,
    x_appian_api_version: str,
) -> Response[ErrorResponse | RecordTypeDesignObject]:
    """Create a new record type

    Args:
        x_appian_api_version (str):  Example: 2026-01-08.
        body (RecordTypeDesignObject): A Record Type defines a business entity with fields,
            relationships, and views.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | RecordTypeDesignObject]
    """

    kwargs = _get_kwargs(
        body=body,
        x_appian_api_version=x_appian_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: RecordTypeDesignObject,
    x_appian_api_version: str,
) -> ErrorResponse | RecordTypeDesignObject | None:
    """Create a new record type

    Args:
        x_appian_api_version (str):  Example: 2026-01-08.
        body (RecordTypeDesignObject): A Record Type defines a business entity with fields,
            relationships, and views.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | RecordTypeDesignObject
    """

    return sync_detailed(
        client=client,
        body=body,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: RecordTypeDesignObject,
    x_appian_api_version: str,
) -> Response[ErrorResponse | RecordTypeDesignObject]:
    """Create a new record type

    Args:
        x_appian_api_version (str):  Example: 2026-01-08.
        body (RecordTypeDesignObject): A Record Type defines a business entity with fields,
            relationships, and views.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | RecordTypeDesignObject]
    """

    kwargs = _get_kwargs(
        body=body,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: RecordTypeDesignObject,
    x_appian_api_version: str,
) -> ErrorResponse | RecordTypeDesignObject | None:
    """Create a new record type

    Args:
        x_appian_api_version (str):  Example: 2026-01-08.
        body (RecordTypeDesignObject): A Record Type defines a business entity with fields,
            relationships, and views.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | RecordTypeDesignObject
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
