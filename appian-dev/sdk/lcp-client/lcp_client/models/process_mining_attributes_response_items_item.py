from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ProcessMiningAttributesResponseItemsItem")


@_attrs_define
class ProcessMiningAttributesResponseItemsItem:
    """
    Attributes:
        attribute_name (str | Unset):
        attribute_value (str | Unset):
        frequency (int | Unset):
        metric (float | Unset): Computed metric value
    """

    attribute_name: str | Unset = UNSET
    attribute_value: str | Unset = UNSET
    frequency: int | Unset = UNSET
    metric: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        attribute_name = self.attribute_name

        attribute_value = self.attribute_value

        frequency = self.frequency

        metric = self.metric

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if attribute_name is not UNSET:
            field_dict["attributeName"] = attribute_name
        if attribute_value is not UNSET:
            field_dict["attributeValue"] = attribute_value
        if frequency is not UNSET:
            field_dict["frequency"] = frequency
        if metric is not UNSET:
            field_dict["metric"] = metric

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        attribute_name = d.pop("attributeName", UNSET)

        attribute_value = d.pop("attributeValue", UNSET)

        frequency = d.pop("frequency", UNSET)

        metric = d.pop("metric", UNSET)

        process_mining_attributes_response_items_item = cls(
            attribute_name=attribute_name,
            attribute_value=attribute_value,
            frequency=frequency,
            metric=metric,
        )

        process_mining_attributes_response_items_item.additional_properties = d
        return process_mining_attributes_response_items_item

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
