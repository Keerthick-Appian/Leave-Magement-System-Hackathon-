from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.portal_page_width import PortalPageWidth
from ..types import UNSET, Unset

T = TypeVar("T", bound="PortalPage")


@_attrs_define
class PortalPage:
    """A page configuration within a portal.

    A portal page always displays an interface — there is no record-list or action page type as there is for a site.

        Attributes:
            name (str): Display name of the page Example: Submit a Request.
            target_uuid (str): UUID of the interface this page displays Example:
                _a-0000ed97-98a4-8000-9bb5-011c48011c48_105467.
            uuid (str | Unset): The page's unique identifier, assigned by the server. Returned by GET so it can be passed
                back to updatePortal to identify the page; not accepted when creating a portal. Example:
                3f2c1a90-5b7e-4d61-9c34-8a2e5f0b71d4.
            description (str | Unset): Description of the page Example: Support request form.
            web_address_identifier (str | Unset): URL stub for the page (becomes part of the page's public web address).
                Omit to have one generated. Example: submit-a-request.
            icon_id (str | Unset): Font Awesome icon ID (default: "f016") Example: f016.
            width (PortalPageWidth | Unset): Page content width (default: STANDARD) Example: STANDARD.
            visibility_expr (str | Unset): An Appian SAIL expression. Validated on create/update via two-pass validation
                (parse + eval). Invalid expressions are rejected with HTTP 400.
    """

    name: str
    target_uuid: str
    uuid: str | Unset = UNSET
    description: str | Unset = UNSET
    web_address_identifier: str | Unset = UNSET
    icon_id: str | Unset = UNSET
    width: PortalPageWidth | Unset = UNSET
    visibility_expr: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        target_uuid = self.target_uuid

        uuid = self.uuid

        description = self.description

        web_address_identifier = self.web_address_identifier

        icon_id = self.icon_id

        width: str | Unset = UNSET
        if not isinstance(self.width, Unset):
            width = self.width.value

        visibility_expr = self.visibility_expr

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "targetUuid": target_uuid,
            }
        )
        if uuid is not UNSET:
            field_dict["uuid"] = uuid
        if description is not UNSET:
            field_dict["description"] = description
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
        name = d.pop("name")

        target_uuid = d.pop("targetUuid")

        uuid = d.pop("uuid", UNSET)

        description = d.pop("description", UNSET)

        web_address_identifier = d.pop("webAddressIdentifier", UNSET)

        icon_id = d.pop("iconId", UNSET)

        _width = d.pop("width", UNSET)
        width: PortalPageWidth | Unset
        if isinstance(_width, Unset):
            width = UNSET
        else:
            width = PortalPageWidth(_width)

        visibility_expr = d.pop("visibilityExpr", UNSET)

        portal_page = cls(
            name=name,
            target_uuid=target_uuid,
            uuid=uuid,
            description=description,
            web_address_identifier=web_address_identifier,
            icon_id=icon_id,
            width=width,
            visibility_expr=visibility_expr,
        )

        return portal_page
