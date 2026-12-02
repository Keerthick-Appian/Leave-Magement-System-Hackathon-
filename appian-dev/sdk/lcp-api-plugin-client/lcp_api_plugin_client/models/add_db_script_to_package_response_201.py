from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AddDbScriptToPackageResponse201")


@_attrs_define
class AddDbScriptToPackageResponse201:
    """
    Attributes:
        package_uuid (str | Unset):
        document_id (int | Unset):
        name (str | Unset):
        order_index (int | Unset): The 1-based position the script now occupies.
    """

    package_uuid: str | Unset = UNSET
    document_id: int | Unset = UNSET
    name: str | Unset = UNSET
    order_index: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        package_uuid = self.package_uuid

        document_id = self.document_id

        name = self.name

        order_index = self.order_index

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if package_uuid is not UNSET:
            field_dict["packageUuid"] = package_uuid
        if document_id is not UNSET:
            field_dict["documentId"] = document_id
        if name is not UNSET:
            field_dict["name"] = name
        if order_index is not UNSET:
            field_dict["orderIndex"] = order_index

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        package_uuid = d.pop("packageUuid", UNSET)

        document_id = d.pop("documentId", UNSET)

        name = d.pop("name", UNSET)

        order_index = d.pop("orderIndex", UNSET)

        add_db_script_to_package_response_201 = cls(
            package_uuid=package_uuid,
            document_id=document_id,
            name=name,
            order_index=order_index,
        )

        add_db_script_to_package_response_201.additional_properties = d
        return add_db_script_to_package_response_201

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
