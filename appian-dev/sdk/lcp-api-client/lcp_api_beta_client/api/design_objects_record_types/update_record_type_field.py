from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.record_type_field import RecordTypeField
from ...types import Response


def _get_kwargs(
    uuid: str,
    field_uuid: str,
    *,
    body: RecordTypeField,
    x_appian_api_version: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/design-objects/record-types/{uuid}/fields/{field_uuid}".format(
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
) -> ErrorResponse | RecordTypeField | None:
    if response.status_code == 200:
        response_200 = RecordTypeField.from_dict(response.json())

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

    if response.status_code == 404:
        response_404 = ErrorResponse.from_dict(response.json())

        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorResponse | RecordTypeField]:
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
    client: AuthenticatedClient,
    body: RecordTypeField,
    x_appian_api_version: str,
) -> Response[ErrorResponse | RecordTypeField]:
    """Update a record type field

    Args:
        uuid (str):
        field_uuid (str):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (RecordTypeField):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | RecordTypeField]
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
    client: AuthenticatedClient,
    body: RecordTypeField,
    x_appian_api_version: str,
) -> ErrorResponse | RecordTypeField | None:
    """Update a record type field

    Args:
        uuid (str):
        field_uuid (str):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (RecordTypeField):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | RecordTypeField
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
    client: AuthenticatedClient,
    body: RecordTypeField,
    x_appian_api_version: str,
) -> Response[ErrorResponse | RecordTypeField]:
    """Update a record type field

    Args:
        uuid (str):
        field_uuid (str):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (RecordTypeField):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | RecordTypeField]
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
    client: AuthenticatedClient,
    body: RecordTypeField,
    x_appian_api_version: str,
) -> ErrorResponse | RecordTypeField | None:
    """Update a record type field

    Args:
        uuid (str):
        field_uuid (str):
        x_appian_api_version (str):  Example: 2026-01-08.
        body (RecordTypeField):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | RecordTypeField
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
