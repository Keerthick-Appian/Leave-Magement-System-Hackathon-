from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.data_store_detail import DataStoreDetail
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
        "url": "/data-stores/{uuid}".format(
            uuid=quote(str(uuid), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> DataStoreDetail | Error | None:
    if response.status_code == 200:
        response_200 = DataStoreDetail.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())

        return response_409

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[DataStoreDetail | Error]:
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
) -> Response[DataStoreDetail | Error]:
    """Get a data store by UUID

     Retrieves one data store with its entities resolved to type references.

    A data store has a draft and zero or more published versions, and the two can differ. This returns
    the **latest published version** by default, because that is the one the platform actually queries
    through. Use ``?version=draft`` or ``?version=<n>`` to reach the others.

    A store that has never been published has no default representation and is answered as 409 rather
    than 404: the object exists, and a caller told "not found" would reasonably conclude it had the
    wrong uuid.

    **Implementation**: Backed by DataStoreHandler.getDataStore()

    Args:
        uuid (str):
        version (str | Unset):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DataStoreDetail | Error]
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
) -> DataStoreDetail | Error | None:
    """Get a data store by UUID

     Retrieves one data store with its entities resolved to type references.

    A data store has a draft and zero or more published versions, and the two can differ. This returns
    the **latest published version** by default, because that is the one the platform actually queries
    through. Use ``?version=draft`` or ``?version=<n>`` to reach the others.

    A store that has never been published has no default representation and is answered as 409 rather
    than 404: the object exists, and a caller told "not found" would reasonably conclude it had the
    wrong uuid.

    **Implementation**: Backed by DataStoreHandler.getDataStore()

    Args:
        uuid (str):
        version (str | Unset):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DataStoreDetail | Error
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
) -> Response[DataStoreDetail | Error]:
    """Get a data store by UUID

     Retrieves one data store with its entities resolved to type references.

    A data store has a draft and zero or more published versions, and the two can differ. This returns
    the **latest published version** by default, because that is the one the platform actually queries
    through. Use ``?version=draft`` or ``?version=<n>`` to reach the others.

    A store that has never been published has no default representation and is answered as 409 rather
    than 404: the object exists, and a caller told "not found" would reasonably conclude it had the
    wrong uuid.

    **Implementation**: Backed by DataStoreHandler.getDataStore()

    Args:
        uuid (str):
        version (str | Unset):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DataStoreDetail | Error]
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
) -> DataStoreDetail | Error | None:
    """Get a data store by UUID

     Retrieves one data store with its entities resolved to type references.

    A data store has a draft and zero or more published versions, and the two can differ. This returns
    the **latest published version** by default, because that is the one the platform actually queries
    through. Use ``?version=draft`` or ``?version=<n>`` to reach the others.

    A store that has never been published has no default representation and is answered as 409 rather
    than 404: the object exists, and a caller told "not found" would reasonably conclude it had the
    wrong uuid.

    **Implementation**: Backed by DataStoreHandler.getDataStore()

    Args:
        uuid (str):
        version (str | Unset):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DataStoreDetail | Error
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            version=version,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
