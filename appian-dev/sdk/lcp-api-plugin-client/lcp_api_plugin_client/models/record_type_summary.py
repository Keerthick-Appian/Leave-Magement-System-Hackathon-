from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RecordTypeSummary")


@_attrs_define
class RecordTypeSummary:
    """Lightweight summary of a Record Type for list responses. Carries only uuid, name, description and pluralName — the
    data source, fields and relationships come from GET /record-types/{uuid}.

        Attributes:
            uuid (str | Unset): The Appian UUID identifier Example: _a-0000ef01-4394-8000-fc94-7f0000014e7a_12345.
            name (str | Unset): The display name Example: UserForm.
            description (str | Unset): A text description Example: User input form.
            plural_name (str | Unset): The plural form of the record type name Example: Customers.
    """

    uuid: str | Unset = UNSET
    name: str | Unset = UNSET
    description: str | Unset = UNSET
    plural_name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = self.uuid

        name = self.name

        description = self.description

        plural_name = self.plural_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if uuid is not UNSET:
            field_dict["uuid"] = uuid
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if plural_name is not UNSET:
            field_dict["pluralName"] = plural_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        uuid = d.pop("uuid", UNSET)

        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

        plural_name = d.pop("pluralName", UNSET)

        record_type_summary = cls(
            uuid=uuid,
            name=name,
            description=description,
            plural_name=plural_name,
        )

        record_type_summary.additional_properties = d
        return record_type_summary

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
