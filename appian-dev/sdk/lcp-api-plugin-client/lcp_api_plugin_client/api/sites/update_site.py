from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.site import Site
from ...models.update_site_request import UpdateSiteRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    uuid: str,
    *,
    body: UpdateSiteRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_appian_api_version, Unset):
        headers["X-Appian-Api-Version"] = x_appian_api_version

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/sites/{uuid}".format(
            uuid=quote(str(uuid), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | Site | None:
    if response.status_code == 200:
        response_200 = Site.from_dict(response.json())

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | Site]:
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
    body: UpdateSiteRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | Site]:
    """Update an existing site

     Updates an existing Appian Site design object. This is a partial update:
    only the fields present in the request body are changed, and every field is
    optional.

    **Implementation**: Backed by SiteHandler.updateSite()

    **Required Fields**: none — omitted fields keep their current values

    **Optional Fields**: name, displayName, webAddressIdentifier, description,
    layout, style, pages, versionId

    **Complex Structures Supported**:
    - Pages with custom icons and visibility expressions
    - Multiple pages with different target interfaces
    - Conditional page visibility based on user groups

    **Update Behavior**:
    - Omitted top-level fields are left unchanged
    - Omitting pages entirely leaves all existing pages untouched
    - When pages IS provided it replaces the page *set*: a page absent from the
    array is removed from the site
    - An empty pages array is rejected with a 400 — a site must keep at least one
    page, so omit pages rather than sending [] to leave them alone
    - Within the array, each page is matched to an existing page by uuid and
    merged — fields you omit keep their existing values, including the page's
    webAddressIdentifier, iconId, description and visibilityExpr
    - To add a page: include the existing pages (uuid alone is enough to keep
    each one as-is) plus the new page, which omits uuid
    - To remove a page: exclude it from the array
    - To modify a page: include it with its uuid and only the fields to change

    **Note**: The site must exist before it can be updated. The UUID cannot be changed.
    Each page must reference an existing target object UUID.

    **Page Configuration**: every field is optional. For an existing page, `{"uuid": "..."}` on its own
    keeps it exactly as-is; add only the fields you want to change. For a new page, omit uuid and supply
    name and targetUuid.
    - uuid - the page to merge onto; omit to add a new page
    - name - Display name of the page
    - targetUuid - UUID of the target object to display
    - webAddressIdentifier - page URL stub; preserved when omitted
    - description - Page description
    - iconId - Font Awesome icon ID
    - visibilityExpr - Appian expression for conditional visibility
    - type - INTERFACE, RECORD_LIST, ACTION, TEMPO_REPORT, TASK_REPORT, DATA_FABRIC_INSIGHTS,
    PHQ_DASHBOARD or PAGE_GROUP

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateSiteRequest): Request body for updating an existing site. Only provided fields
            are changed.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Site]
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
    body: UpdateSiteRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | Site | None:
    """Update an existing site

     Updates an existing Appian Site design object. This is a partial update:
    only the fields present in the request body are changed, and every field is
    optional.

    **Implementation**: Backed by SiteHandler.updateSite()

    **Required Fields**: none — omitted fields keep their current values

    **Optional Fields**: name, displayName, webAddressIdentifier, description,
    layout, style, pages, versionId

    **Complex Structures Supported**:
    - Pages with custom icons and visibility expressions
    - Multiple pages with different target interfaces
    - Conditional page visibility based on user groups

    **Update Behavior**:
    - Omitted top-level fields are left unchanged
    - Omitting pages entirely leaves all existing pages untouched
    - When pages IS provided it replaces the page *set*: a page absent from the
    array is removed from the site
    - An empty pages array is rejected with a 400 — a site must keep at least one
    page, so omit pages rather than sending [] to leave them alone
    - Within the array, each page is matched to an existing page by uuid and
    merged — fields you omit keep their existing values, including the page's
    webAddressIdentifier, iconId, description and visibilityExpr
    - To add a page: include the existing pages (uuid alone is enough to keep
    each one as-is) plus the new page, which omits uuid
    - To remove a page: exclude it from the array
    - To modify a page: include it with its uuid and only the fields to change

    **Note**: The site must exist before it can be updated. The UUID cannot be changed.
    Each page must reference an existing target object UUID.

    **Page Configuration**: every field is optional. For an existing page, `{"uuid": "..."}` on its own
    keeps it exactly as-is; add only the fields you want to change. For a new page, omit uuid and supply
    name and targetUuid.
    - uuid - the page to merge onto; omit to add a new page
    - name - Display name of the page
    - targetUuid - UUID of the target object to display
    - webAddressIdentifier - page URL stub; preserved when omitted
    - description - Page description
    - iconId - Font Awesome icon ID
    - visibilityExpr - Appian expression for conditional visibility
    - type - INTERFACE, RECORD_LIST, ACTION, TEMPO_REPORT, TASK_REPORT, DATA_FABRIC_INSIGHTS,
    PHQ_DASHBOARD or PAGE_GROUP

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateSiteRequest): Request body for updating an existing site. Only provided fields
            are changed.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Site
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
    body: UpdateSiteRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Response[Error | Site]:
    """Update an existing site

     Updates an existing Appian Site design object. This is a partial update:
    only the fields present in the request body are changed, and every field is
    optional.

    **Implementation**: Backed by SiteHandler.updateSite()

    **Required Fields**: none — omitted fields keep their current values

    **Optional Fields**: name, displayName, webAddressIdentifier, description,
    layout, style, pages, versionId

    **Complex Structures Supported**:
    - Pages with custom icons and visibility expressions
    - Multiple pages with different target interfaces
    - Conditional page visibility based on user groups

    **Update Behavior**:
    - Omitted top-level fields are left unchanged
    - Omitting pages entirely leaves all existing pages untouched
    - When pages IS provided it replaces the page *set*: a page absent from the
    array is removed from the site
    - An empty pages array is rejected with a 400 — a site must keep at least one
    page, so omit pages rather than sending [] to leave them alone
    - Within the array, each page is matched to an existing page by uuid and
    merged — fields you omit keep their existing values, including the page's
    webAddressIdentifier, iconId, description and visibilityExpr
    - To add a page: include the existing pages (uuid alone is enough to keep
    each one as-is) plus the new page, which omits uuid
    - To remove a page: exclude it from the array
    - To modify a page: include it with its uuid and only the fields to change

    **Note**: The site must exist before it can be updated. The UUID cannot be changed.
    Each page must reference an existing target object UUID.

    **Page Configuration**: every field is optional. For an existing page, `{"uuid": "..."}` on its own
    keeps it exactly as-is; add only the fields you want to change. For a new page, omit uuid and supply
    name and targetUuid.
    - uuid - the page to merge onto; omit to add a new page
    - name - Display name of the page
    - targetUuid - UUID of the target object to display
    - webAddressIdentifier - page URL stub; preserved when omitted
    - description - Page description
    - iconId - Font Awesome icon ID
    - visibilityExpr - Appian expression for conditional visibility
    - type - INTERFACE, RECORD_LIST, ACTION, TEMPO_REPORT, TASK_REPORT, DATA_FABRIC_INSIGHTS,
    PHQ_DASHBOARD or PAGE_GROUP

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateSiteRequest): Request body for updating an existing site. Only provided fields
            are changed.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Site]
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
    body: UpdateSiteRequest,
    x_appian_api_version: str | Unset = UNSET,
) -> Error | Site | None:
    """Update an existing site

     Updates an existing Appian Site design object. This is a partial update:
    only the fields present in the request body are changed, and every field is
    optional.

    **Implementation**: Backed by SiteHandler.updateSite()

    **Required Fields**: none — omitted fields keep their current values

    **Optional Fields**: name, displayName, webAddressIdentifier, description,
    layout, style, pages, versionId

    **Complex Structures Supported**:
    - Pages with custom icons and visibility expressions
    - Multiple pages with different target interfaces
    - Conditional page visibility based on user groups

    **Update Behavior**:
    - Omitted top-level fields are left unchanged
    - Omitting pages entirely leaves all existing pages untouched
    - When pages IS provided it replaces the page *set*: a page absent from the
    array is removed from the site
    - An empty pages array is rejected with a 400 — a site must keep at least one
    page, so omit pages rather than sending [] to leave them alone
    - Within the array, each page is matched to an existing page by uuid and
    merged — fields you omit keep their existing values, including the page's
    webAddressIdentifier, iconId, description and visibilityExpr
    - To add a page: include the existing pages (uuid alone is enough to keep
    each one as-is) plus the new page, which omits uuid
    - To remove a page: exclude it from the array
    - To modify a page: include it with its uuid and only the fields to change

    **Note**: The site must exist before it can be updated. The UUID cannot be changed.
    Each page must reference an existing target object UUID.

    **Page Configuration**: every field is optional. For an existing page, `{"uuid": "..."}` on its own
    keeps it exactly as-is; add only the fields you want to change. For a new page, omit uuid and supply
    name and targetUuid.
    - uuid - the page to merge onto; omit to add a new page
    - name - Display name of the page
    - targetUuid - UUID of the target object to display
    - webAddressIdentifier - page URL stub; preserved when omitted
    - description - Page description
    - iconId - Font Awesome icon ID
    - visibilityExpr - Appian expression for conditional visibility
    - type - INTERFACE, RECORD_LIST, ACTION, TEMPO_REPORT, TASK_REPORT, DATA_FABRIC_INSIGHTS,
    PHQ_DASHBOARD or PAGE_GROUP

    Args:
        uuid (str):
        x_appian_api_version (str | Unset):  Example: 2026-01-08.
        body (UpdateSiteRequest): Request body for updating an existing site. Only provided fields
            are changed.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Site
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            body=body,
            x_appian_api_version=x_appian_api_version,
        )
    ).parsed
