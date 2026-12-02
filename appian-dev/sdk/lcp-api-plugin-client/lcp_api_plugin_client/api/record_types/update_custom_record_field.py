from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.custom_record_field_response import CustomRecordFieldResponse
from ...models.error import Error
from ...models.update_custom_record_field_request import UpdateCustomRecordFieldRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    uuid: str,
    field_uuid: str,
    *,
    body: UpdateCustomRecordFieldRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/record-types/{uuid}/custom-fields/{field_uuid}".format(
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
) -> CustomRecordFieldResponse | Error | None:
    if response.status_code == 200:
        response_200 = CustomRecordFieldResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())

        return response_409

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[CustomRecordFieldResponse | Error]:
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
    body: UpdateCustomRecordFieldRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[CustomRecordFieldResponse | Error]:
    """Update a custom (calculated) field on a record type

     Updates an existing custom expression-based field. Only custom fields can be updated via this
    endpoint. Only provided fields are changed.

    Args:
        uuid (str):
        field_uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateCustomRecordFieldRequest): Request body for updating a custom (expression-
            based) field. Only provided fields are changed.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CustomRecordFieldResponse | Error]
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
    body: UpdateCustomRecordFieldRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> CustomRecordFieldResponse | Error | None:
    """Update a custom (calculated) field on a record type

     Updates an existing custom expression-based field. Only custom fields can be updated via this
    endpoint. Only provided fields are changed.

    Args:
        uuid (str):
        field_uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateCustomRecordFieldRequest): Request body for updating a custom (expression-
            based) field. Only provided fields are changed.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CustomRecordFieldResponse | Error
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
    body: UpdateCustomRecordFieldRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[CustomRecordFieldResponse | Error]:
    """Update a custom (calculated) field on a record type

     Updates an existing custom expression-based field. Only custom fields can be updated via this
    endpoint. Only provided fields are changed.

    Args:
        uuid (str):
        field_uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateCustomRecordFieldRequest): Request body for updating a custom (expression-
            based) field. Only provided fields are changed.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CustomRecordFieldResponse | Error]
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
    body: UpdateCustomRecordFieldRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> CustomRecordFieldResponse | Error | None:
    """Update a custom (calculated) field on a record type

     Updates an existing custom expression-based field. Only custom fields can be updated via this
    endpoint. Only provided fields are changed.

    Args:
        uuid (str):
        field_uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateCustomRecordFieldRequest): Request body for updating a custom (expression-
            based) field. Only provided fields are changed.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CustomRecordFieldResponse | Error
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
