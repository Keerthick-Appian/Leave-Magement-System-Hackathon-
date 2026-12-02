from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.business_process import BusinessProcess
from ...models.error_response import ErrorResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    appian_id: str,
    *,
    expand: str | Unset = UNSET,
    x_appian_api_version: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Appian-Api-Version"] = x_appian_api_version

    params: dict[str, Any] = {}

    params["expand"] = expand

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/design-objects/business-processes/{appian_id}".format(
            appian_id=quote(str(appian_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> BusinessProcess | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = BusinessProcess.from_dict(response.json())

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
) -> Response[BusinessProcess | ErrorResponse]:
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
    expand: str | Unset = UNSET,
    x_appian_api_version: str,
) -> Response[BusinessProcess | ErrorResponse]:
    """Get a business process by UUID

     Retrieve a business process. By default returns only core properties
    (appianId, name, description). Use expand to include sub-resources.

    Args:
        appian_id (str):
        expand (str | Unset):
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BusinessProcess | ErrorResponse]
    """

    kwargs = _get_kwargs(
        appian_id=appian_id,
        expand=expand,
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
    expand: str | Unset = UNSET,
    x_appian_api_version: str,
) -> BusinessProcess | ErrorResponse | None:
    """Get a business process by UUID

     Retrieve a business process. By default returns only core properties
    (appianId, name, description). Use expand to include sub-resources.

    Args:
        appian_id (str):
        expand (str | Unset):
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BusinessProcess | ErrorResponse
    """

    return sync_detailed(
        appian_id=appian_id,
        client=client,
        expand=expand,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    appian_id: str,
    *,
    client: AuthenticatedClient,
    expand: str | Unset = UNSET,
    x_appian_api_version: str,
) -> Response[BusinessProcess | ErrorResponse]:
    """Get a business process by UUID

     Retrieve a business process. By default returns only core properties
    (appianId, name, description). Use expand to include sub-resources.

    Args:
        appian_id (str):
        expand (str | Unset):
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BusinessProcess | ErrorResponse]
    """

    kwargs = _get_kwargs(
        appian_id=appian_id,
        expand=expand,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    appian_id: str,
    *,
    client: AuthenticatedClient,
    expand: str | Unset = UNSET,
    x_appian_api_version: str,
) -> BusinessProcess | ErrorResponse | None:
    """Get a business process by UUID

     Retrieve a business process. By default returns only core properties
    (appianId, name, description). Use expand to include sub-resources.

    Args:
        appian_id (str):
        expand (str | Unset):
        x_appian_api_version (str):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BusinessProcess | ErrorResponse
    """

    return (
        await asyncio_detailed(
            appian_id=appian_id,
            client=client,
            expand=expand,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
