from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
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
) -> ErrorResponse | OAuthErrorResponse | TokenResponse | None:
    if response.status_code == 200:
        response_200 = TokenResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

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
) -> Response[ErrorResponse | OAuthErrorResponse | TokenResponse]:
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
) -> Response[ErrorResponse | OAuthErrorResponse | TokenResponse]:
    """Exchange credentials for token pair

     RFC 8693 token exchange endpoint. Uses a single grant type
    (urn:ietf:params:oauth:grant-type:token-exchange) and dispatches on
    subject_token_type to determine the exchange behavior:

    **subject_token_type: urn:appian:token-type:api-key** — Initial authentication.
    The MCP server presents a customer API key as subject_token and requests tool
    capabilities via authorization_details. LCP validates the API key, filters the
    requested tool URNs against instance configuration, and issues a JWT containing
    only the enabled subset in the appian:ai:tools claim.

    **subject_token_type: urn:ietf:params:oauth:token-type:refresh_token** — Token
    refresh. Exchanges a valid refresh token for a new JWT access token and refresh
    token pair. Token rotation is enforced: each successful refresh revokes the old
    refresh token and issues a new pair.

    **subject_token_type: urn:appian:token-type:session** — Session-based exchange.
    A trusted backend service (e.g., BFF) presents a session ID as subject_token and
    receives a JWT scoped to that session's user. Requires a registered client_id and
    audience of 'lcp-api'.

    This endpoint uses snake_case field names to conform with RFC 8693 (Token Exchange)
    and RFC 9396 (Authorization Details).

    Args:
        x_appian_api_version (str):  Example: 2026-01-08.
        body (TokenRequest): RFC 8693 token exchange request. Always uses the token-exchange grant
            type.
            The subject_token_type determines the exchange behavior:
            - urn:appian:token-type:api-key: Exchange an API key for a JWT with tool claims.
            - urn:ietf:params:oauth:token-type:refresh_token: Exchange a refresh token for
              a new token pair.
            - urn:ietf:params:oauth:grant-type:token-exchange: RFC 8693 token exchange.
              Uses subject_token, subject_token_type, client_id, and audience.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | OAuthErrorResponse | TokenResponse]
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
) -> ErrorResponse | OAuthErrorResponse | TokenResponse | None:
    """Exchange credentials for token pair

     RFC 8693 token exchange endpoint. Uses a single grant type
    (urn:ietf:params:oauth:grant-type:token-exchange) and dispatches on
    subject_token_type to determine the exchange behavior:

    **subject_token_type: urn:appian:token-type:api-key** — Initial authentication.
    The MCP server presents a customer API key as subject_token and requests tool
    capabilities via authorization_details. LCP validates the API key, filters the
    requested tool URNs against instance configuration, and issues a JWT containing
    only the enabled subset in the appian:ai:tools claim.

    **subject_token_type: urn:ietf:params:oauth:token-type:refresh_token** — Token
    refresh. Exchanges a valid refresh token for a new JWT access token and refresh
    token pair. Token rotation is enforced: each successful refresh revokes the old
    refresh token and issues a new pair.

    **subject_token_type: urn:appian:token-type:session** — Session-based exchange.
    A trusted backend service (e.g., BFF) presents a session ID as subject_token and
    receives a JWT scoped to that session's user. Requires a registered client_id and
    audience of 'lcp-api'.

    This endpoint uses snake_case field names to conform with RFC 8693 (Token Exchange)
    and RFC 9396 (Authorization Details).

    Args:
        x_appian_api_version (str):  Example: 2026-01-08.
        body (TokenRequest): RFC 8693 token exchange request. Always uses the token-exchange grant
            type.
            The subject_token_type determines the exchange behavior:
            - urn:appian:token-type:api-key: Exchange an API key for a JWT with tool claims.
            - urn:ietf:params:oauth:token-type:refresh_token: Exchange a refresh token for
              a new token pair.
            - urn:ietf:params:oauth:grant-type:token-exchange: RFC 8693 token exchange.
              Uses subject_token, subject_token_type, client_id, and audience.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | OAuthErrorResponse | TokenResponse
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
) -> Response[ErrorResponse | OAuthErrorResponse | TokenResponse]:
    """Exchange credentials for token pair

     RFC 8693 token exchange endpoint. Uses a single grant type
    (urn:ietf:params:oauth:grant-type:token-exchange) and dispatches on
    subject_token_type to determine the exchange behavior:

    **subject_token_type: urn:appian:token-type:api-key** — Initial authentication.
    The MCP server presents a customer API key as subject_token and requests tool
    capabilities via authorization_details. LCP validates the API key, filters the
    requested tool URNs against instance configuration, and issues a JWT containing
    only the enabled subset in the appian:ai:tools claim.

    **subject_token_type: urn:ietf:params:oauth:token-type:refresh_token** — Token
    refresh. Exchanges a valid refresh token for a new JWT access token and refresh
    token pair. Token rotation is enforced: each successful refresh revokes the old
    refresh token and issues a new pair.

    **subject_token_type: urn:appian:token-type:session** — Session-based exchange.
    A trusted backend service (e.g., BFF) presents a session ID as subject_token and
    receives a JWT scoped to that session's user. Requires a registered client_id and
    audience of 'lcp-api'.

    This endpoint uses snake_case field names to conform with RFC 8693 (Token Exchange)
    and RFC 9396 (Authorization Details).

    Args:
        x_appian_api_version (str):  Example: 2026-01-08.
        body (TokenRequest): RFC 8693 token exchange request. Always uses the token-exchange grant
            type.
            The subject_token_type determines the exchange behavior:
            - urn:appian:token-type:api-key: Exchange an API key for a JWT with tool claims.
            - urn:ietf:params:oauth:token-type:refresh_token: Exchange a refresh token for
              a new token pair.
            - urn:ietf:params:oauth:grant-type:token-exchange: RFC 8693 token exchange.
              Uses subject_token, subject_token_type, client_id, and audience.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | OAuthErrorResponse | TokenResponse]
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
) -> ErrorResponse | OAuthErrorResponse | TokenResponse | None:
    """Exchange credentials for token pair

     RFC 8693 token exchange endpoint. Uses a single grant type
    (urn:ietf:params:oauth:grant-type:token-exchange) and dispatches on
    subject_token_type to determine the exchange behavior:

    **subject_token_type: urn:appian:token-type:api-key** — Initial authentication.
    The MCP server presents a customer API key as subject_token and requests tool
    capabilities via authorization_details. LCP validates the API key, filters the
    requested tool URNs against instance configuration, and issues a JWT containing
    only the enabled subset in the appian:ai:tools claim.

    **subject_token_type: urn:ietf:params:oauth:token-type:refresh_token** — Token
    refresh. Exchanges a valid refresh token for a new JWT access token and refresh
    token pair. Token rotation is enforced: each successful refresh revokes the old
    refresh token and issues a new pair.

    **subject_token_type: urn:appian:token-type:session** — Session-based exchange.
    A trusted backend service (e.g., BFF) presents a session ID as subject_token and
    receives a JWT scoped to that session's user. Requires a registered client_id and
    audience of 'lcp-api'.

    This endpoint uses snake_case field names to conform with RFC 8693 (Token Exchange)
    and RFC 9396 (Authorization Details).

    Args:
        x_appian_api_version (str):  Example: 2026-01-08.
        body (TokenRequest): RFC 8693 token exchange request. Always uses the token-exchange grant
            type.
            The subject_token_type determines the exchange behavior:
            - urn:appian:token-type:api-key: Exchange an API key for a JWT with tool claims.
            - urn:ietf:params:oauth:token-type:refresh_token: Exchange a refresh token for
              a new token pair.
            - urn:ietf:params:oauth:grant-type:token-exchange: RFC 8693 token exchange.
              Uses subject_token, subject_token_type, client_id, and audience.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | OAuthErrorResponse | TokenResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
