from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.add_custom_record_field_request import AddCustomRecordFieldRequest
from ...models.custom_record_field_response import CustomRecordFieldResponse
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    uuid: str,
    *,
    body: AddCustomRecordFieldRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/record-types/{uuid}/custom-fields".format(
            uuid=quote(str(uuid), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CustomRecordFieldResponse | Error | None:
    if response.status_code == 201:
        response_201 = CustomRecordFieldResponse.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())

        return response_409

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    if response.status_code == 501:
        response_501 = Error.from_dict(response.json())

        return response_501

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
    *,
    client: AuthenticatedClient | Client,
    body: AddCustomRecordFieldRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[CustomRecordFieldResponse | Error]:
    """Add a custom (calculated) field to a record type

     Adds a custom expression-based field to a record type. Custom fields are not backed by database
    columns — they evaluate a SAIL expression at query time (real-time) or sync time. No ALTER TABLE is
    performed.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (AddCustomRecordFieldRequest): Request body for adding a custom
            (calculated/expression-based) field to a record type.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CustomRecordFieldResponse | Error]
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
    body: AddCustomRecordFieldRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> CustomRecordFieldResponse | Error | None:
    """Add a custom (calculated) field to a record type

     Adds a custom expression-based field to a record type. Custom fields are not backed by database
    columns — they evaluate a SAIL expression at query time (real-time) or sync time. No ALTER TABLE is
    performed.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (AddCustomRecordFieldRequest): Request body for adding a custom
            (calculated/expression-based) field to a record type.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CustomRecordFieldResponse | Error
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
    body: AddCustomRecordFieldRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[CustomRecordFieldResponse | Error]:
    """Add a custom (calculated) field to a record type

     Adds a custom expression-based field to a record type. Custom fields are not backed by database
    columns — they evaluate a SAIL expression at query time (real-time) or sync time. No ALTER TABLE is
    performed.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (AddCustomRecordFieldRequest): Request body for adding a custom
            (calculated/expression-based) field to a record type.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CustomRecordFieldResponse | Error]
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
    body: AddCustomRecordFieldRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> CustomRecordFieldResponse | Error | None:
    """Add a custom (calculated) field to a record type

     Adds a custom expression-based field to a record type. Custom fields are not backed by database
    columns — they evaluate a SAIL expression at query time (real-time) or sync time. No ALTER TABLE is
    performed.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (AddCustomRecordFieldRequest): Request body for adding a custom
            (calculated/expression-based) field to a record type.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CustomRecordFieldResponse | Error
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
