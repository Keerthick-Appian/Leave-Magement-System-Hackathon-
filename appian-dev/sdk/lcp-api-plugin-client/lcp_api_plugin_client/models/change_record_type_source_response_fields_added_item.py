from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ChangeRecordTypeSourceResponseFieldsAddedItem")


@_attrs_define
class ChangeRecordTypeSourceResponseFieldsAddedItem:
    """
    Attributes:
        field_name (str | Unset):  Example: createdOn.
        source_field_name (str | Unset):  Example: created_on.
        type_ (str | Unset):  Example: DATETIME.
    """

    field_name: str | Unset = UNSET
    source_field_name: str | Unset = UNSET
    type_: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field_name = self.field_name

        source_field_name = self.source_field_name

        type_ = self.type_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if field_name is not UNSET:
            field_dict["fieldName"] = field_name
        if source_field_name is not UNSET:
            field_dict["sourceFieldName"] = source_field_name
        if type_ is not UNSET:
            field_dict["type"] = type_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        field_name = d.pop("fieldName", UNSET)

        source_field_name = d.pop("sourceFieldName", UNSET)

        type_ = d.pop("type", UNSET)

        change_record_type_source_response_fields_added_item = cls(
            field_name=field_name,
            source_field_name=source_field_name,
            type_=type_,
        )

        change_record_type_source_response_fields_added_item.additional_properties = d
        return change_record_type_source_response_fields_added_item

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
