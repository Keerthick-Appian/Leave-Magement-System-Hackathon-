from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.create_portal_request import CreatePortalRequest
from ...models.error import Error
from ...models.portal import Portal
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: CreatePortalRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/portals",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | Portal | None:
    if response.status_code == 201:
        response_201 = Portal.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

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
    *,
    client: AuthenticatedClient | Client,
    body: CreatePortalRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | Portal]:
    """Create a new portal

     Creates a new Appian Portal design object.

    **Implementation**: Backed by PortalHandler.createPortal()

    **Required Fields**: name, webAddressIdentifier

    **Optional Fields**: displayName (defaults to name), description, appUuid, layout, style,
    showNavigation, serviceAccountUuid, pages

    **Publishing is not performed.** The portal is created unpublished. Publish it with POST
    /portals/{uuid}/publish once it has a page to serve.

    **Web address uniqueness**: a portal's webAddressIdentifier must be unique across all portals in the
    environment.

    **Service account**: a published portal has no logged-in Appian user, so any page that reads Appian
    data needs a service account with access to it. Omitting serviceAccountUuid creates a valid portal
    design object that cannot read data once published.

    **Page limit**: a portal may contain at most 10 pages.

    **Page Configuration** — a portal page always displays an interface; there is no record-list or
    action page type:
    - name (required) - Display name of the page
    - targetUuid (required) - UUID of the interface to display
    - description (optional) - Page description
    - webAddressIdentifier (optional) - page URL stub; generated when omitted
    - iconId (optional) - Font Awesome icon ID (default: "f016")
    - width (optional) - NARROW, STANDARD, WIDE or FULL (default: STANDARD)
    - visibilityExpr (optional) - Appian expression for conditional visibility (default: "true")

    Args:
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (CreatePortalRequest): Request body for creating a new portal.

            The portal is created unpublished. Publish it with POST /portals/{uuid}/publish.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Portal]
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
    body: CreatePortalRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | Portal | None:
    """Create a new portal

     Creates a new Appian Portal design object.

    **Implementation**: Backed by PortalHandler.createPortal()

    **Required Fields**: name, webAddressIdentifier

    **Optional Fields**: displayName (defaults to name), description, appUuid, layout, style,
    showNavigation, serviceAccountUuid, pages

    **Publishing is not performed.** The portal is created unpublished. Publish it with POST
    /portals/{uuid}/publish once it has a page to serve.

    **Web address uniqueness**: a portal's webAddressIdentifier must be unique across all portals in the
    environment.

    **Service account**: a published portal has no logged-in Appian user, so any page that reads Appian
    data needs a service account with access to it. Omitting serviceAccountUuid creates a valid portal
    design object that cannot read data once published.

    **Page limit**: a portal may contain at most 10 pages.

    **Page Configuration** — a portal page always displays an interface; there is no record-list or
    action page type:
    - name (required) - Display name of the page
    - targetUuid (required) - UUID of the interface to display
    - description (optional) - Page description
    - webAddressIdentifier (optional) - page URL stub; generated when omitted
    - iconId (optional) - Font Awesome icon ID (default: "f016")
    - width (optional) - NARROW, STANDARD, WIDE or FULL (default: STANDARD)
    - visibilityExpr (optional) - Appian expression for conditional visibility (default: "true")

    Args:
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (CreatePortalRequest): Request body for creating a new portal.

            The portal is created unpublished. Publish it with POST /portals/{uuid}/publish.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Portal
    """

    return sync_detailed(
        client=client,
        body=body,
        x_appian_api_version=x_appian_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreatePortalRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | Portal]:
    """Create a new portal

     Creates a new Appian Portal design object.

    **Implementation**: Backed by PortalHandler.createPortal()

    **Required Fields**: name, webAddressIdentifier

    **Optional Fields**: displayName (defaults to name), description, appUuid, layout, style,
    showNavigation, serviceAccountUuid, pages

    **Publishing is not performed.** The portal is created unpublished. Publish it with POST
    /portals/{uuid}/publish once it has a page to serve.

    **Web address uniqueness**: a portal's webAddressIdentifier must be unique across all portals in the
    environment.

    **Service account**: a published portal has no logged-in Appian user, so any page that reads Appian
    data needs a service account with access to it. Omitting serviceAccountUuid creates a valid portal
    design object that cannot read data once published.

    **Page limit**: a portal may contain at most 10 pages.

    **Page Configuration** — a portal page always displays an interface; there is no record-list or
    action page type:
    - name (required) - Display name of the page
    - targetUuid (required) - UUID of the interface to display
    - description (optional) - Page description
    - webAddressIdentifier (optional) - page URL stub; generated when omitted
    - iconId (optional) - Font Awesome icon ID (default: "f016")
    - width (optional) - NARROW, STANDARD, WIDE or FULL (default: STANDARD)
    - visibilityExpr (optional) - Appian expression for conditional visibility (default: "true")

    Args:
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (CreatePortalRequest): Request body for creating a new portal.

            The portal is created unpublished. Publish it with POST /portals/{uuid}/publish.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Portal]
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
    body: CreatePortalRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | Portal | None:
    """Create a new portal

     Creates a new Appian Portal design object.

    **Implementation**: Backed by PortalHandler.createPortal()

    **Required Fields**: name, webAddressIdentifier

    **Optional Fields**: displayName (defaults to name), description, appUuid, layout, style,
    showNavigation, serviceAccountUuid, pages

    **Publishing is not performed.** The portal is created unpublished. Publish it with POST
    /portals/{uuid}/publish once it has a page to serve.

    **Web address uniqueness**: a portal's webAddressIdentifier must be unique across all portals in the
    environment.

    **Service account**: a published portal has no logged-in Appian user, so any page that reads Appian
    data needs a service account with access to it. Omitting serviceAccountUuid creates a valid portal
    design object that cannot read data once published.

    **Page limit**: a portal may contain at most 10 pages.

    **Page Configuration** — a portal page always displays an interface; there is no record-list or
    action page type:
    - name (required) - Display name of the page
    - targetUuid (required) - UUID of the interface to display
    - description (optional) - Page description
    - webAddressIdentifier (optional) - page URL stub; generated when omitted
    - iconId (optional) - Font Awesome icon ID (default: "f016")
    - width (optional) - NARROW, STANDARD, WIDE or FULL (default: STANDARD)
    - visibilityExpr (optional) - Appian expression for conditional visibility (default: "true")

    Args:
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (CreatePortalRequest): Request body for creating a new portal.

            The portal is created unpublished. Publish it with POST /portals/{uuid}/publish.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Portal
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
