from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.custom_data_type_summary import CustomDataTypeSummary


T = TypeVar("T", bound="PaginatedCustomDataTypeList")


@_attrs_define
class PaginatedCustomDataTypeList:
    """Paginated list of Custom Data Types. Each item is a lightweight summary; use getCustomDataType to retrieve fields,
    versionId, and audit timestamps.

        Attributes:
            items (list[CustomDataTypeSummary]):
            total (int): Total number of CDTs matching the query (before pagination).
            limit (int | Unset): Page size used for this response.
            offset (int | Unset): Offset used for this response.
    """

    items: list[CustomDataTypeSummary]
    total: int
    limit: int | Unset = UNSET
    offset: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        items = []
        for items_item_data in self.items:
            items_item = items_item_data.to_dict()
            items.append(items_item)

        total = self.total

        limit = self.limit

        offset = self.offset

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "items": items,
                "total": total,
            }
        )
        if limit is not UNSET:
            field_dict["limit"] = limit
        if offset is not UNSET:
            field_dict["offset"] = offset

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.custom_data_type_summary import CustomDataTypeSummary  # noqa: PLC0415

        d = dict(src_dict)
        items = []
        _items = d.pop("items")
        for items_item_data in _items:
            items_item = CustomDataTypeSummary.from_dict(items_item_data)

            items.append(items_item)

        total = d.pop("total")

        limit = d.pop("limit", UNSET)

        offset = d.pop("offset", UNSET)

        paginated_custom_data_type_list = cls(
            items=items,
            total=total,
            limit=limit,
            offset=offset,
        )

        paginated_custom_data_type_list.additional_properties = d
        return paginated_custom_data_type_list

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
