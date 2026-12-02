from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.record_field import RecordField
from ...types import UNSET, Response, Unset


def _get_kwargs(
    uuid: str,
    field_name: str,
    *,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/record-types/{uuid}/fields/{field_name}".format(
            uuid=quote(str(uuid), safe=""),
            field_name=quote(str(field_name), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | RecordField | None:
    if response.status_code == 200:
        response_200 = RecordField.from_dict(response.json())

        return response_200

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | RecordField]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    uuid: str,
    field_name: str,
    *,
    client: AuthenticatedClient | Client,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | RecordField]:
    """Get a specific field by name

     Retrieves detailed information about a specific field within a record type.
    Searches through all fields in the record type and returns the matching field's
    metadata including name, UUID, and type.

    Args:
        uuid (str):
        field_name (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RecordField]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        field_name=field_name,
        x_appian_api_version=x_appian_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    uuid: str,
    field_name: str,
    *,
    client: AuthenticatedClient | Client,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | RecordField | None:
    """Get a specific field by name

     Retrieves detailed information about a specific field within a record type.
    Searches through all fields in the record type and returns the matching field's
    metadata including name, UUID, and type.

    Args:
        uuid (str):
        field_name (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RecordField
    """

    return sync_detailed(
        uuid=uuid,
        field_name=field_name,
        client=client,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    uuid: str,
    field_name: str,
    *,
    client: AuthenticatedClient | Client,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | RecordField]:
    """Get a specific field by name

     Retrieves detailed information about a specific field within a record type.
    Searches through all fields in the record type and returns the matching field's
    metadata including name, UUID, and type.

    Args:
        uuid (str):
        field_name (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RecordField]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        field_name=field_name,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    uuid: str,
    field_name: str,
    *,
    client: AuthenticatedClient | Client,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | RecordField | None:
    """Get a specific field by name

     Retrieves detailed information about a specific field within a record type.
    Searches through all fields in the record type and returns the matching field's
    metadata including name, UUID, and type.

    Args:
        uuid (str):
        field_name (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RecordField
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            field_name=field_name,
            client=client,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
