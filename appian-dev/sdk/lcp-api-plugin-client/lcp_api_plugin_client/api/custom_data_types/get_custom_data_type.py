from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.custom_data_type_detail import CustomDataTypeDetail
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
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
        "method": "get",
        "url": "/custom-data-types/by-reference",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CustomDataTypeDetail | Error | None:
    if response.status_code == 200:
        response_200 = CustomDataTypeDetail.from_dict(response.json())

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
) -> Response[CustomDataTypeDetail | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    type_reference: str,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[CustomDataTypeDetail | Error]:
    """Get a custom data type by type reference

     Retrieves the full detail of a Custom Data Type (CDT) identified by its qualified XML name.

    **Implementation**: Backed by CustomDataTypeHandler.getCustomDataType()

    Args:
        type_reference (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CustomDataTypeDetail | Error]
    """

    kwargs = _get_kwargs(
        type_reference=type_reference,
        x_appian_api_version=x_appian_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    type_reference: str,
    x_appian_api_version: str | Unset = UNSET,
) -> CustomDataTypeDetail | Error | None:
    """Get a custom data type by type reference

     Retrieves the full detail of a Custom Data Type (CDT) identified by its qualified XML name.

    **Implementation**: Backed by CustomDataTypeHandler.getCustomDataType()

    Args:
        type_reference (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CustomDataTypeDetail | Error
    """

    return sync_detailed(
        client=client,
        type_reference=type_reference,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    type_reference: str,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[CustomDataTypeDetail | Error]:
    """Get a custom data type by type reference

     Retrieves the full detail of a Custom Data Type (CDT) identified by its qualified XML name.

    **Implementation**: Backed by CustomDataTypeHandler.getCustomDataType()

    Args:
        type_reference (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CustomDataTypeDetail | Error]
    """

    kwargs = _get_kwargs(
        type_reference=type_reference,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    type_reference: str,
    x_appian_api_version: str | Unset = UNSET,
) -> CustomDataTypeDetail | Error | None:
    """Get a custom data type by type reference

     Retrieves the full detail of a Custom Data Type (CDT) identified by its qualified XML name.

    **Implementation**: Backed by CustomDataTypeHandler.getCustomDataType()

    Args:
        type_reference (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CustomDataTypeDetail | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            type_reference=type_reference,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
