from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_version_list import ApiVersionList
from ...models.error_response import ErrorResponse
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/versions",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiVersionList | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = ApiVersionList.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = ErrorResponse.from_dict(response.json())

        return response_401

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiVersionList | ErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[ApiVersionList | ErrorResponse]:
    """List carried API versions

     Returns the list of API versions carried in this LCP release.
    Authentication is required; no API version header is required. Enables
    callers to discover which API version a site supports before making
    versioned requests.

    This endpoint is unversioned (x-carried-until: always) and will not
    be removed or relocated. The ApiVersionInfo object may be extended
    with additional fields in the future.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiVersionList | ErrorResponse]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
) -> ApiVersionList | ErrorResponse | None:
    """List carried API versions

     Returns the list of API versions carried in this LCP release.
    Authentication is required; no API version header is required. Enables
    callers to discover which API version a site supports before making
    versioned requests.

    This endpoint is unversioned (x-carried-until: always) and will not
    be removed or relocated. The ApiVersionInfo object may be extended
    with additional fields in the future.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiVersionList | ErrorResponse
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[ApiVersionList | ErrorResponse]:
    """List carried API versions

     Returns the list of API versions carried in this LCP release.
    Authentication is required; no API version header is required. Enables
    callers to discover which API version a site supports before making
    versioned requests.

    This endpoint is unversioned (x-carried-until: always) and will not
    be removed or relocated. The ApiVersionInfo object may be extended
    with additional fields in the future.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiVersionList | ErrorResponse]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
) -> ApiVersionList | ErrorResponse | None:
    """List carried API versions

     Returns the list of API versions carried in this LCP release.
    Authentication is required; no API version header is required. Enables
    callers to discover which API version a site supports before making
    versioned requests.

    This endpoint is unversioned (x-carried-until: always) and will not
    be removed or relocated. The ApiVersionInfo object may be extended
    with additional fields in the future.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiVersionList | ErrorResponse
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
