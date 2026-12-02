from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...types import UNSET, File, Response, Unset


def _get_kwargs(
    uuid: str,
    *,
    body: File,
    version_id: str | Unset = UNSET,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    params: dict[str, Any] = {}

    params["versionId"] = version_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/record-types/{uuid}/data".format(
            uuid=quote(str(uuid), safe=""),
        ),
        "params": params,
    }

    _kwargs["content"] = body.payload
    headers["Content-Type"] = "application/octet-stream"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | str | None:
    if response.status_code == 201:
        response_201 = response.text
        return response_201

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | str]:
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
    body: File,
    version_id: str | Unset = UNSET,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | str]:
    """Insert record data

     Inserts one or more rows of data into the specified record type.
    The request body is RFC 4180 CSV with field names as column headers.
    The PK column may be omitted or left empty per row for auto-generated keys, or included with
    explicit values to insert those keys directly.
    The response includes the inserted rows with their primary key values (server-assigned when auto-
    generated).

    Args:
        uuid (str):
        version_id (str | Unset):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (File):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | str]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        body=body,
        version_id=version_id,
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
    body: File,
    version_id: str | Unset = UNSET,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | str | None:
    """Insert record data

     Inserts one or more rows of data into the specified record type.
    The request body is RFC 4180 CSV with field names as column headers.
    The PK column may be omitted or left empty per row for auto-generated keys, or included with
    explicit values to insert those keys directly.
    The response includes the inserted rows with their primary key values (server-assigned when auto-
    generated).

    Args:
        uuid (str):
        version_id (str | Unset):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (File):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | str
    """

    return sync_detailed(
        uuid=uuid,
        client=client,
        body=body,
        version_id=version_id,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    uuid: str,
    *,
    client: AuthenticatedClient | Client,
    body: File,
    version_id: str | Unset = UNSET,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | str]:
    """Insert record data

     Inserts one or more rows of data into the specified record type.
    The request body is RFC 4180 CSV with field names as column headers.
    The PK column may be omitted or left empty per row for auto-generated keys, or included with
    explicit values to insert those keys directly.
    The response includes the inserted rows with their primary key values (server-assigned when auto-
    generated).

    Args:
        uuid (str):
        version_id (str | Unset):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (File):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | str]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        body=body,
        version_id=version_id,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    uuid: str,
    *,
    client: AuthenticatedClient | Client,
    body: File,
    version_id: str | Unset = UNSET,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | str | None:
    """Insert record data

     Inserts one or more rows of data into the specified record type.
    The request body is RFC 4180 CSV with field names as column headers.
    The PK column may be omitted or left empty per row for auto-generated keys, or included with
    explicit values to insert those keys directly.
    The response includes the inserted rows with their primary key values (server-assigned when auto-
    generated).

    Args:
        uuid (str):
        version_id (str | Unset):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (File):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | str
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            body=body,
            version_id=version_id,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
