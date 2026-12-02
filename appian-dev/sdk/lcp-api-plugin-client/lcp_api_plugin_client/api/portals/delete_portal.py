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
        "url": "/portals/{uuid}".format(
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
    """Delete a portal

     Permanently deletes an Appian Portal design object by its UUID. This operation cannot be undone.

    **Implementation**: Backed by PortalHandler.deletePortal()

    **A published portal is unpublished first**, as the Appian designer's delete does, so its public
    internet address stops resolving rather than outliving the design object that could have taken it
    down. The teardown is part of the delete: if it fails, nothing is deleted and a 500 explains why,
    leaving the portal in place so unpublishing can be retried. A portal that is not published is
    deleted without any teardown.

    **Behavior**:
    - Resolves the UUID via PortalService
    - Validates versionId if provided
    - Unpublishes the portal if it is published
    - Returns 204 No Content on successful deletion
    - Returns 404 if the portal does not exist, 403 if the caller cannot access it
    - Returns 503 if the portal is published but the publish subsystem is unavailable, since deleting it
    then would leave its public address serving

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
    """Delete a portal

     Permanently deletes an Appian Portal design object by its UUID. This operation cannot be undone.

    **Implementation**: Backed by PortalHandler.deletePortal()

    **A published portal is unpublished first**, as the Appian designer's delete does, so its public
    internet address stops resolving rather than outliving the design object that could have taken it
    down. The teardown is part of the delete: if it fails, nothing is deleted and a 500 explains why,
    leaving the portal in place so unpublishing can be retried. A portal that is not published is
    deleted without any teardown.

    **Behavior**:
    - Resolves the UUID via PortalService
    - Validates versionId if provided
    - Unpublishes the portal if it is published
    - Returns 204 No Content on successful deletion
    - Returns 404 if the portal does not exist, 403 if the caller cannot access it
    - Returns 503 if the portal is published but the publish subsystem is unavailable, since deleting it
    then would leave its public address serving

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
    """Delete a portal

     Permanently deletes an Appian Portal design object by its UUID. This operation cannot be undone.

    **Implementation**: Backed by PortalHandler.deletePortal()

    **A published portal is unpublished first**, as the Appian designer's delete does, so its public
    internet address stops resolving rather than outliving the design object that could have taken it
    down. The teardown is part of the delete: if it fails, nothing is deleted and a 500 explains why,
    leaving the portal in place so unpublishing can be retried. A portal that is not published is
    deleted without any teardown.

    **Behavior**:
    - Resolves the UUID via PortalService
    - Validates versionId if provided
    - Unpublishes the portal if it is published
    - Returns 204 No Content on successful deletion
    - Returns 404 if the portal does not exist, 403 if the caller cannot access it
    - Returns 503 if the portal is published but the publish subsystem is unavailable, since deleting it
    then would leave its public address serving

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
    """Delete a portal

     Permanently deletes an Appian Portal design object by its UUID. This operation cannot be undone.

    **Implementation**: Backed by PortalHandler.deletePortal()

    **A published portal is unpublished first**, as the Appian designer's delete does, so its public
    internet address stops resolving rather than outliving the design object that could have taken it
    down. The teardown is part of the delete: if it fails, nothing is deleted and a 500 explains why,
    leaving the portal in place so unpublishing can be retried. A portal that is not published is
    deleted without any teardown.

    **Behavior**:
    - Resolves the UUID via PortalService
    - Validates versionId if provided
    - Unpublishes the portal if it is published
    - Returns 204 No Content on successful deletion
    - Returns 404 if the portal does not exist, 403 if the caller cannot access it
    - Returns 503 if the portal is published but the publish subsystem is unavailable, since deleting it
    then would leave its public address serving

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
