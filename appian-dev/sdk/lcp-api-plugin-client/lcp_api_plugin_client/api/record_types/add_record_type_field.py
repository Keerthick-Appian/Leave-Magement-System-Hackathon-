from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.add_record_type_field_request import AddRecordTypeFieldRequest
from ...models.error import Error
from ...models.record_type_field_detail import RecordTypeFieldDetail
from ...types import UNSET, Response, Unset


def _get_kwargs(
    uuid: str,
    *,
    body: AddRecordTypeFieldRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/record-types/{uuid}/fields".format(
            uuid=quote(str(uuid), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | RecordTypeFieldDetail | None:
    if response.status_code == 201:
        response_201 = RecordTypeFieldDetail.from_dict(response.json())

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
) -> Response[Error | RecordTypeFieldDetail]:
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
    body: AddRecordTypeFieldRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | RecordTypeFieldDetail]:
    """Add a field to a record type

     Adds a single field to a record type. For CDM-backed record types, this creates the corresponding
    database column via ALTER TABLE. The sourceFieldName defaults to toSnakeCase(fieldName) if not
    provided.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (AddRecordTypeFieldRequest): Request body for adding a field to a record type.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RecordTypeFieldDetail]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        body=body,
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
    body: AddRecordTypeFieldRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | RecordTypeFieldDetail | None:
    """Add a field to a record type

     Adds a single field to a record type. For CDM-backed record types, this creates the corresponding
    database column via ALTER TABLE. The sourceFieldName defaults to toSnakeCase(fieldName) if not
    provided.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (AddRecordTypeFieldRequest): Request body for adding a field to a record type.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RecordTypeFieldDetail
    """

    return sync_detailed(
        uuid=uuid,
        client=client,
        body=body,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    uuid: str,
    *,
    client: AuthenticatedClient | Client,
    body: AddRecordTypeFieldRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | RecordTypeFieldDetail]:
    """Add a field to a record type

     Adds a single field to a record type. For CDM-backed record types, this creates the corresponding
    database column via ALTER TABLE. The sourceFieldName defaults to toSnakeCase(fieldName) if not
    provided.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (AddRecordTypeFieldRequest): Request body for adding a field to a record type.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RecordTypeFieldDetail]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        body=body,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    uuid: str,
    *,
    client: AuthenticatedClient | Client,
    body: AddRecordTypeFieldRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | RecordTypeFieldDetail | None:
    """Add a field to a record type

     Adds a single field to a record type. For CDM-backed record types, this creates the corresponding
    database column via ALTER TABLE. The sourceFieldName defaults to toSnakeCase(fieldName) if not
    provided.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (AddRecordTypeFieldRequest): Request body for adding a field to a record type.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RecordTypeFieldDetail
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
