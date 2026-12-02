from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.data_store_detail import DataStoreDetail
from ...models.data_store_update_publish_failure import DataStoreUpdatePublishFailure
from ...models.error import Error
from ...models.update_data_store_request import UpdateDataStoreRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    uuid: str,
    *,
    body: UpdateDataStoreRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/data-stores/{uuid}".format(
            uuid=quote(str(uuid), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> DataStoreDetail | DataStoreUpdatePublishFailure | Error | None:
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

    if response.status_code == 422:
        response_422 = DataStoreUpdatePublishFailure.from_dict(response.json())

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
) -> Response[DataStoreDetail | DataStoreUpdatePublishFailure | Error]:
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
    body: UpdateDataStoreRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[DataStoreDetail | DataStoreUpdatePublishFailure | Error]:
    """Update a data store

     Updates a data store and republishes it. This is how an entity is added to an existing store.

    **Absent means unchanged.** Every field is optional; one that is not sent is left as it stands. A
    caller adding an entity does not have to restate the store's name and data source to keep them.

    **The base is the latest version, not the latest published one.** A store whose publish failed
    exists only as a draft, and that is precisely the store a caller most needs to edit — so the update
    patches whichever version is current.

    **``entities`` is the complete desired list, and it is reconciled rather than replaced.** Entities
    are matched against the stored ones by *type* (a store maps each custom data type at most once, so
    type is a unique key within one store) and the stored entity is kept. This matters because an
    entity's identity is a uuid the platform mints and this API cannot supply: rebuilding the list would
    present every unchanged entity as brand new and every original as removed, silently dropping and
    recreating mappings. Matching on type also means renaming an entity is stored as a rename of the
    same mapping rather than a drop and an add.

    **Removing an entity has to be asked for.** Because ``entities`` is the whole list, the way to add
    one is to send the others back — and omitting one by accident unmaps a custom data type, breaking
    every query and write against it while leaving the table behind. A request that would remove an
    entity is refused with 409 naming the entities at risk unless it sets ``allowEntityRemoval``.

    **``updateSchemaOnPublish`` defaults to false here**, the opposite of the create. On a create there
    is no existing data to lose; an update runs against tables that may hold data, so altering them is
    opt-in.

    **Implementation**: Backed by DataStoreHandler.updateDataStore()

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateDataStoreRequest): Request body for updating and republishing a data store.
            Every field is optional and an absent one is left as it stands.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DataStoreDetail | DataStoreUpdatePublishFailure | Error]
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
    body: UpdateDataStoreRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> DataStoreDetail | DataStoreUpdatePublishFailure | Error | None:
    """Update a data store

     Updates a data store and republishes it. This is how an entity is added to an existing store.

    **Absent means unchanged.** Every field is optional; one that is not sent is left as it stands. A
    caller adding an entity does not have to restate the store's name and data source to keep them.

    **The base is the latest version, not the latest published one.** A store whose publish failed
    exists only as a draft, and that is precisely the store a caller most needs to edit — so the update
    patches whichever version is current.

    **``entities`` is the complete desired list, and it is reconciled rather than replaced.** Entities
    are matched against the stored ones by *type* (a store maps each custom data type at most once, so
    type is a unique key within one store) and the stored entity is kept. This matters because an
    entity's identity is a uuid the platform mints and this API cannot supply: rebuilding the list would
    present every unchanged entity as brand new and every original as removed, silently dropping and
    recreating mappings. Matching on type also means renaming an entity is stored as a rename of the
    same mapping rather than a drop and an add.

    **Removing an entity has to be asked for.** Because ``entities`` is the whole list, the way to add
    one is to send the others back — and omitting one by accident unmaps a custom data type, breaking
    every query and write against it while leaving the table behind. A request that would remove an
    entity is refused with 409 naming the entities at risk unless it sets ``allowEntityRemoval``.

    **``updateSchemaOnPublish`` defaults to false here**, the opposite of the create. On a create there
    is no existing data to lose; an update runs against tables that may hold data, so altering them is
    opt-in.

    **Implementation**: Backed by DataStoreHandler.updateDataStore()

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateDataStoreRequest): Request body for updating and republishing a data store.
            Every field is optional and an absent one is left as it stands.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DataStoreDetail | DataStoreUpdatePublishFailure | Error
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
    body: UpdateDataStoreRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[DataStoreDetail | DataStoreUpdatePublishFailure | Error]:
    """Update a data store

     Updates a data store and republishes it. This is how an entity is added to an existing store.

    **Absent means unchanged.** Every field is optional; one that is not sent is left as it stands. A
    caller adding an entity does not have to restate the store's name and data source to keep them.

    **The base is the latest version, not the latest published one.** A store whose publish failed
    exists only as a draft, and that is precisely the store a caller most needs to edit — so the update
    patches whichever version is current.

    **``entities`` is the complete desired list, and it is reconciled rather than replaced.** Entities
    are matched against the stored ones by *type* (a store maps each custom data type at most once, so
    type is a unique key within one store) and the stored entity is kept. This matters because an
    entity's identity is a uuid the platform mints and this API cannot supply: rebuilding the list would
    present every unchanged entity as brand new and every original as removed, silently dropping and
    recreating mappings. Matching on type also means renaming an entity is stored as a rename of the
    same mapping rather than a drop and an add.

    **Removing an entity has to be asked for.** Because ``entities`` is the whole list, the way to add
    one is to send the others back — and omitting one by accident unmaps a custom data type, breaking
    every query and write against it while leaving the table behind. A request that would remove an
    entity is refused with 409 naming the entities at risk unless it sets ``allowEntityRemoval``.

    **``updateSchemaOnPublish`` defaults to false here**, the opposite of the create. On a create there
    is no existing data to lose; an update runs against tables that may hold data, so altering them is
    opt-in.

    **Implementation**: Backed by DataStoreHandler.updateDataStore()

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateDataStoreRequest): Request body for updating and republishing a data store.
            Every field is optional and an absent one is left as it stands.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DataStoreDetail | DataStoreUpdatePublishFailure | Error]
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
    body: UpdateDataStoreRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> DataStoreDetail | DataStoreUpdatePublishFailure | Error | None:
    """Update a data store

     Updates a data store and republishes it. This is how an entity is added to an existing store.

    **Absent means unchanged.** Every field is optional; one that is not sent is left as it stands. A
    caller adding an entity does not have to restate the store's name and data source to keep them.

    **The base is the latest version, not the latest published one.** A store whose publish failed
    exists only as a draft, and that is precisely the store a caller most needs to edit — so the update
    patches whichever version is current.

    **``entities`` is the complete desired list, and it is reconciled rather than replaced.** Entities
    are matched against the stored ones by *type* (a store maps each custom data type at most once, so
    type is a unique key within one store) and the stored entity is kept. This matters because an
    entity's identity is a uuid the platform mints and this API cannot supply: rebuilding the list would
    present every unchanged entity as brand new and every original as removed, silently dropping and
    recreating mappings. Matching on type also means renaming an entity is stored as a rename of the
    same mapping rather than a drop and an add.

    **Removing an entity has to be asked for.** Because ``entities`` is the whole list, the way to add
    one is to send the others back — and omitting one by accident unmaps a custom data type, breaking
    every query and write against it while leaving the table behind. A request that would remove an
    entity is refused with 409 naming the entities at risk unless it sets ``allowEntityRemoval``.

    **``updateSchemaOnPublish`` defaults to false here**, the opposite of the create. On a create there
    is no existing data to lose; an update runs against tables that may hold data, so altering them is
    opt-in.

    **Implementation**: Backed by DataStoreHandler.updateDataStore()

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateDataStoreRequest): Request body for updating and republishing a data store.
            Every field is optional and an absent one is left as it stands.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DataStoreDetail | DataStoreUpdatePublishFailure | Error
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
