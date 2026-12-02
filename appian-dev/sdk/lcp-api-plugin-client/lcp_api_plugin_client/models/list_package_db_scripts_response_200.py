from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.package_db_script_summary import PackageDbScriptSummary


T = TypeVar("T", bound="ListPackageDbScriptsResponse200")


@_attrs_define
class ListPackageDbScriptsResponse200:
    """
    Attributes:
        items (list[PackageDbScriptSummary] | Unset):
        total (int | Unset):
        package_uuid (str | Unset):
        data_source_uuid (str | Unset):
    """

    items: list[PackageDbScriptSummary] | Unset = UNSET
    total: int | Unset = UNSET
    package_uuid: str | Unset = UNSET
    data_source_uuid: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        items: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.items, Unset):
            items = []
            for items_item_data in self.items:
                items_item = items_item_data.to_dict()
                items.append(items_item)

        total = self.total

        package_uuid = self.package_uuid

        data_source_uuid = self.data_source_uuid

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if items is not UNSET:
            field_dict["items"] = items
        if total is not UNSET:
            field_dict["total"] = total
        if package_uuid is not UNSET:
            field_dict["packageUuid"] = package_uuid
        if data_source_uuid is not UNSET:
            field_dict["dataSourceUuid"] = data_source_uuid

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.package_db_script_summary import PackageDbScriptSummary  # noqa: PLC0415

        d = dict(src_dict)
        _items = d.pop("items", UNSET)
        items: list[PackageDbScriptSummary] | Unset = UNSET
        if _items is not UNSET:
            items = []
            for items_item_data in _items:
                items_item = PackageDbScriptSummary.from_dict(items_item_data)

                items.append(items_item)

        total = d.pop("total", UNSET)

        package_uuid = d.pop("packageUuid", UNSET)

        data_source_uuid = d.pop("dataSourceUuid", UNSET)

        list_package_db_scripts_response_200 = cls(
            items=items,
            total=total,
            package_uuid=package_uuid,
            data_source_uuid=data_source_uuid,
        )

        list_package_db_scripts_response_200.additional_properties = d
        return list_package_db_scripts_response_200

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
