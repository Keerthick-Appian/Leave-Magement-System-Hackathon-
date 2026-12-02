from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.process_mining_attributes_response_items_item import ProcessMiningAttributesResponseItemsItem
    from ..models.process_mining_attributes_response_value_counts_item import (
        ProcessMiningAttributesResponseValueCountsItem,
    )


T = TypeVar("T", bound="ProcessMiningAttributesResponse")


@_attrs_define
class ProcessMiningAttributesResponse:
    """
    Attributes:
        items (list[ProcessMiningAttributesResponseItemsItem]):
        total (int):
        limit (int | Unset):
        offset (int | Unset):
        value_counts (list[ProcessMiningAttributesResponseValueCountsItem] | Unset): Distinct value counts per attribute
            (when queryValueCounts is true)
    """

    items: list[ProcessMiningAttributesResponseItemsItem]
    total: int
    limit: int | Unset = UNSET
    offset: int | Unset = UNSET
    value_counts: list[ProcessMiningAttributesResponseValueCountsItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        items = []
        for items_item_data in self.items:
            items_item = items_item_data.to_dict()
            items.append(items_item)

        total = self.total

        limit = self.limit

        offset = self.offset

        value_counts: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.value_counts, Unset):
            value_counts = []
            for value_counts_item_data in self.value_counts:
                value_counts_item = value_counts_item_data.to_dict()
                value_counts.append(value_counts_item)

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
        if value_counts is not UNSET:
            field_dict["valueCounts"] = value_counts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.process_mining_attributes_response_items_item import ProcessMiningAttributesResponseItemsItem  # noqa: PLC0415
        from ..models.process_mining_attributes_response_value_counts_item import (
            ProcessMiningAttributesResponseValueCountsItem,  # noqa: PLC0415
        )

        d = dict(src_dict)
        items = []
        _items = d.pop("items")
        for items_item_data in _items:
            items_item = ProcessMiningAttributesResponseItemsItem.from_dict(items_item_data)

            items.append(items_item)

        total = d.pop("total")

        limit = d.pop("limit", UNSET)

        offset = d.pop("offset", UNSET)

        _value_counts = d.pop("valueCounts", UNSET)
        value_counts: list[ProcessMiningAttributesResponseValueCountsItem] | Unset = UNSET
        if _value_counts is not UNSET:
            value_counts = []
            for value_counts_item_data in _value_counts:
                value_counts_item = ProcessMiningAttributesResponseValueCountsItem.from_dict(value_counts_item_data)

                value_counts.append(value_counts_item)

        process_mining_attributes_response = cls(
            items=items,
            total=total,
            limit=limit,
            offset=offset,
            value_counts=value_counts,
        )

        process_mining_attributes_response.additional_properties = d
        return process_mining_attributes_response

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
