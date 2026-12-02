from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    uuid: str,
    *,
    version_id: str | Unset = UNSET,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    params: dict[str, Any] = {}

    params["versionId"] = version_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/record-types/{uuid}".format(
            uuid=quote(str(uuid), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | Error | None:
    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | Error]:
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
    version_id: str | Unset = UNSET,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Any | Error]:
    """Delete a record type

     Permanently deletes an Appian record type by its UUID.
    This operation cannot be undone.

    **Implementation**: Backed by RecordTypeHandler.deleteRecordType()

    **Behavior**:
    - Resolves UUID to record type via RecordTypeDefinitionService
    - Uses RecordTypeDefinitionService to permanently remove the record type
    - Returns 204 No Content on successful deletion
    - Returns 403 if the caller lacks administrator permission on the record type (deleting requires
    more than the viewer rights needed to read it)
    - Returns 404 if the record type does not exist

    Args:
        uuid (str):
        version_id (str | Unset):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        version_id=version_id,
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
    version_id: str | Unset = UNSET,
    x_appian_api_version: str | Unset = UNSET,
) -> Any | Error | None:
    """Delete a record type

     Permanently deletes an Appian record type by its UUID.
    This operation cannot be undone.

    **Implementation**: Backed by RecordTypeHandler.deleteRecordType()

    **Behavior**:
    - Resolves UUID to record type via RecordTypeDefinitionService
    - Uses RecordTypeDefinitionService to permanently remove the record type
    - Returns 204 No Content on successful deletion
    - Returns 403 if the caller lacks administrator permission on the record type (deleting requires
    more than the viewer rights needed to read it)
    - Returns 404 if the record type does not exist

    Args:
        uuid (str):
        version_id (str | Unset):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return sync_detailed(
        uuid=uuid,
        client=client,
        version_id=version_id,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    uuid: str,
    *,
    client: AuthenticatedClient | Client,
    version_id: str | Unset = UNSET,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Any | Error]:
    """Delete a record type

     Permanently deletes an Appian record type by its UUID.
    This operation cannot be undone.

    **Implementation**: Backed by RecordTypeHandler.deleteRecordType()

    **Behavior**:
    - Resolves UUID to record type via RecordTypeDefinitionService
    - Uses RecordTypeDefinitionService to permanently remove the record type
    - Returns 204 No Content on successful deletion
    - Returns 403 if the caller lacks administrator permission on the record type (deleting requires
    more than the viewer rights needed to read it)
    - Returns 404 if the record type does not exist

    Args:
        uuid (str):
        version_id (str | Unset):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        version_id=version_id,
        x_appian_api_version=x_appian_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    uuid: str,
    *,
    client: AuthenticatedClient | Client,
    version_id: str | Unset = UNSET,
    x_appian_api_version: str | Unset = UNSET,
) -> Any | Error | None:
    """Delete a record type

     Permanently deletes an Appian record type by its UUID.
    This operation cannot be undone.

    **Implementation**: Backed by RecordTypeHandler.deleteRecordType()

    **Behavior**:
    - Resolves UUID to record type via RecordTypeDefinitionService
    - Uses RecordTypeDefinitionService to permanently remove the record type
    - Returns 204 No Content on successful deletion
    - Returns 403 if the caller lacks administrator permission on the record type (deleting requires
    more than the viewer rights needed to read it)
    - Returns 404 if the record type does not exist

    Args:
        uuid (str):
        version_id (str | Unset):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            version_id=version_id,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
