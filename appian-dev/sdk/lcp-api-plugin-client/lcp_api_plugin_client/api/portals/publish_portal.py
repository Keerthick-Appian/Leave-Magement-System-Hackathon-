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
        "url": "/portals/{uuid}/publish".format(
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

    if response.status_code == 202:
        response_202 = PortalPublishResult.from_dict(response.json())

        return response_202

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
    """Publish a portal

     Publishes an Appian Portal, making its pages available at its public internet address to
    unauthenticated users.

    **Implementation**: Backed by PortalHandler.publishPortal()

    **This is normally asynchronous.** The default environment configuration hands the request to the
    publishing queue and returns as soon as it is accepted, so a 200 means "publish requested", not
    "portal published". The response reports `completed: false` in that case, and its `publish` block is
    the state at the moment the request was accepted. Poll GET /portals/{uuid} to see whether the
    publish succeeded: `publish.published` becomes true, or `publish.error` explains the failure.
    Publishing takes on the order of a minute for a small portal and longer for one with many
    precedents.

    An environment running a custom serverless SAIL image publishes inline instead, in which case the
    response reports `completed: true` and is terminal. Callers should not depend on which mode is in
    effect; read `completed`.

    **Publishing has effects outside Appian.** It provisions a serverless webapp and makes the portal's
    pages readable by anyone on the internet, subject only to the portal's service account permissions.
    Everything the pages can query becomes reachable without a login.

    **Sets `shouldPublish`.** This is the same flag the Appian designer's "publish this portal" checkbox
    writes. It is required rather than cosmetic: the queue consumer skips portals whose flag is false,
    so a request that did not set it would be accepted and then silently never happen. As a result, a
    subsequent save from the designer will re-publish the portal.

    **Requires editor access** to the portal, which is more than the viewer access needed to read it.

    **A portal with no page is rejected** with a 400. The queued path performs no validation before
    enqueuing, so this is checked up front rather than failing out of band.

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
    """Publish a portal

     Publishes an Appian Portal, making its pages available at its public internet address to
    unauthenticated users.

    **Implementation**: Backed by PortalHandler.publishPortal()

    **This is normally asynchronous.** The default environment configuration hands the request to the
    publishing queue and returns as soon as it is accepted, so a 200 means "publish requested", not
    "portal published". The response reports `completed: false` in that case, and its `publish` block is
    the state at the moment the request was accepted. Poll GET /portals/{uuid} to see whether the
    publish succeeded: `publish.published` becomes true, or `publish.error` explains the failure.
    Publishing takes on the order of a minute for a small portal and longer for one with many
    precedents.

    An environment running a custom serverless SAIL image publishes inline instead, in which case the
    response reports `completed: true` and is terminal. Callers should not depend on which mode is in
    effect; read `completed`.

    **Publishing has effects outside Appian.** It provisions a serverless webapp and makes the portal's
    pages readable by anyone on the internet, subject only to the portal's service account permissions.
    Everything the pages can query becomes reachable without a login.

    **Sets `shouldPublish`.** This is the same flag the Appian designer's "publish this portal" checkbox
    writes. It is required rather than cosmetic: the queue consumer skips portals whose flag is false,
    so a request that did not set it would be accepted and then silently never happen. As a result, a
    subsequent save from the designer will re-publish the portal.

    **Requires editor access** to the portal, which is more than the viewer access needed to read it.

    **A portal with no page is rejected** with a 400. The queued path performs no validation before
    enqueuing, so this is checked up front rather than failing out of band.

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
    """Publish a portal

     Publishes an Appian Portal, making its pages available at its public internet address to
    unauthenticated users.

    **Implementation**: Backed by PortalHandler.publishPortal()

    **This is normally asynchronous.** The default environment configuration hands the request to the
    publishing queue and returns as soon as it is accepted, so a 200 means "publish requested", not
    "portal published". The response reports `completed: false` in that case, and its `publish` block is
    the state at the moment the request was accepted. Poll GET /portals/{uuid} to see whether the
    publish succeeded: `publish.published` becomes true, or `publish.error` explains the failure.
    Publishing takes on the order of a minute for a small portal and longer for one with many
    precedents.

    An environment running a custom serverless SAIL image publishes inline instead, in which case the
    response reports `completed: true` and is terminal. Callers should not depend on which mode is in
    effect; read `completed`.

    **Publishing has effects outside Appian.** It provisions a serverless webapp and makes the portal's
    pages readable by anyone on the internet, subject only to the portal's service account permissions.
    Everything the pages can query becomes reachable without a login.

    **Sets `shouldPublish`.** This is the same flag the Appian designer's "publish this portal" checkbox
    writes. It is required rather than cosmetic: the queue consumer skips portals whose flag is false,
    so a request that did not set it would be accepted and then silently never happen. As a result, a
    subsequent save from the designer will re-publish the portal.

    **Requires editor access** to the portal, which is more than the viewer access needed to read it.

    **A portal with no page is rejected** with a 400. The queued path performs no validation before
    enqueuing, so this is checked up front rather than failing out of band.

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
    """Publish a portal

     Publishes an Appian Portal, making its pages available at its public internet address to
    unauthenticated users.

    **Implementation**: Backed by PortalHandler.publishPortal()

    **This is normally asynchronous.** The default environment configuration hands the request to the
    publishing queue and returns as soon as it is accepted, so a 200 means "publish requested", not
    "portal published". The response reports `completed: false` in that case, and its `publish` block is
    the state at the moment the request was accepted. Poll GET /portals/{uuid} to see whether the
    publish succeeded: `publish.published` becomes true, or `publish.error` explains the failure.
    Publishing takes on the order of a minute for a small portal and longer for one with many
    precedents.

    An environment running a custom serverless SAIL image publishes inline instead, in which case the
    response reports `completed: true` and is terminal. Callers should not depend on which mode is in
    effect; read `completed`.

    **Publishing has effects outside Appian.** It provisions a serverless webapp and makes the portal's
    pages readable by anyone on the internet, subject only to the portal's service account permissions.
    Everything the pages can query becomes reachable without a login.

    **Sets `shouldPublish`.** This is the same flag the Appian designer's "publish this portal" checkbox
    writes. It is required rather than cosmetic: the queue consumer skips portals whose flag is false,
    so a request that did not set it would be accepted and then silently never happen. As a result, a
    subsequent save from the designer will re-publish the portal.

    **Requires editor access** to the portal, which is more than the viewer access needed to read it.

    **A portal with no page is rejected** with a 400. The queued path performs no validation before
    enqueuing, so this is checked up front rather than failing out of band.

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
