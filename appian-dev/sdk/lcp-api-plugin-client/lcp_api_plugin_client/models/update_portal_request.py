from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.update_portal_request_layout import UpdatePortalRequestLayout
from ..models.update_portal_request_style import UpdatePortalRequestStyle
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.portal_page_update import PortalPageUpdate


T = TypeVar("T", bound="UpdatePortalRequest")


@_attrs_define
class UpdatePortalRequest:
    """Request body for updating an existing portal. Only provided fields are changed.

    This never publishes or re-publishes the portal; it changes the design object only.

        Attributes:
            version_id (str | Unset): Version token for optimistic concurrency control, as returned by GET. If provided,
                validates against the portal's current version. Example: 4f81c2ab-97d5-4e6a-b0d1-2c7e5a91f3b8.
            name (str | Unset): Internal name of the portal. Must not be blank. Example: Customer Support Portal.
            display_name (str | Unset): Display name shown to portal visitors. Must not be blank. Example: Support.
            web_address_identifier (str | Unset): URL stub for the portal. Letters, numbers, dashes and underscores only,
                and must not be blank. Changing this changes a published portal's public internet address, so existing links and
                bookmarks stop resolving. Must not be used by any other portal in the environment. Example: support.
            description (str | Unset): Description of the portal. Pass "" to clear it. Example: Updated portal description.
            layout (UpdatePortalRequestLayout | Unset): Navigation bar layout. HEADER_BAR displays pages horizontally across
                the top. SIDEBAR displays pages in a vertically stacked collapsible list on the left.
            style (UpdatePortalRequestStyle | Unset): Header bar style (only applies when layout is HEADER_BAR). MERCURY
                shows page names on left with logo on left. OXYGEN shows page names on right with logo on left. Rejected when
                the portal's effective layout is SIDEBAR. The site-only HELIUM style is not valid for portals.
            show_navigation (bool | Unset): Whether to show the navigation bar to portal visitors
            service_account_uuid (None | str | Unset): UUID of the service account the portal's pages read Appian data as.
                Pass "" to clear it. Example: SYSTEM_USER_SERVICE_ACCOUNT_portal-support.
            pages (list[PortalPageUpdate] | Unset): Array of page configurations (optional). Omit to leave the portal's
                pages unchanged. When present, it replaces the page set — any existing page not listed is removed. Must not be
                empty: a portal requires at least one page. At most 10 pages. Each page's targetUuid must name an interface you
                can read.
    """

    version_id: str | Unset = UNSET
    name: str | Unset = UNSET
    display_name: str | Unset = UNSET
    web_address_identifier: str | Unset = UNSET
    description: str | Unset = UNSET
    layout: UpdatePortalRequestLayout | Unset = UNSET
    style: UpdatePortalRequestStyle | Unset = UNSET
    show_navigation: bool | Unset = UNSET
    service_account_uuid: None | str | Unset = UNSET
    pages: list[PortalPageUpdate] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        version_id = self.version_id

        name = self.name

        display_name = self.display_name

        web_address_identifier = self.web_address_identifier

        description = self.description

        layout: str | Unset = UNSET
        if not isinstance(self.layout, Unset):
            layout = self.layout.value

        style: str | Unset = UNSET
        if not isinstance(self.style, Unset):
            style = self.style.value

        show_navigation = self.show_navigation

        service_account_uuid: None | str | Unset
        if isinstance(self.service_account_uuid, Unset):
            service_account_uuid = UNSET
        else:
            service_account_uuid = self.service_account_uuid

        pages: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.pages, Unset):
            pages = []
            for pages_item_data in self.pages:
                pages_item = pages_item_data.to_dict()
                pages.append(pages_item)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if version_id is not UNSET:
            field_dict["versionId"] = version_id
        if name is not UNSET:
            field_dict["name"] = name
        if display_name is not UNSET:
            field_dict["displayName"] = display_name
        if web_address_identifier is not UNSET:
            field_dict["webAddressIdentifier"] = web_address_identifier
        if description is not UNSET:
            field_dict["description"] = description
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
        from ..models.portal_page_update import PortalPageUpdate  # noqa: PLC0415

        d = dict(src_dict)
        version_id = d.pop("versionId", UNSET)

        name = d.pop("name", UNSET)

        display_name = d.pop("displayName", UNSET)

        web_address_identifier = d.pop("webAddressIdentifier", UNSET)

        description = d.pop("description", UNSET)

        _layout = d.pop("layout", UNSET)
        layout: UpdatePortalRequestLayout | Unset
        if isinstance(_layout, Unset):
            layout = UNSET
        else:
            layout = UpdatePortalRequestLayout(_layout)

        _style = d.pop("style", UNSET)
        style: UpdatePortalRequestStyle | Unset
        if isinstance(_style, Unset):
            style = UNSET
        else:
            style = UpdatePortalRequestStyle(_style)

        show_navigation = d.pop("showNavigation", UNSET)

        def _parse_service_account_uuid(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        service_account_uuid = _parse_service_account_uuid(d.pop("serviceAccountUuid", UNSET))

        _pages = d.pop("pages", UNSET)
        pages: list[PortalPageUpdate] | Unset = UNSET
        if _pages is not UNSET:
            pages = []
            for pages_item_data in _pages:
                pages_item = PortalPageUpdate.from_dict(pages_item_data)

                pages.append(pages_item)

        update_portal_request = cls(
            version_id=version_id,
            name=name,
            display_name=display_name,
            web_address_identifier=web_address_identifier,
            description=description,
            layout=layout,
            style=style,
            show_navigation=show_navigation,
            service_account_uuid=service_account_uuid,
            pages=pages,
        )

        return update_portal_request
