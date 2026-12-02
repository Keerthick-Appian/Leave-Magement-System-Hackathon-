from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.o_auth_error_response import OAuthErrorResponse
from ...models.token_request import TokenRequest
from ...models.token_response import TokenResponse
from ...types import Response


def _get_kwargs(
    *,
    body: TokenRequest,
    x_appian_api_version: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/auth/token",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> OAuthErrorResponse | TokenResponse | None:
    if response.status_code == 200:
        response_200 = TokenResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = OAuthErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = OAuthErrorResponse.from_dict(response.json())

        return response_401

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[OAuthErrorResponse | TokenResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: TokenRequest,
    x_appian_api_version: str,
) -> Response[OAuthErrorResponse | TokenResponse]:
    """Exchange credentials for token pair

     OAuth 2.0-style token endpoint that dispatches on grantType (RFC 6749 §3.2).

    Supported grant types:

    **refresh_token** — Exchanges a valid refresh token for a new JWT access token and
    refresh token pair. Token rotation is enforced: each successful refresh revokes the
    old refresh token and issues a new pair. Used when a JWT access token expires during
    long-running operations (e.g., agent runs, tool execution).

    **api_key** — Exchanges a service account API key for an initial JWT access token
    and refresh token pair. This is the entry point for external MCP server authentication.
    The external MCP server receives an API key from an external agent, calls this endpoint,
    and receives LCP credentials. The issued JWT carries the caller's identity and site
    context. In v1, permissions are site-level (no fine-grained per-tool scoping).
    After the initial exchange, use the refresh_token grant type to obtain new token pairs.

    Note: This endpoint is for service-to-service use only. The api_key grant type is
    internal-only and must not be exposed through external ingress or be callable via
    customer-facing HTTP integrations.

    Args:
        x_appian_api_version (str):  Example: 2026-01-08.
        body (TokenRequest): OAuth 2.0 token request. Dispatches on grantType per RFC 6749 §3.2.

            The token field carries the credential, interpreted based on grantType:
            - refresh_token: token is the refresh token from a previous token response.
            - api_key: token is a service account API key configured in the Appian site.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[OAuthErrorResponse | TokenResponse]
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
    body: TokenRequest,
    x_appian_api_version: str,
) -> OAuthErrorResponse | TokenResponse | None:
    """Exchange credentials for token pair

     OAuth 2.0-style token endpoint that dispatches on grantType (RFC 6749 §3.2).

    Supported grant types:

    **refresh_token** — Exchanges a valid refresh token for a new JWT access token and
    refresh token pair. Token rotation is enforced: each successful refresh revokes the
    old refresh token and issues a new pair. Used when a JWT access token expires during
    long-running operations (e.g., agent runs, tool execution).

    **api_key** — Exchanges a service account API key for an initial JWT access token
    and refresh token pair. This is the entry point for external MCP server authentication.
    The external MCP server receives an API key from an external agent, calls this endpoint,
    and receives LCP credentials. The issued JWT carries the caller's identity and site
    context. In v1, permissions are site-level (no fine-grained per-tool scoping).
    After the initial exchange, use the refresh_token grant type to obtain new token pairs.

    Note: This endpoint is for service-to-service use only. The api_key grant type is
    internal-only and must not be exposed through external ingress or be callable via
    customer-facing HTTP integrations.

    Args:
        x_appian_api_version (str):  Example: 2026-01-08.
        body (TokenRequest): OAuth 2.0 token request. Dispatches on grantType per RFC 6749 §3.2.

            The token field carries the credential, interpreted based on grantType:
            - refresh_token: token is the refresh token from a previous token response.
            - api_key: token is a service account API key configured in the Appian site.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        OAuthErrorResponse | TokenResponse
    """

    return sync_detailed(
        client=client,
        body=body,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: TokenRequest,
    x_appian_api_version: str,
) -> Response[OAuthErrorResponse | TokenResponse]:
    """Exchange credentials for token pair

     OAuth 2.0-style token endpoint that dispatches on grantType (RFC 6749 §3.2).

    Supported grant types:

    **refresh_token** — Exchanges a valid refresh token for a new JWT access token and
    refresh token pair. Token rotation is enforced: each successful refresh revokes the
    old refresh token and issues a new pair. Used when a JWT access token expires during
    long-running operations (e.g., agent runs, tool execution).

    **api_key** — Exchanges a service account API key for an initial JWT access token
    and refresh token pair. This is the entry point for external MCP server authentication.
    The external MCP server receives an API key from an external agent, calls this endpoint,
    and receives LCP credentials. The issued JWT carries the caller's identity and site
    context. In v1, permissions are site-level (no fine-grained per-tool scoping).
    After the initial exchange, use the refresh_token grant type to obtain new token pairs.

    Note: This endpoint is for service-to-service use only. The api_key grant type is
    internal-only and must not be exposed through external ingress or be callable via
    customer-facing HTTP integrations.

    Args:
        x_appian_api_version (str):  Example: 2026-01-08.
        body (TokenRequest): OAuth 2.0 token request. Dispatches on grantType per RFC 6749 §3.2.

            The token field carries the credential, interpreted based on grantType:
            - refresh_token: token is the refresh token from a previous token response.
            - api_key: token is a service account API key configured in the Appian site.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[OAuthErrorResponse | TokenResponse]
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
    body: TokenRequest,
    x_appian_api_version: str,
) -> OAuthErrorResponse | TokenResponse | None:
    """Exchange credentials for token pair

     OAuth 2.0-style token endpoint that dispatches on grantType (RFC 6749 §3.2).

    Supported grant types:

    **refresh_token** — Exchanges a valid refresh token for a new JWT access token and
    refresh token pair. Token rotation is enforced: each successful refresh revokes the
    old refresh token and issues a new pair. Used when a JWT access token expires during
    long-running operations (e.g., agent runs, tool execution).

    **api_key** — Exchanges a service account API key for an initial JWT access token
    and refresh token pair. This is the entry point for external MCP server authentication.
    The external MCP server receives an API key from an external agent, calls this endpoint,
    and receives LCP credentials. The issued JWT carries the caller's identity and site
    context. In v1, permissions are site-level (no fine-grained per-tool scoping).
    After the initial exchange, use the refresh_token grant type to obtain new token pairs.

    Note: This endpoint is for service-to-service use only. The api_key grant type is
    internal-only and must not be exposed through external ingress or be callable via
    customer-facing HTTP integrations.

    Args:
        x_appian_api_version (str):  Example: 2026-01-08.
        body (TokenRequest): OAuth 2.0 token request. Dispatches on grantType per RFC 6749 §3.2.

            The token field carries the credential, interpreted based on grantType:
            - refresh_token: token is the refresh token from a previous token response.
            - api_key: token is a service account API key configured in the Appian site.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        OAuthErrorResponse | TokenResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
