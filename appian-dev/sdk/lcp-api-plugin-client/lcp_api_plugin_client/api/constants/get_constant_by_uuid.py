from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.constant import Constant
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    uuid: str,
    *,
    version: str | Unset = UNSET,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    params: dict[str, Any] = {}

    params["version"] = version

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/constants/{uuid}".format(
            uuid=quote(str(uuid), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Constant | Error | None:
    if response.status_code == 200:
        response_200 = Constant.from_dict(response.json())

        return response_200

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Constant | Error]:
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
    version: str | Unset = UNSET,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Constant | Error]:
    """Get constant by Appian UUID

     Retrieves detailed information about a specific constant by its Appian UUID.
    Returns complete constant details including type and value.

    **Implementation**: Backed by ConstantFunctions.getConstantByAppianId()

    **Important**: The uuid parameter is an Appian UUID (String) in Appian's custom format,
    not a database ID or standard java.util.UUID. This function uses ContentService.getIdByUuid()
    to convert the UUID to a database ID, then retrieves the content.

    Args:
        uuid (str):
        version (str | Unset):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Constant | Error]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        version=version,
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
    version: str | Unset = UNSET,
    x_appian_api_version: str | Unset = UNSET,
) -> Constant | Error | None:
    """Get constant by Appian UUID

     Retrieves detailed information about a specific constant by its Appian UUID.
    Returns complete constant details including type and value.

    **Implementation**: Backed by ConstantFunctions.getConstantByAppianId()

    **Important**: The uuid parameter is an Appian UUID (String) in Appian's custom format,
    not a database ID or standard java.util.UUID. This function uses ContentService.getIdByUuid()
    to convert the UUID to a database ID, then retrieves the content.

    Args:
        uuid (str):
        version (str | Unset):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Constant | Error
    """

    return sync_detailed(
        uuid=uuid,
        client=client,
        version=version,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    uuid: str,
    *,
    client: AuthenticatedClient | Client,
    version: str | Unset = UNSET,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Constant | Error]:
    """Get constant by Appian UUID

     Retrieves detailed information about a specific constant by its Appian UUID.
    Returns complete constant details including type and value.

    **Implementation**: Backed by ConstantFunctions.getConstantByAppianId()

    **Important**: The uuid parameter is an Appian UUID (String) in Appian's custom format,
    not a database ID or standard java.util.UUID. This function uses ContentService.getIdByUuid()
    to convert the UUID to a database ID, then retrieves the content.

    Args:
        uuid (str):
        version (str | Unset):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Constant | Error]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        version=version,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    uuid: str,
    *,
    client: AuthenticatedClient | Client,
    version: str | Unset = UNSET,
    x_appian_api_version: str | Unset = UNSET,
) -> Constant | Error | None:
    """Get constant by Appian UUID

     Retrieves detailed information about a specific constant by its Appian UUID.
    Returns complete constant details including type and value.

    **Implementation**: Backed by ConstantFunctions.getConstantByAppianId()

    **Important**: The uuid parameter is an Appian UUID (String) in Appian's custom format,
    not a database ID or standard java.util.UUID. This function uses ContentService.getIdByUuid()
    to convert the UUID to a database ID, then retrieves the content.

    Args:
        uuid (str):
        version (str | Unset):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Constant | Error
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            version=version,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
