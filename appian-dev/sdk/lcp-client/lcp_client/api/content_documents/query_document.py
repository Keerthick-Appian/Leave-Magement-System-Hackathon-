from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.query_document_request import QueryDocumentRequest
from ...models.query_document_response import QueryDocumentResponse
from ...types import Response


def _get_kwargs(
    document_id: int,
    *,
    body: QueryDocumentRequest,
    x_appian_api_version: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/content/documents/{document_id}/query".format(
            document_id=quote(str(document_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | QueryDocumentResponse | None:
    if response.status_code == 200:
        response_200 = QueryDocumentResponse.from_dict(response.json())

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

    if response.status_code == 413:
        response_413 = ErrorResponse.from_dict(response.json())

        return response_413

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorResponse | QueryDocumentResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    document_id: int,
    *,
    client: AuthenticatedClient,
    body: QueryDocumentRequest,
    x_appian_api_version: str,
) -> Response[ErrorResponse | QueryDocumentResponse]:
    """Query a document with NLP instructions

     Performs targeted analysis or extraction on a document based on specific instructions using NLP
    tasks such as summarization, classification, or entity extraction. Does not load the full document
    into context.

    Args:
        document_id (int):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (QueryDocumentRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | QueryDocumentResponse]
    """

    kwargs = _get_kwargs(
        document_id=document_id,
        body=body,
        x_appian_api_version=x_appian_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    document_id: int,
    *,
    client: AuthenticatedClient,
    body: QueryDocumentRequest,
    x_appian_api_version: str,
) -> ErrorResponse | QueryDocumentResponse | None:
    """Query a document with NLP instructions

     Performs targeted analysis or extraction on a document based on specific instructions using NLP
    tasks such as summarization, classification, or entity extraction. Does not load the full document
    into context.

    Args:
        document_id (int):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (QueryDocumentRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | QueryDocumentResponse
    """

    return sync_detailed(
        document_id=document_id,
        client=client,
        body=body,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    document_id: int,
    *,
    client: AuthenticatedClient,
    body: QueryDocumentRequest,
    x_appian_api_version: str,
) -> Response[ErrorResponse | QueryDocumentResponse]:
    """Query a document with NLP instructions

     Performs targeted analysis or extraction on a document based on specific instructions using NLP
    tasks such as summarization, classification, or entity extraction. Does not load the full document
    into context.

    Args:
        document_id (int):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (QueryDocumentRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | QueryDocumentResponse]
    """

    kwargs = _get_kwargs(
        document_id=document_id,
        body=body,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    document_id: int,
    *,
    client: AuthenticatedClient,
    body: QueryDocumentRequest,
    x_appian_api_version: str,
) -> ErrorResponse | QueryDocumentResponse | None:
    """Query a document with NLP instructions

     Performs targeted analysis or extraction on a document based on specific instructions using NLP
    tasks such as summarization, classification, or entity extraction. Does not load the full document
    into context.

    Args:
        document_id (int):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (QueryDocumentRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | QueryDocumentResponse
    """

    return (
        await asyncio_detailed(
            document_id=document_id,
            client=client,
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
