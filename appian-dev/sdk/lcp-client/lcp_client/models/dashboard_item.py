from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.dashboard_item_layout import DashboardItemLayout


T = TypeVar("T", bound="DashboardItem")


@_attrs_define
class DashboardItem:
    """A report placed on the dashboard with its grid layout position.

    Attributes:
        item_id (str | Unset): Unique ID within the dashboard (grid layout key).
        report_uuid (str | Unset): Identifier of the report displayed in this item.
        type_ (str | Unset): Item type. V1 supports REPORT only.
        layout (DashboardItemLayout | Unset): Grid position and size for a dashboard item.
    """

    item_id: str | Unset = UNSET
    report_uuid: str | Unset = UNSET
    type_: str | Unset = UNSET
    layout: DashboardItemLayout | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        item_id = self.item_id

        report_uuid = self.report_uuid

        type_ = self.type_

        layout: dict[str, Any] | Unset = UNSET
        if not isinstance(self.layout, Unset):
            layout = self.layout.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if item_id is not UNSET:
            field_dict["itemId"] = item_id
        if report_uuid is not UNSET:
            field_dict["reportUuid"] = report_uuid
        if type_ is not UNSET:
            field_dict["type"] = type_
        if layout is not UNSET:
            field_dict["layout"] = layout

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.dashboard_item_layout import DashboardItemLayout  # noqa: PLC0415

        d = dict(src_dict)
        item_id = d.pop("itemId", UNSET)

        report_uuid = d.pop("reportUuid", UNSET)

        type_ = d.pop("type", UNSET)

        _layout = d.pop("layout", UNSET)
        layout: DashboardItemLayout | Unset
        if isinstance(_layout, Unset):
            layout = UNSET
        else:
            layout = DashboardItemLayout.from_dict(_layout)

        dashboard_item = cls(
            item_id=item_id,
            report_uuid=report_uuid,
            type_=type_,
            layout=layout,
        )

        dashboard_item.additional_properties = d
        return dashboard_item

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
