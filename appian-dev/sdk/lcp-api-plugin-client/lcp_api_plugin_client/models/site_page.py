from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.site_page_type import SitePageType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.data_fabric_insights_page_configuration import DataFabricInsightsPageConfiguration


T = TypeVar("T", bound="SitePage")


@_attrs_define
class SitePage:
    """A page configuration within a site. Two of the page types target no object — DATA_FABRIC_INSIGHTS is configured
    rather than pointed at, and PAGE_GROUP holds child pages — so targetUuid is required for every other type but must
    be omitted for those two, which is why it is not listed as required here. Nor is name, because a page's title is a
    static name or an expression (titleExpr), exactly one of the two.

        Attributes:
            uuid (str | Unset): The page's unique identifier, assigned by the server. Returned by GET so it can be passed
                back to updateSite to identify the page; not accepted when creating a site.
            name (str | Unset): Display name of the page Example: Home.
            type_ (SitePageType | Unset): Page type. INTERFACE (default) displays an interface object. RECORD_LIST displays
                a record type's configured record list. ACTION displays a process model's start form. TEMPO_REPORT and
                TASK_REPORT display a report (one stored object, distinguished by a flag). DATA_FABRIC_INSIGHTS displays the
                Data Fabric Insights home page and takes no targetUuid. PHQ_DASHBOARD displays a Process HQ dashboard.
                PAGE_GROUP is a page that holds child pages instead of a target, so it requires an iconId and takes no
                targetUuid. UNKNOWN is read-only: it is how a page whose target kind this API version cannot name is reported,
                so the gap is visible rather than silently mislabelled, and it is refused on write. A type this Appian version
                does not support is also refused, naming the type. Default: SitePageType.INTERFACE. Example: INTERFACE.
            description (str | Unset): Description of the page Example: Home page for customer portal.
            target_uuid (str | Unset): UUID of the target design object for this page. Required for every type except
                DATA_FABRIC_INSIGHTS and PAGE_GROUP, which target nothing and refuse a target. For INTERFACE pages, pass an
                interface UUID. For RECORD_LIST pages, pass a record type UUID. For ACTION pages, pass a process model UUID. For
                TEMPO_REPORT and TASK_REPORT pages, pass a report UUID. For PHQ_DASHBOARD pages, pass a dashboard UUID. Example:
                _a-0000ed97-98a4-8000-9bb5-011c48011c48_105467.
            web_address_identifier (str | Unset): URL stub for the page (becomes part of the page's web address). Omit to
                have one generated. Example: home.
            icon_id (str | Unset): Font Awesome icon ID. Example: f015.
            visibility_expr (str | Unset): An Appian SAIL expression. Validated on create/update via two-pass validation
                (parse + eval). Invalid expressions are rejected with HTTP 400.
            title_expr (str | Unset): An Appian SAIL expression. Validated on create/update via two-pass validation (parse +
                eval). Invalid expressions are rejected with HTTP 400.
            target_type_qname (str | Unset): The page's raw stored target-type QName. Present only when type is UNKNOWN, so
                a target kind newer than this plugin build is identifiable rather than merely unnamed. Absent for every type
                this API can name. Example: {http://www.appian.com/ae/types/2009}SomeNewerKind.
            children (list[SitePage] | Unset): A PAGE_GROUP's child pages. Omitted for a page with none.
            dfi_config (DataFabricInsightsPageConfiguration | Unset): What a Data Fabric Insights home page shows. It is the
                one page kind with no targetUuid, so without this the page would carry no configuration at all.
    """

    uuid: str | Unset = UNSET
    name: str | Unset = UNSET
    type_: SitePageType | Unset = SitePageType.INTERFACE
    description: str | Unset = UNSET
    target_uuid: str | Unset = UNSET
    web_address_identifier: str | Unset = UNSET
    icon_id: str | Unset = UNSET
    visibility_expr: str | Unset = UNSET
    title_expr: str | Unset = UNSET
    target_type_qname: str | Unset = UNSET
    children: list[SitePage] | Unset = UNSET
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

        target_type_qname = self.target_type_qname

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
        if target_type_qname is not UNSET:
            field_dict["targetTypeQname"] = target_type_qname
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
        type_: SitePageType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = SitePageType(_type_)

        description = d.pop("description", UNSET)

        target_uuid = d.pop("targetUuid", UNSET)

        web_address_identifier = d.pop("webAddressIdentifier", UNSET)

        icon_id = d.pop("iconId", UNSET)

        visibility_expr = d.pop("visibilityExpr", UNSET)

        title_expr = d.pop("titleExpr", UNSET)

        target_type_qname = d.pop("targetTypeQname", UNSET)

        _children = d.pop("children", UNSET)
        children: list[SitePage] | Unset = UNSET
        if _children is not UNSET:
            children = []
            for children_item_data in _children:
                children_item = SitePage.from_dict(children_item_data)

                children.append(children_item)

        _dfi_config = d.pop("dfiConfig", UNSET)
        dfi_config: DataFabricInsightsPageConfiguration | Unset
        if isinstance(_dfi_config, Unset):
            dfi_config = UNSET
        else:
            dfi_config = DataFabricInsightsPageConfiguration.from_dict(_dfi_config)

        site_page = cls(
            uuid=uuid,
            name=name,
            type_=type_,
            description=description,
            target_uuid=target_uuid,
            web_address_identifier=web_address_identifier,
            icon_id=icon_id,
            visibility_expr=visibility_expr,
            title_expr=title_expr,
            target_type_qname=target_type_qname,
            children=children,
            dfi_config=dfi_config,
        )

        return site_page
