from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.portal import Portal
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
        "url": "/portals/{uuid}".format(
            uuid=quote(str(uuid), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | Portal | None:
    if response.status_code == 200:
        response_200 = Portal.from_dict(response.json())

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | Portal]:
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
) -> Response[Error | Portal]:
    """Get portal by UUID

     Retrieves a specific Appian Portal by its UUID, including its pages and its read-only publish state.

    **Implementation**: Backed by PortalHandler.getPortal()

    Pass `version` to read a past version, using a token from GET /objects/{uuid}/versions. The
    `versionId` in the response is a different thing — a token for optimistic concurrency on PUT and
    DELETE — and is not a value `version` accepts. On a historical read `versionId` reports the version
    that was requested, so re-saving a past version means reading the current one first for its
    `versionId`.

    The `publish` object reports the last request sent to the publish subsystem, not a confirmed outcome
    — `publish.error` carries the most recent failure if one occurred. Because publishing is normally
    asynchronous, this endpoint is how you observe whether a publish requested through POST
    /portals/{uuid}/publish actually succeeded.

    Args:
        uuid (str):
        version (str | Unset):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Portal]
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
) -> Error | Portal | None:
    """Get portal by UUID

     Retrieves a specific Appian Portal by its UUID, including its pages and its read-only publish state.

    **Implementation**: Backed by PortalHandler.getPortal()

    Pass `version` to read a past version, using a token from GET /objects/{uuid}/versions. The
    `versionId` in the response is a different thing — a token for optimistic concurrency on PUT and
    DELETE — and is not a value `version` accepts. On a historical read `versionId` reports the version
    that was requested, so re-saving a past version means reading the current one first for its
    `versionId`.

    The `publish` object reports the last request sent to the publish subsystem, not a confirmed outcome
    — `publish.error` carries the most recent failure if one occurred. Because publishing is normally
    asynchronous, this endpoint is how you observe whether a publish requested through POST
    /portals/{uuid}/publish actually succeeded.

    Args:
        uuid (str):
        version (str | Unset):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Portal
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
) -> Response[Error | Portal]:
    """Get portal by UUID

     Retrieves a specific Appian Portal by its UUID, including its pages and its read-only publish state.

    **Implementation**: Backed by PortalHandler.getPortal()

    Pass `version` to read a past version, using a token from GET /objects/{uuid}/versions. The
    `versionId` in the response is a different thing — a token for optimistic concurrency on PUT and
    DELETE — and is not a value `version` accepts. On a historical read `versionId` reports the version
    that was requested, so re-saving a past version means reading the current one first for its
    `versionId`.

    The `publish` object reports the last request sent to the publish subsystem, not a confirmed outcome
    — `publish.error` carries the most recent failure if one occurred. Because publishing is normally
    asynchronous, this endpoint is how you observe whether a publish requested through POST
    /portals/{uuid}/publish actually succeeded.

    Args:
        uuid (str):
        version (str | Unset):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Portal]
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
) -> Error | Portal | None:
    """Get portal by UUID

     Retrieves a specific Appian Portal by its UUID, including its pages and its read-only publish state.

    **Implementation**: Backed by PortalHandler.getPortal()

    Pass `version` to read a past version, using a token from GET /objects/{uuid}/versions. The
    `versionId` in the response is a different thing — a token for optimistic concurrency on PUT and
    DELETE — and is not a value `version` accepts. On a historical read `versionId` reports the version
    that was requested, so re-saving a past version means reading the current one first for its
    `versionId`.

    The `publish` object reports the last request sent to the publish subsystem, not a confirmed outcome
    — `publish.error` carries the most recent failure if one occurred. Because publishing is normally
    asynchronous, this endpoint is how you observe whether a publish requested through POST
    /portals/{uuid}/publish actually succeeded.

    Args:
        uuid (str):
        version (str | Unset):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Portal
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            version=version,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
