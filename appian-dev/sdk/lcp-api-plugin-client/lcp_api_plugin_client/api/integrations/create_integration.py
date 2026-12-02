from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.create_integration_request import CreateIntegrationRequest
from ...models.error import Error
from ...models.integration_detail import IntegrationDetail
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: CreateIntegrationRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/integrations",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | IntegrationDetail | None:
    if response.status_code == 201:
        response_201 = IntegrationDetail.from_dict(response.json())

        return response_201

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


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | IntegrationDetail]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateIntegrationRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | IntegrationDetail]:
    """Create an integration

     Creates a new integration linked to a connected system. Properties are validated against the
    operation schema.

    Args:
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (CreateIntegrationRequest): Request body for creating an integration.

            Either `parentFolderUuid` or `appUuid` must be provided to determine where the integration
            will be created.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | IntegrationDetail]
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
    client: AuthenticatedClient | Client,
    body: CreateIntegrationRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | IntegrationDetail | None:
    """Create an integration

     Creates a new integration linked to a connected system. Properties are validated against the
    operation schema.

    Args:
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (CreateIntegrationRequest): Request body for creating an integration.

            Either `parentFolderUuid` or `appUuid` must be provided to determine where the integration
            will be created.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | IntegrationDetail
    """

    return sync_detailed(
        client=client,
        body=body,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateIntegrationRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | IntegrationDetail]:
    """Create an integration

     Creates a new integration linked to a connected system. Properties are validated against the
    operation schema.

    Args:
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (CreateIntegrationRequest): Request body for creating an integration.

            Either `parentFolderUuid` or `appUuid` must be provided to determine where the integration
            will be created.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | IntegrationDetail]
    """

    kwargs = _get_kwargs(
        body=body,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: CreateIntegrationRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | IntegrationDetail | None:
    """Create an integration

     Creates a new integration linked to a connected system. Properties are validated against the
    operation schema.

    Args:
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (CreateIntegrationRequest): Request body for creating an integration.

            Either `parentFolderUuid` or `appUuid` must be provided to determine where the integration
            will be created.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | IntegrationDetail
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
