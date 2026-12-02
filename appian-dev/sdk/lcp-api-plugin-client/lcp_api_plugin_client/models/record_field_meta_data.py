from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RecordFieldMetaData")


@_attrs_define
class RecordFieldMetaData:
    """One metadata slot on a record field. Read-only: there is no write route for a slot, and a `PUT` to the field ignores
    this array.

        Attributes:
            uuid (str | Unset): The slot's UUID — not the field's. This is what a reference to a mapped slot names, and it
                is the only stable identity a slot has.
                 Example: slot-uuid-1.
            meta_data_type (int | Unset): Which slot this is: `1` is the input interface, `2` the read-only one. Reported as
                the platform's number rather than translated to a name, because a designer can configure a slot type this API
                has never seen and a number carried through is readable where a rejected one is lost.
                 Example: 1.
            meta_data_ui_object (str | Unset): The UUID of the interface mapped onto this slot, or `""` when the slot is
                defined and nothing is mapped to it — which is a real state a designer can author, and not the same as the slot
                being absent.
                 Example: interface-uuid-1.
    """

    uuid: str | Unset = UNSET
    meta_data_type: int | Unset = UNSET
    meta_data_ui_object: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = self.uuid

        meta_data_type = self.meta_data_type

        meta_data_ui_object = self.meta_data_ui_object

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if uuid is not UNSET:
            field_dict["uuid"] = uuid
        if meta_data_type is not UNSET:
            field_dict["metaDataType"] = meta_data_type
        if meta_data_ui_object is not UNSET:
            field_dict["metaDataUiObject"] = meta_data_ui_object

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        uuid = d.pop("uuid", UNSET)

        meta_data_type = d.pop("metaDataType", UNSET)

        meta_data_ui_object = d.pop("metaDataUiObject", UNSET)

        record_field_meta_data = cls(
            uuid=uuid,
            meta_data_type=meta_data_type,
            meta_data_ui_object=meta_data_ui_object,
        )

        record_field_meta_data.additional_properties = d
        return record_field_meta_data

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
