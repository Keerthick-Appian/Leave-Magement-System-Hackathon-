from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.batch_semantic_search_request import BatchSemanticSearchRequest
from ...models.error_response import ErrorResponse
from ...models.semantic_search_result_list import SemanticSearchResultList
from ...types import Response


def _get_kwargs(
    *,
    body: BatchSemanticSearchRequest,
    x_appian_api_version: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/content/semantic-search",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | SemanticSearchResultList | None:
    if response.status_code == 200:
        response_200 = SemanticSearchResultList.from_dict(response.json())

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
) -> Response[ErrorResponse | SemanticSearchResultList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: BatchSemanticSearchRequest,
    x_appian_api_version: str,
) -> Response[ErrorResponse | SemanticSearchResultList]:
    """Batch semantic search across documents and folders

     Search for semantically relevant passages across multiple documents and folders in a single request.

    Args:
        x_appian_api_version (str):  Example: 2026-01-08.
        body (BatchSemanticSearchRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | SemanticSearchResultList]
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
    body: BatchSemanticSearchRequest,
    x_appian_api_version: str,
) -> ErrorResponse | SemanticSearchResultList | None:
    """Batch semantic search across documents and folders

     Search for semantically relevant passages across multiple documents and folders in a single request.

    Args:
        x_appian_api_version (str):  Example: 2026-01-08.
        body (BatchSemanticSearchRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | SemanticSearchResultList
    """

    return sync_detailed(
        client=client,
        body=body,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: BatchSemanticSearchRequest,
    x_appian_api_version: str,
) -> Response[ErrorResponse | SemanticSearchResultList]:
    """Batch semantic search across documents and folders

     Search for semantically relevant passages across multiple documents and folders in a single request.

    Args:
        x_appian_api_version (str):  Example: 2026-01-08.
        body (BatchSemanticSearchRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | SemanticSearchResultList]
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
    body: BatchSemanticSearchRequest,
    x_appian_api_version: str,
) -> ErrorResponse | SemanticSearchResultList | None:
    """Batch semantic search across documents and folders

     Search for semantically relevant passages across multiple documents and folders in a single request.

    Args:
        x_appian_api_version (str):  Example: 2026-01-08.
        body (BatchSemanticSearchRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | SemanticSearchResultList
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
