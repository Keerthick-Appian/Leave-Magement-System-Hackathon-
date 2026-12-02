from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.delete_record_type_field_request import DeleteRecordTypeFieldRequest
from ...models.delete_record_type_field_response_200 import DeleteRecordTypeFieldResponse200
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    uuid: str,
    field_uuid: str,
    *,
    body: DeleteRecordTypeFieldRequest | Unset = UNSET,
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
        "method": "delete",
        "url": "/record-types/{uuid}/fields/{field_uuid}".format(
            uuid=quote(str(uuid), safe=""),
            field_uuid=quote(str(field_uuid), safe=""),
        ),
        "params": params,
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | DeleteRecordTypeFieldResponse200 | Error | None:
    if response.status_code == 200:
        response_200 = DeleteRecordTypeFieldResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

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
) -> Response[Any | DeleteRecordTypeFieldResponse200 | Error]:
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
    body: DeleteRecordTypeFieldRequest | Unset = UNSET,
    version_id: str | Unset = UNSET,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Any | DeleteRecordTypeFieldResponse200 | Error]:
    """Delete a field from a record type

     Permanently removes a field from a record type. For CDM-backed record types, this drops the
    corresponding database column (destructive — data in the column is lost). For other source types,
    only the field mapping is removed. The primary key field cannot be deleted.

    Args:
        uuid (str):
        field_uuid (str):
        version_id (str | Unset):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (DeleteRecordTypeFieldRequest | Unset): Request body for deleting a field from a
            record type.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DeleteRecordTypeFieldResponse200 | Error]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        field_uuid=field_uuid,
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
    field_uuid: str,
    *,
    client: AuthenticatedClient | Client,
    body: DeleteRecordTypeFieldRequest | Unset = UNSET,
    version_id: str | Unset = UNSET,
    x_appian_api_version: str | Unset = UNSET,
) -> Any | DeleteRecordTypeFieldResponse200 | Error | None:
    """Delete a field from a record type

     Permanently removes a field from a record type. For CDM-backed record types, this drops the
    corresponding database column (destructive — data in the column is lost). For other source types,
    only the field mapping is removed. The primary key field cannot be deleted.

    Args:
        uuid (str):
        field_uuid (str):
        version_id (str | Unset):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (DeleteRecordTypeFieldRequest | Unset): Request body for deleting a field from a
            record type.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DeleteRecordTypeFieldResponse200 | Error
    """

    return sync_detailed(
        uuid=uuid,
        field_uuid=field_uuid,
        client=client,
        body=body,
        version_id=version_id,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    uuid: str,
    field_uuid: str,
    *,
    client: AuthenticatedClient | Client,
    body: DeleteRecordTypeFieldRequest | Unset = UNSET,
    version_id: str | Unset = UNSET,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Any | DeleteRecordTypeFieldResponse200 | Error]:
    """Delete a field from a record type

     Permanently removes a field from a record type. For CDM-backed record types, this drops the
    corresponding database column (destructive — data in the column is lost). For other source types,
    only the field mapping is removed. The primary key field cannot be deleted.

    Args:
        uuid (str):
        field_uuid (str):
        version_id (str | Unset):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (DeleteRecordTypeFieldRequest | Unset): Request body for deleting a field from a
            record type.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DeleteRecordTypeFieldResponse200 | Error]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        field_uuid=field_uuid,
        body=body,
        version_id=version_id,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    uuid: str,
    field_uuid: str,
    *,
    client: AuthenticatedClient | Client,
    body: DeleteRecordTypeFieldRequest | Unset = UNSET,
    version_id: str | Unset = UNSET,
    x_appian_api_version: str | Unset = UNSET,
) -> Any | DeleteRecordTypeFieldResponse200 | Error | None:
    """Delete a field from a record type

     Permanently removes a field from a record type. For CDM-backed record types, this drops the
    corresponding database column (destructive — data in the column is lost). For other source types,
    only the field mapping is removed. The primary key field cannot be deleted.

    Args:
        uuid (str):
        field_uuid (str):
        version_id (str | Unset):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (DeleteRecordTypeFieldRequest | Unset): Request body for deleting a field from a
            record type.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DeleteRecordTypeFieldResponse200 | Error
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            field_uuid=field_uuid,
            client=client,
            body=body,
            version_id=version_id,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
