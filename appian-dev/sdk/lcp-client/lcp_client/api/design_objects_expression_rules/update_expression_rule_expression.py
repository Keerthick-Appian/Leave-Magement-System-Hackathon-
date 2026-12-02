from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.expression_content import ExpressionContent
from ...types import UNSET, Response, Unset


def _get_kwargs(
    appian_id: str,
    *,
    body: ExpressionContent,
    auto_format: bool | Unset = True,
    x_appian_api_version: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Appian-Api-Version"] = x_appian_api_version

    params: dict[str, Any] = {}

    params["autoFormat"] = auto_format

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/design-objects/expression-rules/{appian_id}/expression".format(
            appian_id=quote(str(appian_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | ExpressionContent | None:
    if response.status_code == 200:
        response_200 = ExpressionContent.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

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
) -> Response[ErrorResponse | ExpressionContent]:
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
    body: ExpressionContent,
    auto_format: bool | Unset = True,
    x_appian_api_version: str,
) -> Response[ErrorResponse | ExpressionContent]:
    """Update the expression of an expression rule

    Args:
        appian_id (str):
        auto_format (bool | Unset):  Default: True.
        x_appian_api_version (str):  Example: 2026-01-08.
        body (ExpressionContent):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | ExpressionContent]
    """

    kwargs = _get_kwargs(
        appian_id=appian_id,
        body=body,
        auto_format=auto_format,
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
    body: ExpressionContent,
    auto_format: bool | Unset = True,
    x_appian_api_version: str,
) -> ErrorResponse | ExpressionContent | None:
    """Update the expression of an expression rule

    Args:
        appian_id (str):
        auto_format (bool | Unset):  Default: True.
        x_appian_api_version (str):  Example: 2026-01-08.
        body (ExpressionContent):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | ExpressionContent
    """

    return sync_detailed(
        appian_id=appian_id,
        client=client,
        body=body,
        auto_format=auto_format,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    appian_id: str,
    *,
    client: AuthenticatedClient,
    body: ExpressionContent,
    auto_format: bool | Unset = True,
    x_appian_api_version: str,
) -> Response[ErrorResponse | ExpressionContent]:
    """Update the expression of an expression rule

    Args:
        appian_id (str):
        auto_format (bool | Unset):  Default: True.
        x_appian_api_version (str):  Example: 2026-01-08.
        body (ExpressionContent):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | ExpressionContent]
    """

    kwargs = _get_kwargs(
        appian_id=appian_id,
        body=body,
        auto_format=auto_format,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    appian_id: str,
    *,
    client: AuthenticatedClient,
    body: ExpressionContent,
    auto_format: bool | Unset = True,
    x_appian_api_version: str,
) -> ErrorResponse | ExpressionContent | None:
    """Update the expression of an expression rule

    Args:
        appian_id (str):
        auto_format (bool | Unset):  Default: True.
        x_appian_api_version (str):  Example: 2026-01-08.
        body (ExpressionContent):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | ExpressionContent
    """

    return (
        await asyncio_detailed(
            appian_id=appian_id,
            client=client,
            body=body,
            auto_format=auto_format,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
