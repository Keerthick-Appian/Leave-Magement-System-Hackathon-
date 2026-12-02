from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.portal_layout import PortalLayout
from ..models.portal_style import PortalStyle
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.portal_page import PortalPage
    from ..models.portal_publish_status import PortalPublishStatus
    from ..models.rest_metadata import RestMetadata


T = TypeVar("T", bound="Portal")


@_attrs_define
class Portal:
    """Portal metadata.

    A portal is a public-facing site: a navigation structure of interface-backed pages served outside Appian to
    unauthenticated users once published.

        Attributes:
            uuid (str | Unset): The universally unique identifier of the portal Example:
                8c1f5b02-3d47-4a91-9f2e-6b0d4a7c1e83.
            name (str | Unset): The internal name of the portal Example: Customer Support Portal.
            display_name (str | Unset): The display name shown to portal visitors Example: Support.
            web_address_identifier (str | Unset): The URL stub used in the portal's public web address. Unique across every
                portal in the environment. Example: support.
            description (str | Unset): A text description of the portal's purpose Example: Public support request portal.
            layout (PortalLayout | Unset): Navigation bar layout. HEADER_BAR displays pages horizontally across the top.
                SIDEBAR displays pages in a vertically stacked collapsible list on the left. Example: HEADER_BAR.
            style (PortalStyle | Unset): Header bar style (only applies when layout is HEADER_BAR). MERCURY shows page names
                on left with logo on left. OXYGEN shows page names on right with logo on left. Absent when layout is SIDEBAR.
                The site-only HELIUM style is not valid for portals. Example: MERCURY.
            show_navigation (bool | Unset): Whether the navigation bar is shown to portal visitors Example: True.
            service_account_uuid (str | Unset): UUID of the service account the portal's pages read Appian data as. A
                published portal has no logged-in user, so a portal without a service account cannot read data. Example:
                SYSTEM_USER_SERVICE_ACCOUNT_portal-support.
            pages (list[PortalPage] | Unset): The pages configured for this portal
            publish (PortalPublishStatus | Unset): Publish state of a portal, as reported on reads.

                Read-only: the state is changed by POST /portals/{uuid}/publish and POST /portals/{uuid}/unpublish, not by
                writing these fields.
            version_id (str | Unset): Version token for optimistic concurrency control. Include in PUT/DELETE requests to
                prevent stale writes. Unlike most design objects this is an opaque UUID that is regenerated on every save, not
                an increasing number, so it cannot be used to read a historical version. Example:
                4f81c2ab-97d5-4e6a-b0d1-2c7e5a91f3b8.
            field_rest (RestMetadata | Unset): Response metadata including the Designer URL for this object. Present on get,
                create, and update responses for design objects.
    """

    uuid: str | Unset = UNSET
    name: str | Unset = UNSET
    display_name: str | Unset = UNSET
    web_address_identifier: str | Unset = UNSET
    description: str | Unset = UNSET
    layout: PortalLayout | Unset = UNSET
    style: PortalStyle | Unset = UNSET
    show_navigation: bool | Unset = UNSET
    service_account_uuid: str | Unset = UNSET
    pages: list[PortalPage] | Unset = UNSET
    publish: PortalPublishStatus | Unset = UNSET
    version_id: str | Unset = UNSET
    field_rest: RestMetadata | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = self.uuid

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

        service_account_uuid = self.service_account_uuid

        pages: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.pages, Unset):
            pages = []
            for pages_item_data in self.pages:
                pages_item = pages_item_data.to_dict()
                pages.append(pages_item)

        publish: dict[str, Any] | Unset = UNSET
        if not isinstance(self.publish, Unset):
            publish = self.publish.to_dict()

        version_id = self.version_id

        field_rest: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_rest, Unset):
            field_rest = self.field_rest.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if uuid is not UNSET:
            field_dict["uuid"] = uuid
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
        if publish is not UNSET:
            field_dict["publish"] = publish
        if version_id is not UNSET:
            field_dict["versionId"] = version_id
        if field_rest is not UNSET:
            field_dict["_rest"] = field_rest

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.portal_page import PortalPage  # noqa: PLC0415
        from ..models.portal_publish_status import PortalPublishStatus  # noqa: PLC0415
        from ..models.rest_metadata import RestMetadata  # noqa: PLC0415

        d = dict(src_dict)
        uuid = d.pop("uuid", UNSET)

        name = d.pop("name", UNSET)

        display_name = d.pop("displayName", UNSET)

        web_address_identifier = d.pop("webAddressIdentifier", UNSET)

        description = d.pop("description", UNSET)

        _layout = d.pop("layout", UNSET)
        layout: PortalLayout | Unset
        if isinstance(_layout, Unset):
            layout = UNSET
        else:
            layout = PortalLayout(_layout)

        _style = d.pop("style", UNSET)
        style: PortalStyle | Unset
        if isinstance(_style, Unset):
            style = UNSET
        else:
            style = PortalStyle(_style)

        show_navigation = d.pop("showNavigation", UNSET)

        service_account_uuid = d.pop("serviceAccountUuid", UNSET)

        _pages = d.pop("pages", UNSET)
        pages: list[PortalPage] | Unset = UNSET
        if _pages is not UNSET:
            pages = []
            for pages_item_data in _pages:
                pages_item = PortalPage.from_dict(pages_item_data)

                pages.append(pages_item)

        _publish = d.pop("publish", UNSET)
        publish: PortalPublishStatus | Unset
        if isinstance(_publish, Unset):
            publish = UNSET
        else:
            publish = PortalPublishStatus.from_dict(_publish)

        version_id = d.pop("versionId", UNSET)

        _field_rest = d.pop("_rest", UNSET)
        field_rest: RestMetadata | Unset
        if isinstance(_field_rest, Unset):
            field_rest = UNSET
        else:
            field_rest = RestMetadata.from_dict(_field_rest)

        portal = cls(
            uuid=uuid,
            name=name,
            display_name=display_name,
            web_address_identifier=web_address_identifier,
            description=description,
            layout=layout,
            style=style,
            show_navigation=show_navigation,
            service_account_uuid=service_account_uuid,
            pages=pages,
            publish=publish,
            version_id=version_id,
            field_rest=field_rest,
        )

        portal.additional_properties = d
        return portal

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
