from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.create_portal_request_layout import CreatePortalRequestLayout
from ..models.create_portal_request_style import CreatePortalRequestStyle
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.portal_page import PortalPage


T = TypeVar("T", bound="CreatePortalRequest")


@_attrs_define
class CreatePortalRequest:
    """Request body for creating a new portal.

    The portal is created unpublished. Publish it with POST /portals/{uuid}/publish.

        Attributes:
            name (str): Internal name of the portal. Must not be blank. Example: Customer Support Portal.
            web_address_identifier (str): URL stub for the portal, which becomes part of its public internet address.
                Letters, numbers, dashes and underscores only. Must not be used by any other portal in the environment. Example:
                support.
            display_name (str | Unset): Display name shown to portal visitors. Defaults to name, and is required when name
                is longer than 150 characters. Example: Support.
            description (str | Unset): Description of the portal (optional) Example: Public support request portal.
            app_uuid (str | Unset): UUID of the application to add this portal to (optional). When provided, the portal is
                created and automatically added to the application with inherited security. Example:
                2997debb-a9f0-4048-9845-8508afc82870.
            layout (CreatePortalRequestLayout | Unset): Navigation bar layout. HEADER_BAR (default) displays pages
                horizontally across the top. SIDEBAR displays pages in a vertically stacked collapsible list on the left.
            style (CreatePortalRequestStyle | Unset): Header bar style (only applies when layout is HEADER_BAR). MERCURY
                (default) shows page names on left with logo on left. OXYGEN shows page names on right with logo on left.
                Sending style together with layout SIDEBAR is rejected. The site-only HELIUM style is not valid for portals.
            show_navigation (bool | Unset): Whether to show the navigation bar to portal visitors (default: true) Default:
                True.
            service_account_uuid (str | Unset): UUID of the service account the portal's pages read Appian data as. A
                published portal has no logged-in user, so a portal created without one is a valid design object that cannot
                read Appian data once published. Example: SYSTEM_USER_SERVICE_ACCOUNT_portal-support.
            pages (list[PortalPage] | Unset): Array of page configurations (optional). At most 10 pages. Each page's
                targetUuid must name an interface you can read.
    """

    name: str
    web_address_identifier: str
    display_name: str | Unset = UNSET
    description: str | Unset = UNSET
    app_uuid: str | Unset = UNSET
    layout: CreatePortalRequestLayout | Unset = UNSET
    style: CreatePortalRequestStyle | Unset = UNSET
    show_navigation: bool | Unset = True
    service_account_uuid: str | Unset = UNSET
    pages: list[PortalPage] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        web_address_identifier = self.web_address_identifier

        display_name = self.display_name

        description = self.description

        app_uuid = self.app_uuid

        layout: str | Unset = UNSET
        if not isinstance(self.layout, Unset):
            layout = self.layout.value

        style: str | Unset = UNSET
        if not isinstance(self.style, Unset):
            style = self.style.value

        show_navigation = self.show_navigation

        service_account_uuid = self.service_account_uuid

        pages: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.pages, Unset):
            pages = []
            for pages_item_data in self.pages:
                pages_item = pages_item_data.to_dict()
                pages.append(pages_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "webAddressIdentifier": web_address_identifier,
            }
        )
        if display_name is not UNSET:
            field_dict["displayName"] = display_name
        if description is not UNSET:
            field_dict["description"] = description
        if app_uuid is not UNSET:
            field_dict["appUuid"] = app_uuid
        if layout is not UNSET:
            field_dict["layout"] = layout
        if style is not UNSET:
            field_dict["style"] = style
        if show_navigation is not UNSET:
            field_dict["showNavigation"] = show_navigation
        if service_account_uuid is not UNSET:
            field_dict["serviceAccountUuid"] = service_account_uuid
        if pages is not UNSET:
            field_dict["pages"] = pages

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.portal_page import PortalPage  # noqa: PLC0415

        d = dict(src_dict)
        name = d.pop("name")

        web_address_identifier = d.pop("webAddressIdentifier")

        display_name = d.pop("displayName", UNSET)

        description = d.pop("description", UNSET)

        app_uuid = d.pop("appUuid", UNSET)

        _layout = d.pop("layout", UNSET)
        layout: CreatePortalRequestLayout | Unset
        if isinstance(_layout, Unset):
            layout = UNSET
        else:
            layout = CreatePortalRequestLayout(_layout)

        _style = d.pop("style", UNSET)
        style: CreatePortalRequestStyle | Unset
        if isinstance(_style, Unset):
            style = UNSET
        else:
            style = CreatePortalRequestStyle(_style)

        show_navigation = d.pop("showNavigation", UNSET)

        service_account_uuid = d.pop("serviceAccountUuid", UNSET)

        _pages = d.pop("pages", UNSET)
        pages: list[PortalPage] | Unset = UNSET
        if _pages is not UNSET:
            pages = []
            for pages_item_data in _pages:
                pages_item = PortalPage.from_dict(pages_item_data)

                pages.append(pages_item)

        create_portal_request = cls(
            name=name,
            web_address_identifier=web_address_identifier,
            display_name=display_name,
            description=description,
            app_uuid=app_uuid,
            layout=layout,
            style=style,
            show_navigation=show_navigation,
            service_account_uuid=service_account_uuid,
            pages=pages,
        )

        return create_portal_request
