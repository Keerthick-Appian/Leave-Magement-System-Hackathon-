from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.create_data_store_request import CreateDataStoreRequest
from ...models.data_store_detail import DataStoreDetail
from ...models.data_store_publish_failure import DataStorePublishFailure
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: CreateDataStoreRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/data-stores",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> DataStoreDetail | DataStorePublishFailure | Error | None:
    if response.status_code == 201:
        response_201 = DataStoreDetail.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())

        return response_409

    if response.status_code == 422:
        response_422 = DataStorePublishFailure.from_dict(response.json())

        return response_422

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
) -> Response[DataStoreDetail | DataStorePublishFailure | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateDataStoreRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[DataStoreDetail | DataStorePublishFailure | Error]:
    """Create a data store

     Creates a data store, associates it with an application, and publishes it.

    **Creating always publishes.** The platform's ``createVersion`` is save-draft, validate and publish
    in one call, and there is no endpoint here that saves a draft without publishing. An unpublished
    data store maps nothing and can be queried through by nothing, so a create that stopped at a draft
    would report success for an object that does not yet do its job. For the same reason at least one
    entity is required — a published store that maps no custom data type is writable by nothing.

    **A failed publish is not a no-op.** The platform saves the draft before it validates, and keeps it.
    A 422 therefore reports ``draftSaved`` and the draft's uuid so the caller can fix it (PUT /data-
    stores/{uuid}) or delete it. Rolling it back would discard both the caller's work and the object the
    validation errors refer to.

    **Implementation**: Backed by DataStoreHandler.createDataStore()

    Args:
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (CreateDataStoreRequest): Request body for creating and publishing a data store.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DataStoreDetail | DataStorePublishFailure | Error]
    """

    kwargs = _get_kwargs(
        body=body,
        x_appian_api_version=x_appian_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: CreateDataStoreRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> DataStoreDetail | DataStorePublishFailure | Error | None:
    """Create a data store

     Creates a data store, associates it with an application, and publishes it.

    **Creating always publishes.** The platform's ``createVersion`` is save-draft, validate and publish
    in one call, and there is no endpoint here that saves a draft without publishing. An unpublished
    data store maps nothing and can be queried through by nothing, so a create that stopped at a draft
    would report success for an object that does not yet do its job. For the same reason at least one
    entity is required — a published store that maps no custom data type is writable by nothing.

    **A failed publish is not a no-op.** The platform saves the draft before it validates, and keeps it.
    A 422 therefore reports ``draftSaved`` and the draft's uuid so the caller can fix it (PUT /data-
    stores/{uuid}) or delete it. Rolling it back would discard both the caller's work and the object the
    validation errors refer to.

    **Implementation**: Backed by DataStoreHandler.createDataStore()

    Args:
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (CreateDataStoreRequest): Request body for creating and publishing a data store.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DataStoreDetail | DataStorePublishFailure | Error
    """

    return sync_detailed(
        client=client,
        body=body,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateDataStoreRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[DataStoreDetail | DataStorePublishFailure | Error]:
    """Create a data store

     Creates a data store, associates it with an application, and publishes it.

    **Creating always publishes.** The platform's ``createVersion`` is save-draft, validate and publish
    in one call, and there is no endpoint here that saves a draft without publishing. An unpublished
    data store maps nothing and can be queried through by nothing, so a create that stopped at a draft
    would report success for an object that does not yet do its job. For the same reason at least one
    entity is required — a published store that maps no custom data type is writable by nothing.

    **A failed publish is not a no-op.** The platform saves the draft before it validates, and keeps it.
    A 422 therefore reports ``draftSaved`` and the draft's uuid so the caller can fix it (PUT /data-
    stores/{uuid}) or delete it. Rolling it back would discard both the caller's work and the object the
    validation errors refer to.

    **Implementation**: Backed by DataStoreHandler.createDataStore()

    Args:
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (CreateDataStoreRequest): Request body for creating and publishing a data store.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DataStoreDetail | DataStorePublishFailure | Error]
    """

    kwargs = _get_kwargs(
        body=body,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: CreateDataStoreRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> DataStoreDetail | DataStorePublishFailure | Error | None:
    """Create a data store

     Creates a data store, associates it with an application, and publishes it.

    **Creating always publishes.** The platform's ``createVersion`` is save-draft, validate and publish
    in one call, and there is no endpoint here that saves a draft without publishing. An unpublished
    data store maps nothing and can be queried through by nothing, so a create that stopped at a draft
    would report success for an object that does not yet do its job. For the same reason at least one
    entity is required — a published store that maps no custom data type is writable by nothing.

    **A failed publish is not a no-op.** The platform saves the draft before it validates, and keeps it.
    A 422 therefore reports ``draftSaved`` and the draft's uuid so the caller can fix it (PUT /data-
    stores/{uuid}) or delete it. Rolling it back would discard both the caller's work and the object the
    validation errors refer to.

    **Implementation**: Backed by DataStoreHandler.createDataStore()

    Args:
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (CreateDataStoreRequest): Request body for creating and publishing a data store.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DataStoreDetail | DataStorePublishFailure | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
