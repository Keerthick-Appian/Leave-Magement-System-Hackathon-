from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PackageDbScriptSummary")


@_attrs_define
class PackageDbScriptSummary:
    """
    Attributes:
        id (int | Unset):
        order_index (int | Unset):
        document_id (int | Unset):
        document_uuid (str | Unset):
        name (str | Unset):
        created_timestamp (int | Unset):
    """

    id: int | Unset = UNSET
    order_index: int | Unset = UNSET
    document_id: int | Unset = UNSET
    document_uuid: str | Unset = UNSET
    name: str | Unset = UNSET
    created_timestamp: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        order_index = self.order_index

        document_id = self.document_id

        document_uuid = self.document_uuid

        name = self.name

        created_timestamp = self.created_timestamp

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if order_index is not UNSET:
            field_dict["orderIndex"] = order_index
        if document_id is not UNSET:
            field_dict["documentId"] = document_id
        if document_uuid is not UNSET:
            field_dict["documentUuid"] = document_uuid
        if name is not UNSET:
            field_dict["name"] = name
        if created_timestamp is not UNSET:
            field_dict["createdTimestamp"] = created_timestamp

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        order_index = d.pop("orderIndex", UNSET)

        document_id = d.pop("documentId", UNSET)

        document_uuid = d.pop("documentUuid", UNSET)

        name = d.pop("name", UNSET)

        created_timestamp = d.pop("createdTimestamp", UNSET)

        package_db_script_summary = cls(
            id=id,
            order_index=order_index,
            document_id=document_id,
            document_uuid=document_uuid,
            name=name,
            created_timestamp=created_timestamp,
        )

        package_db_script_summary.additional_properties = d
        return package_db_script_summary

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
