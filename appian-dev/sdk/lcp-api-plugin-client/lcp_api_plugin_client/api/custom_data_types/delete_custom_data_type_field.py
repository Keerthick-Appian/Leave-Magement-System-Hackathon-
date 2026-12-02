from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.custom_data_type_field_mutation_result import CustomDataTypeFieldMutationResult
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    field_name: str,
    *,
    type_reference: str,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    params: dict[str, Any] = {}

    params["typeReference"] = type_reference

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/custom-data-types/fields/{field_name}".format(
            field_name=quote(str(field_name), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CustomDataTypeFieldMutationResult | Error | None:
    if response.status_code == 200:
        response_200 = CustomDataTypeFieldMutationResult.from_dict(response.json())

        return response_200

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
) -> Response[CustomDataTypeFieldMutationResult | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    field_name: str,
    *,
    client: AuthenticatedClient | Client,
    type_reference: str,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[CustomDataTypeFieldMutationResult | Error]:
    """Delete a field from a custom data type

     Removes a field from an existing Custom Data Type (CDT) by field name.

    **Implementation**: Backed by CustomDataTypeHandler.deleteCustomDataTypeField()

    Args:
        field_name (str):
        type_reference (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CustomDataTypeFieldMutationResult | Error]
    """

    kwargs = _get_kwargs(
        field_name=field_name,
        type_reference=type_reference,
        x_appian_api_version=x_appian_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    field_name: str,
    *,
    client: AuthenticatedClient | Client,
    type_reference: str,
    x_appian_api_version: str | Unset = UNSET,
) -> CustomDataTypeFieldMutationResult | Error | None:
    """Delete a field from a custom data type

     Removes a field from an existing Custom Data Type (CDT) by field name.

    **Implementation**: Backed by CustomDataTypeHandler.deleteCustomDataTypeField()

    Args:
        field_name (str):
        type_reference (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CustomDataTypeFieldMutationResult | Error
    """

    return sync_detailed(
        field_name=field_name,
        client=client,
        type_reference=type_reference,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    field_name: str,
    *,
    client: AuthenticatedClient | Client,
    type_reference: str,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[CustomDataTypeFieldMutationResult | Error]:
    """Delete a field from a custom data type

     Removes a field from an existing Custom Data Type (CDT) by field name.

    **Implementation**: Backed by CustomDataTypeHandler.deleteCustomDataTypeField()

    Args:
        field_name (str):
        type_reference (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CustomDataTypeFieldMutationResult | Error]
    """

    kwargs = _get_kwargs(
        field_name=field_name,
        type_reference=type_reference,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    field_name: str,
    *,
    client: AuthenticatedClient | Client,
    type_reference: str,
    x_appian_api_version: str | Unset = UNSET,
) -> CustomDataTypeFieldMutationResult | Error | None:
    """Delete a field from a custom data type

     Removes a field from an existing Custom Data Type (CDT) by field name.

    **Implementation**: Backed by CustomDataTypeHandler.deleteCustomDataTypeField()

    Args:
        field_name (str):
        type_reference (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CustomDataTypeFieldMutationResult | Error
    """

    return (
        await asyncio_detailed(
            field_name=field_name,
            client=client,
            type_reference=type_reference,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
