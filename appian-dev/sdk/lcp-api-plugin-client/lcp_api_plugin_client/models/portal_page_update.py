from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.portal_page_update_width import PortalPageUpdateWidth
from ..types import UNSET, Unset

T = TypeVar("T", bound="PortalPageUpdate")


@_attrs_define
class PortalPageUpdate:
    """A page entry in an updatePortal request.

    Every field is optional. A page is matched to an existing page by uuid and merged: fields you omit keep their
    current values, so `{"uuid": "..."}` on its own keeps a page exactly as it is — including its name, targetUuid,
    webAddressIdentifier, iconId, width, description and visibilityExpr.

    An entry with no uuid is a new page, and then name and targetUuid are required (there is no existing page to inherit
    them from) — the request is rejected with a 400 otherwise.

    A uuid must name a page that already exists on this portal; an unrecognized or malformed uuid is a 400 rather than a
    new page with a caller-chosen id. The same uuid must not appear twice in one array.

        Attributes:
            uuid (str | Unset): The page to update. Must be a uuid returned by GET for a page of this portal — an unknown or
                malformed value is rejected. Omit to add a new page (a UUID is generated server-side), in which case name and
                targetUuid are required. Example: 3f2c1a90-5b7e-4d61-9c34-8a2e5f0b71d4.
            name (str | Unset): Display name of the page. Omit to keep the page's current name. Example: Submit a Support
                Request.
            description (str | Unset): Description of the page. Omit to keep the page's current description; pass "" to
                clear it. Example: Support request form.
            target_uuid (str | Unset): UUID of the interface this page displays. Omit to keep the page's current target.
                Example: _a-0000ed97-98a4-8000-9bb5-011c48011c48_105467.
            web_address_identifier (str | Unset): URL stub for the page. Omit to keep the page's current stub — page URLs
                are part of a published portal's public address and may be bookmarked. Example: submit-a-request.
            icon_id (str | Unset): Font Awesome icon ID. Omit to keep the page's current icon. Example: f016.
            width (PortalPageUpdateWidth | Unset): Page content width. Omit to keep the page's current width. Example: WIDE.
            visibility_expr (str | Unset): An Appian SAIL expression. Validated on create/update via two-pass validation
                (parse + eval). Invalid expressions are rejected with HTTP 400.
    """

    uuid: str | Unset = UNSET
    name: str | Unset = UNSET
    description: str | Unset = UNSET
    target_uuid: str | Unset = UNSET
    web_address_identifier: str | Unset = UNSET
    icon_id: str | Unset = UNSET
    width: PortalPageUpdateWidth | Unset = UNSET
    visibility_expr: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        uuid = self.uuid

        name = self.name

        description = self.description

        target_uuid = self.target_uuid

        web_address_identifier = self.web_address_identifier

        icon_id = self.icon_id

        width: str | Unset = UNSET
        if not isinstance(self.width, Unset):
            width = self.width.value

        visibility_expr = self.visibility_expr

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if uuid is not UNSET:
            field_dict["uuid"] = uuid
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if target_uuid is not UNSET:
            field_dict["targetUuid"] = target_uuid
        if web_address_identifier is not UNSET:
            field_dict["webAddressIdentifier"] = web_address_identifier
        if icon_id is not UNSET:
            field_dict["iconId"] = icon_id
        if width is not UNSET:
            field_dict["width"] = width
        if visibility_expr is not UNSET:
            field_dict["visibilityExpr"] = visibility_expr

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        uuid = d.pop("uuid", UNSET)

        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

        target_uuid = d.pop("targetUuid", UNSET)

        web_address_identifier = d.pop("webAddressIdentifier", UNSET)

        icon_id = d.pop("iconId", UNSET)

        _width = d.pop("width", UNSET)
        width: PortalPageUpdateWidth | Unset
        if isinstance(_width, Unset):
            width = UNSET
        else:
            width = PortalPageUpdateWidth(_width)

        visibility_expr = d.pop("visibilityExpr", UNSET)

        portal_page_update = cls(
            uuid=uuid,
            name=name,
            description=description,
            target_uuid=target_uuid,
            web_address_identifier=web_address_identifier,
            icon_id=icon_id,
            width=width,
            visibility_expr=visibility_expr,
        )

        return portal_page_update
