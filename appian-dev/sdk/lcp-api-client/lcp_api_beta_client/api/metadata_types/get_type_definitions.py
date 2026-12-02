from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.typed_value import TypedValue
from ...types import UNSET, Response


def _get_kwargs(
    *,
    qname: str,
    x_appian_api_version: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Appian-Api-Version"] = x_appian_api_version

    params: dict[str, Any] = {}

    params["qname"] = qname

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/metadata/types",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | TypedValue | None:
    if response.status_code == 200:
        response_200 = TypedValue.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 404:
        response_404 = ErrorResponse.from_dict(response.json())

        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorResponse | TypedValue]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    qname: str,
    x_appian_api_version: str,
) -> Response[ErrorResponse | TypedValue]:
    """Get type definitions by QName

     Returns the type definition for the given QName, plus all transitively
    referenced types needed to fully describe its structure. Works for
    built-in primitives, customer CDTs, and record types.

    The response body is a TypedValue produced by JsonConverter.toJson()
    with embedSchema. Consumers should read the raw response body as a
    string and pass it to JsonConverter.fromJson(), which automatically
    processes the embedded #s schema. See ARG-0008 for the consumer pattern.

    Args:
        qname (str):
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | TypedValue]
    """

    kwargs = _get_kwargs(
        qname=qname,
        x_appian_api_version=x_appian_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    qname: str,
    x_appian_api_version: str,
) -> ErrorResponse | TypedValue | None:
    """Get type definitions by QName

     Returns the type definition for the given QName, plus all transitively
    referenced types needed to fully describe its structure. Works for
    built-in primitives, customer CDTs, and record types.

    The response body is a TypedValue produced by JsonConverter.toJson()
    with embedSchema. Consumers should read the raw response body as a
    string and pass it to JsonConverter.fromJson(), which automatically
    processes the embedded #s schema. See ARG-0008 for the consumer pattern.

    Args:
        qname (str):
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | TypedValue
    """

    return sync_detailed(
        client=client,
        qname=qname,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    qname: str,
    x_appian_api_version: str,
) -> Response[ErrorResponse | TypedValue]:
    """Get type definitions by QName

     Returns the type definition for the given QName, plus all transitively
    referenced types needed to fully describe its structure. Works for
    built-in primitives, customer CDTs, and record types.

    The response body is a TypedValue produced by JsonConverter.toJson()
    with embedSchema. Consumers should read the raw response body as a
    string and pass it to JsonConverter.fromJson(), which automatically
    processes the embedded #s schema. See ARG-0008 for the consumer pattern.

    Args:
        qname (str):
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | TypedValue]
    """

    kwargs = _get_kwargs(
        qname=qname,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    qname: str,
    x_appian_api_version: str,
) -> ErrorResponse | TypedValue | None:
    """Get type definitions by QName

     Returns the type definition for the given QName, plus all transitively
    referenced types needed to fully describe its structure. Works for
    built-in primitives, customer CDTs, and record types.

    The response body is a TypedValue produced by JsonConverter.toJson()
    with embedSchema. Consumers should read the raw response body as a
    string and pass it to JsonConverter.fromJson(), which automatically
    processes the embedded #s schema. See ARG-0008 for the consumer pattern.

    Args:
        qname (str):
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | TypedValue
    """

    return (
        await asyncio_detailed(
            client=client,
            qname=qname,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
