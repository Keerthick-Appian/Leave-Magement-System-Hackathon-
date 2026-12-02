from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    uuid: str,
    *,
    include_metadata: bool | Unset = False,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    params: dict[str, Any] = {}

    params["includeMetadata"] = include_metadata

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/documents/{uuid}/text".format(
            uuid=quote(str(uuid), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | None:
    if response.status_code == 501:
        response_501 = Error.from_dict(response.json())

        return response_501

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    uuid: str,
    *,
    client: AuthenticatedClient | Client,
    include_metadata: bool | Unset = False,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error]:
    """Get document text (extracted)

     Retrieves extracted text content from a document. Supports text files, PDFs,
    Office documents, and other formats with extractable text.

    **Implementation Status**: Not implemented. Every request to this operation returns 501, whether or
    not the document exists.

    Use `GET /documents/{uuid}` to read document metadata.

    Args:
        uuid (str):
        include_metadata (bool | Unset):  Default: False.
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        include_metadata=include_metadata,
        x_appian_api_version=x_appian_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    uuid: str,
    *,
    client: AuthenticatedClient | Client,
    include_metadata: bool | Unset = False,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | None:
    """Get document text (extracted)

     Retrieves extracted text content from a document. Supports text files, PDFs,
    Office documents, and other formats with extractable text.

    **Implementation Status**: Not implemented. Every request to this operation returns 501, whether or
    not the document exists.

    Use `GET /documents/{uuid}` to read document metadata.

    Args:
        uuid (str):
        include_metadata (bool | Unset):  Default: False.
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error
    """

    return sync_detailed(
        uuid=uuid,
        client=client,
        include_metadata=include_metadata,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    uuid: str,
    *,
    client: AuthenticatedClient | Client,
    include_metadata: bool | Unset = False,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error]:
    """Get document text (extracted)

     Retrieves extracted text content from a document. Supports text files, PDFs,
    Office documents, and other formats with extractable text.

    **Implementation Status**: Not implemented. Every request to this operation returns 501, whether or
    not the document exists.

    Use `GET /documents/{uuid}` to read document metadata.

    Args:
        uuid (str):
        include_metadata (bool | Unset):  Default: False.
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        include_metadata=include_metadata,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    uuid: str,
    *,
    client: AuthenticatedClient | Client,
    include_metadata: bool | Unset = False,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | None:
    """Get document text (extracted)

     Retrieves extracted text content from a document. Supports text files, PDFs,
    Office documents, and other formats with extractable text.

    **Implementation Status**: Not implemented. Every request to this operation returns 501, whether or
    not the document exists.

    Use `GET /documents/{uuid}` to read document metadata.

    Args:
        uuid (str):
        include_metadata (bool | Unset):  Default: False.
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            include_metadata=include_metadata,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
