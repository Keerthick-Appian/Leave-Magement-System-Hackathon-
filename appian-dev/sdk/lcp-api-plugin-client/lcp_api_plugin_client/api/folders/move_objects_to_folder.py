from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.move_objects_request import MoveObjectsRequest
from ...models.move_objects_to_folder_response_200 import MoveObjectsToFolderResponse200
from ...types import UNSET, Response, Unset


def _get_kwargs(
    uuid: str,
    *,
    body: MoveObjectsRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/folders/{uuid}/move-objects".format(
            uuid=quote(str(uuid), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | MoveObjectsToFolderResponse200 | None:
    if response.status_code == 200:
        response_200 = MoveObjectsToFolderResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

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
) -> Response[Error | MoveObjectsToFolderResponse200]:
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
    body: MoveObjectsRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | MoveObjectsToFolderResponse200]:
    """Move objects into a folder

     Moves one or more objects into the folder identified by {uuid}. Uses the same move operation the
    Designer performs. All UUIDs are resolved before any move, so a bad UUID fails the whole batch
    without moving any object.

    Folder containment is enforced, and determines which objects a given folder accepts: a document
    folder holds documents and other document folders; a Knowledge Center (the top of the document
    hierarchy) holds document folders only, not loose documents; a rules folder holds rule objects
    (interfaces, expression rules, constants, decisions, integrations) and other rules folders; and a
    process model folder holds process models and process model subfolders. A move that would violate
    this is rejected with a 400 — the content engine itself does not enforce it, so this endpoint does.

    **Implementation**: Backed by FolderHandler.moveObjectsToFolder()

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (MoveObjectsRequest): Request body for moving content objects into a folder

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MoveObjectsToFolderResponse200]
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
    body: MoveObjectsRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | MoveObjectsToFolderResponse200 | None:
    """Move objects into a folder

     Moves one or more objects into the folder identified by {uuid}. Uses the same move operation the
    Designer performs. All UUIDs are resolved before any move, so a bad UUID fails the whole batch
    without moving any object.

    Folder containment is enforced, and determines which objects a given folder accepts: a document
    folder holds documents and other document folders; a Knowledge Center (the top of the document
    hierarchy) holds document folders only, not loose documents; a rules folder holds rule objects
    (interfaces, expression rules, constants, decisions, integrations) and other rules folders; and a
    process model folder holds process models and process model subfolders. A move that would violate
    this is rejected with a 400 — the content engine itself does not enforce it, so this endpoint does.

    **Implementation**: Backed by FolderHandler.moveObjectsToFolder()

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (MoveObjectsRequest): Request body for moving content objects into a folder

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MoveObjectsToFolderResponse200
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
    body: MoveObjectsRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | MoveObjectsToFolderResponse200]:
    """Move objects into a folder

     Moves one or more objects into the folder identified by {uuid}. Uses the same move operation the
    Designer performs. All UUIDs are resolved before any move, so a bad UUID fails the whole batch
    without moving any object.

    Folder containment is enforced, and determines which objects a given folder accepts: a document
    folder holds documents and other document folders; a Knowledge Center (the top of the document
    hierarchy) holds document folders only, not loose documents; a rules folder holds rule objects
    (interfaces, expression rules, constants, decisions, integrations) and other rules folders; and a
    process model folder holds process models and process model subfolders. A move that would violate
    this is rejected with a 400 — the content engine itself does not enforce it, so this endpoint does.

    **Implementation**: Backed by FolderHandler.moveObjectsToFolder()

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (MoveObjectsRequest): Request body for moving content objects into a folder

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MoveObjectsToFolderResponse200]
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
    body: MoveObjectsRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | MoveObjectsToFolderResponse200 | None:
    """Move objects into a folder

     Moves one or more objects into the folder identified by {uuid}. Uses the same move operation the
    Designer performs. All UUIDs are resolved before any move, so a bad UUID fails the whole batch
    without moving any object.

    Folder containment is enforced, and determines which objects a given folder accepts: a document
    folder holds documents and other document folders; a Knowledge Center (the top of the document
    hierarchy) holds document folders only, not loose documents; a rules folder holds rule objects
    (interfaces, expression rules, constants, decisions, integrations) and other rules folders; and a
    process model folder holds process models and process model subfolders. A move that would violate
    this is rejected with a 400 — the content engine itself does not enforce it, so this endpoint does.

    **Implementation**: Backed by FolderHandler.moveObjectsToFolder()

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (MoveObjectsRequest): Request body for moving content objects into a folder

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MoveObjectsToFolderResponse200
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
