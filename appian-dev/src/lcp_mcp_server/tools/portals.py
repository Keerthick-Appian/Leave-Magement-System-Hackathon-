"""Portals domain MCP tools."""

from typing import Annotated

from mcp.types import ToolAnnotations

from lcp_api_plugin_client.api.applications import list_application_portals
from lcp_api_plugin_client.api.portals import (
    create_portal,
    delete_portal,
    get_portal_by_uuid,
    list_portals,
    publish_portal,
    unpublish_portal,
    update_portal,
)
from lcp_api_plugin_client.models.create_portal_request import CreatePortalRequest
from lcp_api_plugin_client.models.create_portal_request_layout import (
    CreatePortalRequestLayout,
)
from lcp_api_plugin_client.models.create_portal_request_style import (
    CreatePortalRequestStyle,
)
from lcp_api_plugin_client.models.portal_page import PortalPage
from lcp_api_plugin_client.models.portal_page_update import PortalPageUpdate
from lcp_api_plugin_client.models.update_portal_request import UpdatePortalRequest
from lcp_api_plugin_client.models.update_portal_request_layout import (
    UpdatePortalRequestLayout,
)
from lcp_api_plugin_client.models.update_portal_request_style import (
    UpdatePortalRequestStyle,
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
from .models import PortalPageInput, PortalPageUpdateInput


async def _get_version_id(uuid: str, client) -> str | None:
    resp = await get_portal_by_uuid.asyncio_detailed(uuid=uuid, client=client)
    return _safe_to_dict(unwrap_response(resp)).get("versionId")


def register_tools(mcp, client):
    @mcp.tool(
        meta={"object_type": "Portal", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="List Portals", readOnlyHint=True, destructiveHint=False, idempotentHint=True, openWorldHint=False
        ),
    )
    async def listPortals(
        appUuid: str,
        query: str | None = None,
        limit: int = 50,
        offset: int = 0,
    ) -> dict:
        """List Appian portals with optional filtering. Use appUuid to scope to an application."""
        try:
            if appUuid:
                resp = await list_application_portals.asyncio_detailed(
                    app_uuid=appUuid,
                    client=client,
                    limit=limit,
                    offset=offset,
                )
            else:
                resp = await list_portals.asyncio_detailed(
                    client=client,
                    query=query or UNSET,
                    limit=limit,
                    offset=offset,
                )
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Portal", "action_type": "GET"},
        annotations=ToolAnnotations(
            title="Get Portal", readOnlyHint=True, destructiveHint=False, idempotentHint=True, openWorldHint=False
        ),
    )
    async def getPortal(
        uuid: str,
        version: Annotated[
            str | None,
            Field(
                description="Retrieve a past version instead of the current one. Pass a "
                "`version` token from listObjectVersions verbatim — not the portal's "
                "`versionId`, which is a different thing. Omit for the current version."
            ),
        ] = None,
    ) -> dict:
        """Get a single Appian portal by UUID, including its pages and publish state.

        The `publish` block is read-only — change it with publishPortal or
        unpublishPortal. Its `status` records the last request sent to the publish
        subsystem rather than a confirmed outcome, and `publish.error` carries the
        most recent failure if there was one.

        Because publishing is normally asynchronous, this is how you find out whether
        a publishPortal call actually succeeded: `publish.published` becomes true, or
        `publish.error` explains the failure.

        Pass `version` (a token from listObjectVersions) to read a past version. The
        `versionId` in the response is a different thing — a token for optimistic
        concurrency, to pass back to updatePortal or deletePortal. Re-saving a past
        version means reading the current one first for its `versionId`.
        """
        try:
            resp = await get_portal_by_uuid.asyncio_detailed(
                uuid=uuid, client=client, version=version if version else UNSET
            )
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Portal", "action_type": "CREATE"},
        annotations=ToolAnnotations(
            title="Create Portal", readOnlyHint=False, destructiveHint=False, idempotentHint=False, openWorldHint=False
        ),
    )
    async def createPortal(
        name: str,
        webAddressIdentifier: Annotated[
            str,
            Field(
                description="URL stub for the portal, which becomes part of its public "
                "internet address once published. Must not be used by any other portal "
                "in the environment."
            ),
        ],
        pages: Annotated[
            list[PortalPageInput],
            BeforeValidator(_coerce_json_str_to_list),
        ],
        appUuid: Annotated[
            str,
            Field(
                description="Application UUID (see listApplications). Auto-adds created object to the app and applies the app's default security."
            ),
        ],
        displayName: str | None = None,
        description: str | None = None,
        serviceAccountUuid: Annotated[
            str,
            Field(
                description="Service account the portal's pages read Appian data as. A "
                "published portal has no logged-in user, so a portal created without one "
                "cannot read Appian data once published."
            ),
        ] = None,
        layout: Annotated[
            str,
            Field(description="Navigation bar layout: HEADER_BAR (top nav, default) or SIDEBAR (left nav)."),
        ] = None,
        style: Annotated[
            str,
            Field(
                description="Header bar style (only when layout=HEADER_BAR): MERCURY "
                "(default) or OXYGEN. The site-only HELIUM style is not valid for portals."
            ),
        ] = None,
        showNavigation: bool | None = None,
    ) -> dict:
        """Create a new Appian portal.

        A portal is a public-facing site: its pages are served outside Appian to
        unauthenticated users once published. Every page displays an interface —
        there is no record-list or action page type as there is for a site.

        This does NOT publish the portal — it only creates the design object. Call
        publishPortal when the portal is ready to be served on the internet.

        Give the portal a `serviceAccountUuid` if its pages read Appian data: a
        published portal has no logged-in user to read as.
        """
        try:
            body = CreatePortalRequest(
                name=name,
                web_address_identifier=webAddressIdentifier,
                display_name=displayName or UNSET,
                app_uuid=appUuid,
                description=description or UNSET,
                service_account_uuid=serviceAccountUuid or UNSET,
                layout=CreatePortalRequestLayout(layout) if layout else UNSET,
                style=CreatePortalRequestStyle(style) if style else UNSET,
                show_navigation=showNavigation if showNavigation is not None else UNSET,
                pages=[PortalPage.from_dict(p.model_dump(exclude_none=True)) for p in pages],
            )
            resp = await create_portal.asyncio_detailed(client=client, body=body)
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Portal", "action_type": "UPDATE"},
        annotations=ToolAnnotations(
            title="Update Portal", readOnlyHint=False, destructiveHint=False, idempotentHint=False, openWorldHint=False
        ),
    )
    async def updatePortal(
        uuid: str,
        name: str | None = None,
        displayName: str | None = None,
        webAddressIdentifier: Annotated[
            str,
            Field(
                description="URL stub for the portal. Changing this changes a published "
                "portal's public internet address, so existing links and bookmarks stop "
                "resolving. Must not be used by any other portal in the environment."
            ),
        ] = None,
        pages: Annotated[
            list[PortalPageUpdateInput] | None,
            BeforeValidator(_coerce_json_str_to_list),
        ] = None,
        description: str | None = None,
        serviceAccountUuid: Annotated[
            str,
            Field(description='Service account the portal\'s pages read Appian data as. Pass "" to clear it.'),
        ] = None,
        layout: Annotated[
            str,
            Field(description="Navigation bar layout: HEADER_BAR (top nav) or SIDEBAR (left nav)."),
        ] = None,
        style: Annotated[
            str,
            Field(
                description="Header bar style (only when layout=HEADER_BAR): MERCURY or "
                "OXYGEN. The site-only HELIUM style is not valid for portals."
            ),
        ] = None,
        showNavigation: bool | None = None,
        versionId: VersionIdGuard = None,
    ) -> dict:
        """Update an existing Appian portal. Only provided fields are changed.

        This does NOT publish or re-publish the portal; it changes the design object
        only. A published portal keeps serving its previously published content until
        you call publishPortal again.

        Omit `pages` entirely to leave the portal's pages untouched. Passing an empty
        list is an error, not a way to clear them — a portal must keep at least one page.

        When you do pass `pages`, it replaces the page SET — any existing page you
        leave out is removed from the portal. So to add a page, call getPortal first
        and pass the existing pages alongside the new one. Each existing page needs
        only its `uuid`: the page is matched by uuid and merged, so its name, target,
        URL stub, icon, width, description and visibility are all preserved without
        you restating them. Omit `uuid` on the new page, which needs `name` and
        `targetUuid`.

        Never invent a page `uuid` — use the ones getPortal returned. An unrecognized
        uuid is rejected rather than treated as a new page, and listing the same uuid
        twice is also an error.

        Every page displays an interface, so `targetUuid` is always an interface UUID.
        """
        try:
            if pages is not None and not pages:
                raise ValueError(
                    "pages cannot be empty — a portal must keep at least one page. "
                    "Omit pages entirely to leave the portal's pages unchanged."
                )
            body = UpdatePortalRequest(
                name=name or UNSET,
                display_name=displayName or UNSET,
                web_address_identifier=webAddressIdentifier or UNSET,
                description=description or UNSET,
                # Passed through when present rather than falsy-tested, so that ""
                # reaches the server as the request to clear the service account.
                service_account_uuid=(serviceAccountUuid if serviceAccountUuid is not None else UNSET),
                layout=UpdatePortalRequestLayout(layout) if layout else UNSET,
                style=UpdatePortalRequestStyle(style) if style else UNSET,
                show_navigation=showNavigation if showNavigation is not None else UNSET,
                pages=[PortalPageUpdate.from_dict(p.model_dump(exclude_none=True)) for p in pages]
                if pages is not None
                else UNSET,
                version_id=versionId or UNSET,
            )
            previous_version_id = versionId or await _get_version_id(uuid, client)
            resp = await update_portal.asyncio_detailed(uuid=uuid, client=client, body=body)
            result = _safe_to_dict(unwrap_response(resp))
            result["previousVersionId"] = previous_version_id
            return result
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Portal", "action_type": "UPDATE"},
        annotations=ToolAnnotations(
            title="Publish Portal", readOnlyHint=False, destructiveHint=False, idempotentHint=False, openWorldHint=False
        ),
    )
    async def publishPortal(
        uuid: str,
        versionId: Annotated[
            str,
            Field(
                description="Current versionId for optimistic concurrency control. "
                "Pass the value from getPortal to be sure you are publishing the "
                "configuration you looked at."
            ),
        ] = None,
    ) -> dict:
        """Publish an Appian portal, serving its pages on the public internet.

        THIS IS NORMALLY ASYNCHRONOUS. A success means the publish was REQUESTED, not
        that the portal is published. Check the `completed` field: when it is false the
        publish is still running in the background, and the returned `publish` block is
        the state at the moment the request was accepted, not the outcome. Call
        getPortal to find out whether it worked — `publish.published` becomes true, or
        `publish.error` explains the failure. Allow around a minute for a small portal.
        Do not report the portal as published on the strength of this call alone.

        `completed: true` means the environment published inline and the result is
        final. `error` alongside it means the portal published but is serving an error
        page rather than its content; the publish itself still succeeded.

        Publishing has effects outside Appian: it provisions a serverless webapp and
        makes the portal's pages readable by anyone on the internet, subject only to
        the portal's service account permissions. Everything those pages can query
        becomes reachable without a login. Confirm with the user before publishing a
        portal that reads real data.

        Also sets the portal's `shouldPublish` flag, as the Appian designer's checkbox
        does, which means a later save from the designer will re-publish the portal.

        Requires editor access, more than the viewer access needed to read the portal.
        A portal with no page is rejected.
        """
        try:
            resp = await publish_portal.asyncio_detailed(uuid=uuid, client=client, version_id=versionId or UNSET)
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Portal", "action_type": "UPDATE"},
        annotations=ToolAnnotations(
            title="Unpublish Portal",
            readOnlyHint=False,
            destructiveHint=False,
            idempotentHint=False,
            openWorldHint=False,
        ),
    )
    async def unpublishPortal(
        uuid: str,
        versionId: Annotated[
            str | None,
            Field(
                description=(
                    "Concurrency token. Pass the versionId read from getPortal: the unpublish is "
                    "refused with an error if the portal changed in the meantime. If omitted, the "
                    "portal is unpublished regardless of any concurrent change."
                )
            ),
        ] = None,
    ) -> dict:
        """Unpublish an Appian portal, taking its public internet address offline.

        Unlike publishPortal this is synchronous: the teardown finishes before the call
        returns, so `completed` is true and the returned `publish` block is final.

        The portal's public URL stops resolving immediately, breaking existing links
        and bookmarks. The design object is not deleted and can be published again.
        Confirm with the user before unpublishing a portal that is in use.

        Also clears the portal's `shouldPublish` flag so nothing re-publishes it.

        Unpublishing an already-unpublished portal succeeds rather than erroring.
        Requires editor access.
        """
        try:
            resp = await unpublish_portal.asyncio_detailed(uuid=uuid, client=client, version_id=versionId or UNSET)
            return _safe_to_dict(unwrap_response(resp))
        except Exception as e:
            raise tool_error(e) from e

    @mcp.tool(
        meta={"object_type": "Portal", "action_type": "DELETE"},
        annotations=ToolAnnotations(
            title="Delete Portal", readOnlyHint=False, destructiveHint=True, idempotentHint=False, openWorldHint=False
        ),
    )
    async def deletePortal(uuid: str) -> str:
        """Permanently delete an Appian portal design object.

        A published portal is unpublished first, as the Appian designer's delete does,
        so its public URL stops resolving instead of outliving the design object. There
        is no need to call unpublishPortal beforehand.

        The teardown is part of the delete: if it fails, nothing is deleted, so the
        portal is still there to unpublish on a retry.
        """
        try:
            resp = await delete_portal.asyncio_detailed(uuid=uuid, client=client)
            unwrap_response(resp)
            return "Deleted successfully"
        except Exception as e:
            raise tool_error(e) from e
