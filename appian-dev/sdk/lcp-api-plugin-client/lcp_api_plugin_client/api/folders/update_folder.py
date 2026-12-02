from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.folder import Folder
from ...models.update_folder_request import UpdateFolderRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    uuid: str,
    *,
    body: UpdateFolderRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/folders/{uuid}".format(
            uuid=quote(str(uuid), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | Folder | None:
    if response.status_code == 200:
        response_200 = Folder.from_dict(response.json())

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | Folder]:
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
    body: UpdateFolderRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | Folder]:
    """Update folder metadata

     Updates the metadata of an existing folder in the Appian Knowledge Center.
    Supports partial updates - only the fields provided in the request body will be updated.
    The folder UUID must exist and refer to a valid folder.

    **Implementation**: Backed by FolderHandler.updateFolder()

    **Note**: At least one field (name or description) must be provided for update.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateFolderRequest): Request body for updating an existing folder's metadata

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Folder]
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
    body: UpdateFolderRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | Folder | None:
    """Update folder metadata

     Updates the metadata of an existing folder in the Appian Knowledge Center.
    Supports partial updates - only the fields provided in the request body will be updated.
    The folder UUID must exist and refer to a valid folder.

    **Implementation**: Backed by FolderHandler.updateFolder()

    **Note**: At least one field (name or description) must be provided for update.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateFolderRequest): Request body for updating an existing folder's metadata

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Folder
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
    body: UpdateFolderRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | Folder]:
    """Update folder metadata

     Updates the metadata of an existing folder in the Appian Knowledge Center.
    Supports partial updates - only the fields provided in the request body will be updated.
    The folder UUID must exist and refer to a valid folder.

    **Implementation**: Backed by FolderHandler.updateFolder()

    **Note**: At least one field (name or description) must be provided for update.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateFolderRequest): Request body for updating an existing folder's metadata

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Folder]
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
    body: UpdateFolderRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | Folder | None:
    """Update folder metadata

     Updates the metadata of an existing folder in the Appian Knowledge Center.
    Supports partial updates - only the fields provided in the request body will be updated.
    The folder UUID must exist and refer to a valid folder.

    **Implementation**: Backed by FolderHandler.updateFolder()

    **Note**: At least one field (name or description) must be provided for update.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateFolderRequest): Request body for updating an existing folder's metadata

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Folder
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
