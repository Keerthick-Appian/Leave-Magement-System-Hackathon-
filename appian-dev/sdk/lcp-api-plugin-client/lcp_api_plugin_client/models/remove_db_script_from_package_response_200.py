from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RemoveDbScriptFromPackageResponse200")


@_attrs_define
class RemoveDbScriptFromPackageResponse200:
    """
    Attributes:
        removed (bool | Unset):
        package_uuid (str | Unset):
        document_id (int | Unset):
    """

    removed: bool | Unset = UNSET
    package_uuid: str | Unset = UNSET
    document_id: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        removed = self.removed

        package_uuid = self.package_uuid

        document_id = self.document_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if removed is not UNSET:
            field_dict["removed"] = removed
        if package_uuid is not UNSET:
            field_dict["packageUuid"] = package_uuid
        if document_id is not UNSET:
            field_dict["documentId"] = document_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        removed = d.pop("removed", UNSET)

        package_uuid = d.pop("packageUuid", UNSET)

        document_id = d.pop("documentId", UNSET)

        remove_db_script_from_package_response_200 = cls(
            removed=removed,
            package_uuid=package_uuid,
            document_id=document_id,
        )

        remove_db_script_from_package_response_200.additional_properties = d
        return remove_db_script_from_package_response_200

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
