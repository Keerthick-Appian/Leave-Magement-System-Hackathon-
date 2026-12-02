from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ProcessMiningAttributesResponseValueCountsItem")


@_attrs_define
class ProcessMiningAttributesResponseValueCountsItem:
    """
    Attributes:
        attribute_name (str | Unset):
        unique_values (int | Unset):
    """

    attribute_name: str | Unset = UNSET
    unique_values: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        attribute_name = self.attribute_name

        unique_values = self.unique_values

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if attribute_name is not UNSET:
            field_dict["attributeName"] = attribute_name
        if unique_values is not UNSET:
            field_dict["uniqueValues"] = unique_values

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        attribute_name = d.pop("attributeName", UNSET)

        unique_values = d.pop("uniqueValues", UNSET)

        process_mining_attributes_response_value_counts_item = cls(
            attribute_name=attribute_name,
            unique_values=unique_values,
        )

        process_mining_attributes_response_value_counts_item.additional_properties = d
        return process_mining_attributes_response_value_counts_item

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
