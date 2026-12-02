from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.portal import Portal
from ...models.update_portal_request import UpdatePortalRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    uuid: str,
    *,
    body: UpdatePortalRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/portals/{uuid}".format(
            uuid=quote(str(uuid), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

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
    body: UpdatePortalRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | Portal]:
    """Update an existing portal

     Updates an existing Appian Portal design object. This is a partial update: only the fields present
    in the request body are changed, and every field is optional.

    **Implementation**: Backed by PortalHandler.updatePortal()

    **Required Fields**: none — omitted fields keep their current values

    **Optional Fields**: name, displayName, webAddressIdentifier, description, layout, style,
    showNavigation, serviceAccountUuid, pages, versionId

    **Publishing is not performed.** Updating a published portal changes the design object; the running
    published portal keeps serving its previous content until you call POST /portals/{uuid}/publish.

    **Update Behavior**:
    - Omitted top-level fields are left unchanged
    - Omitting pages entirely leaves all existing pages untouched
    - When pages IS provided it replaces the page *set*: a page absent from the array is removed from
    the portal
    - An empty pages array is rejected with a 400 — a portal must keep at least one page, so omit pages
    rather than sending [] to leave them alone
    - Within the array, each page is matched to an existing page by uuid and merged — fields you omit
    keep their existing values, including the page's webAddressIdentifier, iconId, width, description
    and visibilityExpr
    - To add a page: include the existing pages (uuid alone is enough to keep each one as-is) plus the
    new page, which omits uuid
    - To remove a page: exclude it from the array
    - To modify a page: include it with its uuid and only the fields to change

    **Changing webAddressIdentifier changes a published portal's public internet address.** Existing
    links and bookmarks to the old address stop resolving. The new value must not be used by any other
    portal in the environment.

    **Note**: The portal must exist before it can be updated. The UUID cannot be changed. Each page must
    reference an existing interface UUID.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdatePortalRequest): Request body for updating an existing portal. Only provided
            fields are changed.

            This never publishes or re-publishes the portal; it changes the design object only.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Portal]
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
    body: UpdatePortalRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | Portal | None:
    """Update an existing portal

     Updates an existing Appian Portal design object. This is a partial update: only the fields present
    in the request body are changed, and every field is optional.

    **Implementation**: Backed by PortalHandler.updatePortal()

    **Required Fields**: none — omitted fields keep their current values

    **Optional Fields**: name, displayName, webAddressIdentifier, description, layout, style,
    showNavigation, serviceAccountUuid, pages, versionId

    **Publishing is not performed.** Updating a published portal changes the design object; the running
    published portal keeps serving its previous content until you call POST /portals/{uuid}/publish.

    **Update Behavior**:
    - Omitted top-level fields are left unchanged
    - Omitting pages entirely leaves all existing pages untouched
    - When pages IS provided it replaces the page *set*: a page absent from the array is removed from
    the portal
    - An empty pages array is rejected with a 400 — a portal must keep at least one page, so omit pages
    rather than sending [] to leave them alone
    - Within the array, each page is matched to an existing page by uuid and merged — fields you omit
    keep their existing values, including the page's webAddressIdentifier, iconId, width, description
    and visibilityExpr
    - To add a page: include the existing pages (uuid alone is enough to keep each one as-is) plus the
    new page, which omits uuid
    - To remove a page: exclude it from the array
    - To modify a page: include it with its uuid and only the fields to change

    **Changing webAddressIdentifier changes a published portal's public internet address.** Existing
    links and bookmarks to the old address stop resolving. The new value must not be used by any other
    portal in the environment.

    **Note**: The portal must exist before it can be updated. The UUID cannot be changed. Each page must
    reference an existing interface UUID.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdatePortalRequest): Request body for updating an existing portal. Only provided
            fields are changed.

            This never publishes or re-publishes the portal; it changes the design object only.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Portal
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
    body: UpdatePortalRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | Portal]:
    """Update an existing portal

     Updates an existing Appian Portal design object. This is a partial update: only the fields present
    in the request body are changed, and every field is optional.

    **Implementation**: Backed by PortalHandler.updatePortal()

    **Required Fields**: none — omitted fields keep their current values

    **Optional Fields**: name, displayName, webAddressIdentifier, description, layout, style,
    showNavigation, serviceAccountUuid, pages, versionId

    **Publishing is not performed.** Updating a published portal changes the design object; the running
    published portal keeps serving its previous content until you call POST /portals/{uuid}/publish.

    **Update Behavior**:
    - Omitted top-level fields are left unchanged
    - Omitting pages entirely leaves all existing pages untouched
    - When pages IS provided it replaces the page *set*: a page absent from the array is removed from
    the portal
    - An empty pages array is rejected with a 400 — a portal must keep at least one page, so omit pages
    rather than sending [] to leave them alone
    - Within the array, each page is matched to an existing page by uuid and merged — fields you omit
    keep their existing values, including the page's webAddressIdentifier, iconId, width, description
    and visibilityExpr
    - To add a page: include the existing pages (uuid alone is enough to keep each one as-is) plus the
    new page, which omits uuid
    - To remove a page: exclude it from the array
    - To modify a page: include it with its uuid and only the fields to change

    **Changing webAddressIdentifier changes a published portal's public internet address.** Existing
    links and bookmarks to the old address stop resolving. The new value must not be used by any other
    portal in the environment.

    **Note**: The portal must exist before it can be updated. The UUID cannot be changed. Each page must
    reference an existing interface UUID.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdatePortalRequest): Request body for updating an existing portal. Only provided
            fields are changed.

            This never publishes or re-publishes the portal; it changes the design object only.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Portal]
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
    body: UpdatePortalRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | Portal | None:
    """Update an existing portal

     Updates an existing Appian Portal design object. This is a partial update: only the fields present
    in the request body are changed, and every field is optional.

    **Implementation**: Backed by PortalHandler.updatePortal()

    **Required Fields**: none — omitted fields keep their current values

    **Optional Fields**: name, displayName, webAddressIdentifier, description, layout, style,
    showNavigation, serviceAccountUuid, pages, versionId

    **Publishing is not performed.** Updating a published portal changes the design object; the running
    published portal keeps serving its previous content until you call POST /portals/{uuid}/publish.

    **Update Behavior**:
    - Omitted top-level fields are left unchanged
    - Omitting pages entirely leaves all existing pages untouched
    - When pages IS provided it replaces the page *set*: a page absent from the array is removed from
    the portal
    - An empty pages array is rejected with a 400 — a portal must keep at least one page, so omit pages
    rather than sending [] to leave them alone
    - Within the array, each page is matched to an existing page by uuid and merged — fields you omit
    keep their existing values, including the page's webAddressIdentifier, iconId, width, description
    and visibilityExpr
    - To add a page: include the existing pages (uuid alone is enough to keep each one as-is) plus the
    new page, which omits uuid
    - To remove a page: exclude it from the array
    - To modify a page: include it with its uuid and only the fields to change

    **Changing webAddressIdentifier changes a published portal's public internet address.** Existing
    links and bookmarks to the old address stop resolving. The new value must not be used by any other
    portal in the environment.

    **Note**: The portal must exist before it can be updated. The UUID cannot be changed. Each page must
    reference an existing interface UUID.

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdatePortalRequest): Request body for updating an existing portal. Only provided
            fields are changed.

            This never publishes or re-publishes the portal; it changes the design object only.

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
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
