from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.record_type_field_detail import RecordTypeFieldDetail
from ...models.update_record_type_field_request import UpdateRecordTypeFieldRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    uuid: str,
    field_uuid: str,
    *,
    body: UpdateRecordTypeFieldRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/record-types/{uuid}/fields/{field_uuid}".format(
            uuid=quote(str(uuid), safe=""),
            field_uuid=quote(str(field_uuid), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | RecordTypeFieldDetail | None:
    if response.status_code == 200:
        response_200 = RecordTypeFieldDetail.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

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
    field_uuid: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateRecordTypeFieldRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | RecordTypeFieldDetail]:
    """Update a field on a record type

     Updates an existing field on a record type. Only provided fields are changed; omitted fields are
    left unchanged. For CDM-backed record types, type changes trigger ALTER TABLE via the CDM update
    path. Note: field type changes are validated against interchangeable type groups. On platforms prior
    to 26.7, the DB-specific type validation may not be available and falls back to default type groups
    only (String/Username, Integer/Group/Document, Double/BigRational).

    Args:
        uuid (str):
        field_uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateRecordTypeFieldRequest): Request body for updating a field on a record type.
            Only provided fields are changed.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RecordTypeFieldDetail]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        field_uuid=field_uuid,
        body=body,
        x_appian_api_version=x_appian_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    uuid: str,
    field_uuid: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateRecordTypeFieldRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | RecordTypeFieldDetail | None:
    """Update a field on a record type

     Updates an existing field on a record type. Only provided fields are changed; omitted fields are
    left unchanged. For CDM-backed record types, type changes trigger ALTER TABLE via the CDM update
    path. Note: field type changes are validated against interchangeable type groups. On platforms prior
    to 26.7, the DB-specific type validation may not be available and falls back to default type groups
    only (String/Username, Integer/Group/Document, Double/BigRational).

    Args:
        uuid (str):
        field_uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateRecordTypeFieldRequest): Request body for updating a field on a record type.
            Only provided fields are changed.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RecordTypeFieldDetail
    """

    return sync_detailed(
        uuid=uuid,
        field_uuid=field_uuid,
        client=client,
        body=body,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    uuid: str,
    field_uuid: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateRecordTypeFieldRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | RecordTypeFieldDetail]:
    """Update a field on a record type

     Updates an existing field on a record type. Only provided fields are changed; omitted fields are
    left unchanged. For CDM-backed record types, type changes trigger ALTER TABLE via the CDM update
    path. Note: field type changes are validated against interchangeable type groups. On platforms prior
    to 26.7, the DB-specific type validation may not be available and falls back to default type groups
    only (String/Username, Integer/Group/Document, Double/BigRational).

    Args:
        uuid (str):
        field_uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateRecordTypeFieldRequest): Request body for updating a field on a record type.
            Only provided fields are changed.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RecordTypeFieldDetail]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        field_uuid=field_uuid,
        body=body,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    uuid: str,
    field_uuid: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateRecordTypeFieldRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | RecordTypeFieldDetail | None:
    """Update a field on a record type

     Updates an existing field on a record type. Only provided fields are changed; omitted fields are
    left unchanged. For CDM-backed record types, type changes trigger ALTER TABLE via the CDM update
    path. Note: field type changes are validated against interchangeable type groups. On platforms prior
    to 26.7, the DB-specific type validation may not be available and falls back to default type groups
    only (String/Username, Integer/Group/Document, Double/BigRational).

    Args:
        uuid (str):
        field_uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateRecordTypeFieldRequest): Request body for updating a field on a record type.
            Only provided fields are changed.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RecordTypeFieldDetail
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            field_uuid=field_uuid,
            client=client,
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
