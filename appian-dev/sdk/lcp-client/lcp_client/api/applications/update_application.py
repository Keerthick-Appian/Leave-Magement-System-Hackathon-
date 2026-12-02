from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.application import Application
from ...models.application_write import ApplicationWrite
from ...models.error_response import ErrorResponse
from ...types import Response


def _get_kwargs(
    application_id: str,
    *,
    body: ApplicationWrite,
    x_appian_api_version: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/applications/{application_id}".format(
            application_id=quote(str(application_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Application | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = Application.from_dict(response.json())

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
) -> Response[Application | ErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    application_id: str,
    *,
    client: AuthenticatedClient,
    body: ApplicationWrite,
    x_appian_api_version: str,
) -> Response[Application | ErrorResponse]:
    """Update an application

     Updates an application's metadata (name, description). This is a full
    replacement of mutable fields.

    Args:
        application_id (str):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (ApplicationWrite): Request body for creating or updating an application.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Application | ErrorResponse]
    """

    kwargs = _get_kwargs(
        application_id=application_id,
        body=body,
        x_appian_api_version=x_appian_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    application_id: str,
    *,
    client: AuthenticatedClient,
    body: ApplicationWrite,
    x_appian_api_version: str,
) -> Application | ErrorResponse | None:
    """Update an application

     Updates an application's metadata (name, description). This is a full
    replacement of mutable fields.

    Args:
        application_id (str):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (ApplicationWrite): Request body for creating or updating an application.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Application | ErrorResponse
    """

    return sync_detailed(
        application_id=application_id,
        client=client,
        body=body,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    application_id: str,
    *,
    client: AuthenticatedClient,
    body: ApplicationWrite,
    x_appian_api_version: str,
) -> Response[Application | ErrorResponse]:
    """Update an application

     Updates an application's metadata (name, description). This is a full
    replacement of mutable fields.

    Args:
        application_id (str):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (ApplicationWrite): Request body for creating or updating an application.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Application | ErrorResponse]
    """

    kwargs = _get_kwargs(
        application_id=application_id,
        body=body,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    application_id: str,
    *,
    client: AuthenticatedClient,
    body: ApplicationWrite,
    x_appian_api_version: str,
) -> Application | ErrorResponse | None:
    """Update an application

     Updates an application's metadata (name, description). This is a full
    replacement of mutable fields.

    Args:
        application_id (str):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (ApplicationWrite): Request body for creating or updating an application.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Application | ErrorResponse
    """

    return (
        await asyncio_detailed(
            application_id=application_id,
            client=client,
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
