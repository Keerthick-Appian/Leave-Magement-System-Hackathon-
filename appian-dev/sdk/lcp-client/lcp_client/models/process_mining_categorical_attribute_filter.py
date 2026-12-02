from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ProcessMiningCategoricalAttributeFilter")


@_attrs_define
class ProcessMiningCategoricalAttributeFilter:
    """
    Attributes:
        type_ (str):
        attribute_name (str):
        values (list[str]):
        inverted (bool | Unset):  Default: False.
    """

    type_: str
    attribute_name: str
    values: list[str]
    inverted: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        attribute_name = self.attribute_name

        values = self.values

        inverted = self.inverted

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "attributeName": attribute_name,
                "values": values,
            }
        )
        if inverted is not UNSET:
            field_dict["inverted"] = inverted

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = d.pop("type")

        attribute_name = d.pop("attributeName")

        values = cast(list[str], d.pop("values"))

        inverted = d.pop("inverted", UNSET)

        process_mining_categorical_attribute_filter = cls(
            type_=type_,
            attribute_name=attribute_name,
            values=values,
            inverted=inverted,
        )

        process_mining_categorical_attribute_filter.additional_properties = d
        return process_mining_categorical_attribute_filter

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
