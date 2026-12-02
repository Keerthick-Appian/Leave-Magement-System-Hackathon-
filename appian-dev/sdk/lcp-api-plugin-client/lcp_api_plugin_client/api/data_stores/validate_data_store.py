from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.data_store_validation_result import DataStoreValidationResult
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
        "method": "post",
        "url": "/data-stores/{uuid}/validate".format(
            uuid=quote(str(uuid), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> DataStoreValidationResult | Error | None:
    if response.status_code == 200:
        response_200 = DataStoreValidationResult.from_dict(response.json())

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
) -> Response[DataStoreValidationResult | Error]:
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
) -> Response[DataStoreValidationResult | Error]:
    """Validate a data store

     Validates a data store as it currently stands, without changing it.

    A POST rather than a GET because validating reaches out to the data source: it is a request to go
    and look, not a property of the store that could be cached.

    Takes the same ``?version`` as the get and defaults the same way, so "validate what I just read"
    needs no second spelling.

    The three result categories are reported separately because they are fixed in different places: a
    ``dataSource`` item means the JNDI key does not reach a database, a ``mappingAnnotations`` item
    means a JPA annotation on the custom data type is wrong, and a ``schema`` item means the tables do
    not match what the annotations describe. Each category is always present as an array — an empty
    array is a measurement, not an omission.

    **Implementation**: Backed by DataStoreHandler.validateDataStore()

    Args:
        uuid (str):
        version (str | Unset):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DataStoreValidationResult | Error]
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
) -> DataStoreValidationResult | Error | None:
    """Validate a data store

     Validates a data store as it currently stands, without changing it.

    A POST rather than a GET because validating reaches out to the data source: it is a request to go
    and look, not a property of the store that could be cached.

    Takes the same ``?version`` as the get and defaults the same way, so "validate what I just read"
    needs no second spelling.

    The three result categories are reported separately because they are fixed in different places: a
    ``dataSource`` item means the JNDI key does not reach a database, a ``mappingAnnotations`` item
    means a JPA annotation on the custom data type is wrong, and a ``schema`` item means the tables do
    not match what the annotations describe. Each category is always present as an array — an empty
    array is a measurement, not an omission.

    **Implementation**: Backed by DataStoreHandler.validateDataStore()

    Args:
        uuid (str):
        version (str | Unset):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DataStoreValidationResult | Error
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
) -> Response[DataStoreValidationResult | Error]:
    """Validate a data store

     Validates a data store as it currently stands, without changing it.

    A POST rather than a GET because validating reaches out to the data source: it is a request to go
    and look, not a property of the store that could be cached.

    Takes the same ``?version`` as the get and defaults the same way, so "validate what I just read"
    needs no second spelling.

    The three result categories are reported separately because they are fixed in different places: a
    ``dataSource`` item means the JNDI key does not reach a database, a ``mappingAnnotations`` item
    means a JPA annotation on the custom data type is wrong, and a ``schema`` item means the tables do
    not match what the annotations describe. Each category is always present as an array — an empty
    array is a measurement, not an omission.

    **Implementation**: Backed by DataStoreHandler.validateDataStore()

    Args:
        uuid (str):
        version (str | Unset):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DataStoreValidationResult | Error]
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
) -> DataStoreValidationResult | Error | None:
    """Validate a data store

     Validates a data store as it currently stands, without changing it.

    A POST rather than a GET because validating reaches out to the data source: it is a request to go
    and look, not a property of the store that could be cached.

    Takes the same ``?version`` as the get and defaults the same way, so "validate what I just read"
    needs no second spelling.

    The three result categories are reported separately because they are fixed in different places: a
    ``dataSource`` item means the JNDI key does not reach a database, a ``mappingAnnotations`` item
    means a JPA annotation on the custom data type is wrong, and a ``schema`` item means the tables do
    not match what the annotations describe. Each category is always present as an array — an empty
    array is a measurement, not an omission.

    **Implementation**: Backed by DataStoreHandler.validateDataStore()

    Args:
        uuid (str):
        version (str | Unset):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DataStoreValidationResult | Error
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            version=version,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
