from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.site_page_update_type import SitePageUpdateType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.data_fabric_insights_page_configuration import DataFabricInsightsPageConfiguration


T = TypeVar("T", bound="SitePageUpdate")


@_attrs_define
class SitePageUpdate:
    """A page entry in an updateSite request.

    Every field is optional. A page is matched to an existing page by uuid and merged: fields you omit keep their
    current values, so `{"uuid": "..."}` on its own keeps a page exactly as it is — including its name, targetUuid,
    webAddressIdentifier, iconId, description and visibilityExpr.

    An entry with no uuid is a new page, and then name and targetUuid are required (there is no existing page to inherit
    them from) — the request is rejected with a 400 otherwise.

    A uuid must name a page that already exists on this site; an unrecognized or malformed uuid is a 400 rather than a
    new page with a caller-chosen id. The same uuid must not appear twice in one array.

        Attributes:
            uuid (str | Unset): The page to update. Must be a uuid returned by GET for a page of this site — an unknown or
                malformed value is rejected. Omit to add a new page (a UUID is generated server-side), in which case name and
                targetUuid are required. Example: 3f2c1a90-5b7e-4d61-9c34-8a2e5f0b71d4.
            name (str | Unset): Display name of the page. Omit to keep the page's current name. Example: Home.
            type_ (SitePageUpdateType | Unset): Page type. INTERFACE displays an interface object. RECORD_LIST displays a
                record type's configured record list. ACTION displays a process model's start form. TEMPO_REPORT and TASK_REPORT
                display a report (one stored object, distinguished by a flag). DATA_FABRIC_INSIGHTS displays the Data Fabric
                Insights home page and takes no targetUuid. PHQ_DASHBOARD displays a Process HQ dashboard. PAGE_GROUP is a page
                that holds child pages instead of a target, so it takes an iconId and no targetUuid. UNKNOWN is read-only — it
                is how a page whose target kind this API version cannot name is reported, and it is refused on write. Omit to
                keep the page's current type. Example: INTERFACE.
            description (str | Unset): Description of the page. Omit to keep the page's current description; pass "" to
                clear it. Example: Home page for customer portal.
            target_uuid (str | Unset): UUID of the target design object for this page. For INTERFACE pages, pass an
                interface UUID. For RECORD_LIST pages, pass a record type UUID. For ACTION pages, pass a process model UUID. For
                TEMPO_REPORT and TASK_REPORT pages, pass a report UUID. For PHQ_DASHBOARD pages, pass a dashboard UUID.
                DATA_FABRIC_INSIGHTS and PAGE_GROUP pages take no target. Omit to keep the page's current target. Example:
                _a-0000ed97-98a4-8000-9bb5-011c48011c48_105467.
            web_address_identifier (str | Unset): URL stub for the page (becomes part of the page's web address). Omit to
                keep the page's current stub — page URLs are user-visible and may be bookmarked. Example: home.
            icon_id (str | Unset): Font Awesome icon ID. Omit to keep the page's current icon. Example: f015.
            visibility_expr (str | Unset): An Appian SAIL expression. Validated on create/update via two-pass validation
                (parse + eval). Invalid expressions are rejected with HTTP 400.
            title_expr (str | Unset): An Appian SAIL expression. Validated on create/update via two-pass validation (parse +
                eval). Invalid expressions are rejected with HTTP 400.
            children (list[SitePageUpdate] | Unset): Child pages, for a PAGE_GROUP. A group has no target of its own; these
                are the pages it holds. Omit for any other type.
            dfi_config (DataFabricInsightsPageConfiguration | Unset): What a Data Fabric Insights home page shows. It is the
                one page kind with no targetUuid, so without this the page would carry no configuration at all.
    """

    uuid: str | Unset = UNSET
    name: str | Unset = UNSET
    type_: SitePageUpdateType | Unset = UNSET
    description: str | Unset = UNSET
    target_uuid: str | Unset = UNSET
    web_address_identifier: str | Unset = UNSET
    icon_id: str | Unset = UNSET
    visibility_expr: str | Unset = UNSET
    title_expr: str | Unset = UNSET
    children: list[SitePageUpdate] | Unset = UNSET
    dfi_config: DataFabricInsightsPageConfiguration | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        uuid = self.uuid

        name = self.name

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        description = self.description

        target_uuid = self.target_uuid

        web_address_identifier = self.web_address_identifier

        icon_id = self.icon_id

        visibility_expr = self.visibility_expr

        title_expr = self.title_expr

        children: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.children, Unset):
            children = []
            for children_item_data in self.children:
                children_item = children_item_data.to_dict()
                children.append(children_item)

        dfi_config: dict[str, Any] | Unset = UNSET
        if not isinstance(self.dfi_config, Unset):
            dfi_config = self.dfi_config.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if uuid is not UNSET:
            field_dict["uuid"] = uuid
        if name is not UNSET:
            field_dict["name"] = name
        if type_ is not UNSET:
            field_dict["type"] = type_
        if description is not UNSET:
            field_dict["description"] = description
        if target_uuid is not UNSET:
            field_dict["targetUuid"] = target_uuid
        if web_address_identifier is not UNSET:
            field_dict["webAddressIdentifier"] = web_address_identifier
        if icon_id is not UNSET:
            field_dict["iconId"] = icon_id
        if visibility_expr is not UNSET:
            field_dict["visibilityExpr"] = visibility_expr
        if title_expr is not UNSET:
            field_dict["titleExpr"] = title_expr
        if children is not UNSET:
            field_dict["children"] = children
        if dfi_config is not UNSET:
            field_dict["dfiConfig"] = dfi_config

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.data_fabric_insights_page_configuration import DataFabricInsightsPageConfiguration  # noqa: PLC0415

        d = dict(src_dict)
        uuid = d.pop("uuid", UNSET)

        name = d.pop("name", UNSET)

        _type_ = d.pop("type", UNSET)
        type_: SitePageUpdateType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = SitePageUpdateType(_type_)

        description = d.pop("description", UNSET)

        target_uuid = d.pop("targetUuid", UNSET)

        web_address_identifier = d.pop("webAddressIdentifier", UNSET)

        icon_id = d.pop("iconId", UNSET)

        visibility_expr = d.pop("visibilityExpr", UNSET)

        title_expr = d.pop("titleExpr", UNSET)

        _children = d.pop("children", UNSET)
        children: list[SitePageUpdate] | Unset = UNSET
        if _children is not UNSET:
            children = []
            for children_item_data in _children:
                children_item = SitePageUpdate.from_dict(children_item_data)

                children.append(children_item)

        _dfi_config = d.pop("dfiConfig", UNSET)
        dfi_config: DataFabricInsightsPageConfiguration | Unset
        if isinstance(_dfi_config, Unset):
            dfi_config = UNSET
        else:
            dfi_config = DataFabricInsightsPageConfiguration.from_dict(_dfi_config)

        site_page_update = cls(
            uuid=uuid,
            name=name,
            type_=type_,
            description=description,
            target_uuid=target_uuid,
            web_address_identifier=web_address_identifier,
            icon_id=icon_id,
            visibility_expr=visibility_expr,
            title_expr=title_expr,
            children=children,
            dfi_config=dfi_config,
        )

        return site_page_update
