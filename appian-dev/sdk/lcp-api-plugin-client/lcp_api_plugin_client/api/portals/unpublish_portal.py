from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.portal_publish_result import PortalPublishResult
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
        "method": "post",
        "url": "/portals/{uuid}/unpublish".format(
            uuid=quote(str(uuid), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | PortalPublishResult | None:
    if response.status_code == 200:
        response_200 = PortalPublishResult.from_dict(response.json())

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
) -> Response[Error | PortalPublishResult]:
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
) -> Response[Error | PortalPublishResult]:
    """Unpublish a portal

     Unpublishes an Appian Portal, tearing down the serverless webapp behind its public internet address.
    The design object is not deleted and can be published again.

    **Implementation**: Backed by PortalHandler.unpublishPortal()

    **This is synchronous**, unlike publish: the teardown completes before the call returns, so the
    response reports `completed: true` and its `publish` block is the final state.

    **The public URL stops resolving.** Existing links and bookmarks to it break immediately.

    **Clears `shouldPublish`** so that a later save from the designer does not re-publish the portal.

    **Unpublishing an already-unpublished portal succeeds.** The publish subsystem tolerates a webapp
    that is already gone, so a repeated call is not an error.

    **Requires editor access** to the portal.

    There is no need to call this before deleting a portal: DELETE /portals/{uuid} unpublishes a
    published portal itself.

    Args:
        uuid (str):
        version_id (str | Unset):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PortalPublishResult]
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
) -> Error | PortalPublishResult | None:
    """Unpublish a portal

     Unpublishes an Appian Portal, tearing down the serverless webapp behind its public internet address.
    The design object is not deleted and can be published again.

    **Implementation**: Backed by PortalHandler.unpublishPortal()

    **This is synchronous**, unlike publish: the teardown completes before the call returns, so the
    response reports `completed: true` and its `publish` block is the final state.

    **The public URL stops resolving.** Existing links and bookmarks to it break immediately.

    **Clears `shouldPublish`** so that a later save from the designer does not re-publish the portal.

    **Unpublishing an already-unpublished portal succeeds.** The publish subsystem tolerates a webapp
    that is already gone, so a repeated call is not an error.

    **Requires editor access** to the portal.

    There is no need to call this before deleting a portal: DELETE /portals/{uuid} unpublishes a
    published portal itself.

    Args:
        uuid (str):
        version_id (str | Unset):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PortalPublishResult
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
) -> Response[Error | PortalPublishResult]:
    """Unpublish a portal

     Unpublishes an Appian Portal, tearing down the serverless webapp behind its public internet address.
    The design object is not deleted and can be published again.

    **Implementation**: Backed by PortalHandler.unpublishPortal()

    **This is synchronous**, unlike publish: the teardown completes before the call returns, so the
    response reports `completed: true` and its `publish` block is the final state.

    **The public URL stops resolving.** Existing links and bookmarks to it break immediately.

    **Clears `shouldPublish`** so that a later save from the designer does not re-publish the portal.

    **Unpublishing an already-unpublished portal succeeds.** The publish subsystem tolerates a webapp
    that is already gone, so a repeated call is not an error.

    **Requires editor access** to the portal.

    There is no need to call this before deleting a portal: DELETE /portals/{uuid} unpublishes a
    published portal itself.

    Args:
        uuid (str):
        version_id (str | Unset):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PortalPublishResult]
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
) -> Error | PortalPublishResult | None:
    """Unpublish a portal

     Unpublishes an Appian Portal, tearing down the serverless webapp behind its public internet address.
    The design object is not deleted and can be published again.

    **Implementation**: Backed by PortalHandler.unpublishPortal()

    **This is synchronous**, unlike publish: the teardown completes before the call returns, so the
    response reports `completed: true` and its `publish` block is the final state.

    **The public URL stops resolving.** Existing links and bookmarks to it break immediately.

    **Clears `shouldPublish`** so that a later save from the designer does not re-publish the portal.

    **Unpublishing an already-unpublished portal succeeds.** The publish subsystem tolerates a webapp
    that is already gone, so a repeated call is not an error.

    **Requires editor access** to the portal.

    There is no need to call this before deleting a portal: DELETE /portals/{uuid} unpublishes a
    published portal itself.

    Args:
        uuid (str):
        version_id (str | Unset):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PortalPublishResult
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            version_id=version_id,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
