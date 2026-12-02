"""Sites domain MCP tools."""

from typing import Annotated

from mcp.types import ToolAnnotations

from lcp_api_plugin_client.api.applications import list_application_sites
from lcp_api_plugin_client.api.sites import (
    create_site,
    delete_site,
    get_site_by_uuid,
    list_sites,
    update_site,
)
from lcp_api_plugin_client.models.create_site_request import CreateSiteRequest
from lcp_api_plugin_client.models.create_site_request_layout import (
    CreateSiteRequestLayout,
)
from lcp_api_plugin_client.models.create_site_request_style import (
    CreateSiteRequestStyle,
)
from lcp_api_plugin_client.models.site_page import SitePage
from lcp_api_plugin_client.models.site_page_update import SitePageUpdate
from lcp_api_plugin_client.models.update_site_request import UpdateSiteRequest
from lcp_api_plugin_client.models.update_site_request_layout import (
    UpdateSiteRequestLayout,
)
from lcp_api_plugin_client.models.update_site_request_style import (
    UpdateSiteRequestStyle,
)
from lcp_api_plugin_client.types import UNSET
from pydantic import BeforeValidator, Field

from . import (
    VersionIdGuard,
    _coerce_json_str_to_list,
    _safe_to_dict,
    tool_error,
    unwrap_response,
)
from .models import SitePageInput, SitePageUpdateInput
from ..tool_checkpoints import checkpoint_before_write, checkpoint_after_write, inject_checkpoint_uuids


async def _get_version_id(uuid: str, client) -> str | None:
    resp = await get_site_by_uuid.asyncio_detailed(uuid=uuid, client=client)
    return _safe_to_dict(unwrap_response(resp)).get("versionId")


def register_tools(mcp, client):
    @mcp.tool(
        meta={"object_type": "Site", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="List Sites",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def listSites(
        appUuid: str,
        query: str | None = None,
        limit: int = 50,
        offset: int = 0,
    ) -> dict:
        """List Appian sites with optional filtering. Use appUuid to scope to an application."""
        try:
            if appUuid:
                resp = await list_application_sites.asyncio_detailed(
                    app_uuid=appUuid,
                    client=client,
                    limit=limit,
                    offset=offset,
                )
            else:
                resp = await list_sites.asyncio_detailed(
                    client=client,
                    query=query or UNSET,
                    limit=limit,
                    offset=offset,
                )
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Site", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="Get Site",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
    )
    async def getSite(
        uuid: str,
        version: Annotated[
            str | None,
            Field(
                description="Retrieve a past version instead of the current one. Pass a "
                "`version` token from listObjectVersions verbatim. Omit for the current version."
            ),
        ] = None,
    ) -> dict:
        """Get a single Appian site by UUID.

        Pass `version` (a token from listObjectVersions) to retrieve a past version;
        the result can be re-saved via updateSite to restore that configuration.
        """
        try:
            resp = await get_site_by_uuid.asyncio_detailed(
                uuid=uuid, client=client, version=version if version else UNSET
            )
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Site", "action_type": "CREATE"},
        annotations=ToolAnnotations(
            title="Create Site",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def createSite(
        name: str,
        displayName: str,
        webAddressIdentifier: str,
        pages: Annotated[
            list[SitePageInput],
            BeforeValidator(_coerce_json_str_to_list),
        ],
        appUuid: Annotated[
            str,
            Field(
                description="Application UUID (see listApplications). Auto-adds created object to the app and applies the app's default security."
            ),
        ],
        description: str | None = None,
        layout: Annotated[
            str,
            Field(description="Navigation bar layout: HEADER_BAR (top nav, default) or SIDEBAR (left nav)."),
        ] = None,
        style: Annotated[
            str,
            Field(description="Header bar style (only when layout=HEADER_BAR): MERCURY (default), HELIUM, or OXYGEN."),
        ] = None,
    ) -> dict:
        """Create a new Appian site. Requires at least one page.

        A page's 'type' is one of eight kinds. Six point at an object, named in
        'targetUuid': INTERFACE (the default, an interface), RECORD_LIST (a record
        type's record list), ACTION (a process model's start form, which the model must
        have), TEMPO_REPORT and TASK_REPORT (a report — see getTempoReport), and
        PHQ_DASHBOARD (a Process HQ dashboard). Two point at nothing and must not carry
        a 'targetUuid': DATA_FABRIC_INSIGHTS, configured by 'dfiConfig' instead, and
        PAGE_GROUP, a tab holding 'children' which needs an 'iconId'.

        A ninth value, UNKNOWN, is read-only: it is how a GET reports a target kind this
        API has no name for, and it is refused on write.

        A page's title is one column, so 'name' and 'titleExpr' are alternatives — a
        page titled by an expression reads back with an empty name and its expression in
        'titleExpr'."""
        try:
            body = CreateSiteRequest(
                name=name,
                display_name=displayName,
                web_address_identifier=webAddressIdentifier,
                app_uuid=appUuid,
                description=description or UNSET,
                layout=CreateSiteRequestLayout(layout) if layout else UNSET,
                style=CreateSiteRequestStyle(style) if style else UNSET,
                pages=[SitePage.from_dict(p.model_dump(exclude_none=True)) for p in pages],
            )
            resp = await create_site.asyncio_detailed(client=client, body=body)
            result = _safe_to_dict(unwrap_response(resp))
            created_uuid = result.get("uuid")
            status_ckpt = await checkpoint_after_write("Site", created_uuid) if created_uuid else None
            return inject_checkpoint_uuids(result, None, status_ckpt)
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Site", "action_type": "UPDATE"},
        annotations=ToolAnnotations(
            title="Update Site",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def updateSite(
        uuid: str,
        name: str | None = None,
        displayName: str | None = None,
        webAddressIdentifier: str | None = None,
        pages: Annotated[
            list[SitePageUpdateInput] | None,
            BeforeValidator(_coerce_json_str_to_list),
        ] = None,
        description: str | None = None,
        layout: Annotated[
            str,
            Field(description="Navigation bar layout: HEADER_BAR (top nav) or SIDEBAR (left nav)."),
        ] = None,
        style: Annotated[
            str,
            Field(description="Header bar style (only when layout=HEADER_BAR): MERCURY, HELIUM, or OXYGEN."),
        ] = None,
        versionId: VersionIdGuard = None,
    ) -> dict:
        """Update an existing Appian site. Only provided fields are changed.

        Omit `pages` entirely to leave the site's pages untouched. Passing an empty
        list is an error, not a way to clear them — a site must keep at least one page.

        When you do pass `pages`, it replaces the page SET — any existing page you
        leave out is removed from the site. So to add a page, call getSite first and
        pass the existing pages alongside the new one. Each existing page needs only
        its `uuid`: the page is matched by uuid and merged, so its name, target, URL
        stub, icon, description and visibility are all preserved without you
        restating them. Omit `uuid` on the new page, which needs `name` and
        `targetUuid`.

        Never invent a page `uuid` — use the ones getSite returned. An unrecognized
        uuid is rejected rather than treated as a new page, and listing the same
        uuid twice is also an error.

        A page's 'type' is one of eight kinds. Six point at an object, named in
        'targetUuid': INTERFACE (the default, an interface), RECORD_LIST (a record
        type's record list), ACTION (a process model's start form, which the model must
        have), TEMPO_REPORT and TASK_REPORT (a report — see getTempoReport), and
        PHQ_DASHBOARD (a Process HQ dashboard). Two point at nothing and must not carry
        a 'targetUuid': DATA_FABRIC_INSIGHTS, configured by 'dfiConfig' instead, and
        PAGE_GROUP, a tab holding 'children' which needs an 'iconId'.

        A ninth value, UNKNOWN, is read-only: it is how a GET reports a target kind this
        API has no name for, and it is refused on write.

        A page's title is one column, so 'name' and 'titleExpr' are alternatives — a
        page titled by an expression reads back with an empty name and its expression in
        'titleExpr'."""
        try:
            if pages is not None and not pages:
                raise ValueError(
                    "pages cannot be empty — a site must keep at least one page. "
                    "Omit pages entirely to leave the site's pages unchanged."
                )
            ckpt = await checkpoint_before_write("Site", uuid)
            body = UpdateSiteRequest(
                name=name or UNSET,
                display_name=displayName or UNSET,
                web_address_identifier=webAddressIdentifier or UNSET,
                description=description or UNSET,
                layout=UpdateSiteRequestLayout(layout) if layout else UNSET,
                style=UpdateSiteRequestStyle(style) if style else UNSET,
                pages=[SitePageUpdate.from_dict(p.model_dump(exclude_none=True)) for p in pages]
                if pages is not None
                else UNSET,
                version_id=versionId or UNSET,
            )
            previous_version_id = versionId or await _get_version_id(uuid, client)
            resp = await update_site.asyncio_detailed(uuid=uuid, client=client, body=body)
            result = _safe_to_dict(unwrap_response(resp))
            result["previousVersionId"] = previous_version_id
            status_ckpt = await checkpoint_after_write("Site", uuid)
            return inject_checkpoint_uuids(result, ckpt, status_ckpt)
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Site", "action_type": "DELETE"},
        annotations=ToolAnnotations(
            title="Delete Site",
            readOnlyHint=False,
            destructiveHint=True,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def deleteSite(uuid: str) -> str:
        """Permanently delete an Appian site."""
        try:
            resp = await delete_site.asyncio_detailed(uuid=uuid, client=client)
            unwrap_response(resp)
            return "Deleted successfully"
        except Exception as e:
            raise tool_error(e) from e
