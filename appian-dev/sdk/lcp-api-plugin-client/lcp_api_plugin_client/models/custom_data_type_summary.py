from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CustomDataTypeSummary")


@_attrs_define
class CustomDataTypeSummary:
    """Lightweight summary of a Custom Data Type returned in list responses. Use getCustomDataType to fetch fields,
    versionId, and audit timestamps.

        Attributes:
            type_reference (str): Qualified XML name for this type, e.g. "{urn:com:appian:types:MyApp}OrderItem". This is
                the CDT's durable identity — the platform defines a data type's uuid as exactly this string — and the value
                every other endpoint takes.
            name (str): Human-readable CDT name.
            id (int | Unset): Numeric type id of the CDT's current version. Not an identifier: every field mutation
                deactivates the type and mints a new id, and no endpoint accepts it. Reported because data store entities
                reference their CDT by this id, which makes version drift visible. Address the CDT by typeReference.
            description (None | str | Unset): Optional description.
            is_hidden (bool | Unset): Whether this CDT is hidden from type pickers and the Designer UI.
    """

    type_reference: str
    name: str
    id: int | Unset = UNSET
    description: None | str | Unset = UNSET
    is_hidden: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_reference = self.type_reference

        name = self.name

        id = self.id

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        is_hidden = self.is_hidden

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "typeReference": type_reference,
                "name": name,
            }
        )
        if id is not UNSET:
            field_dict["id"] = id
        if description is not UNSET:
            field_dict["description"] = description
        if is_hidden is not UNSET:
            field_dict["isHidden"] = is_hidden

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_reference = d.pop("typeReference")

        name = d.pop("name")

        id = d.pop("id", UNSET)

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        is_hidden = d.pop("isHidden", UNSET)

        custom_data_type_summary = cls(
            type_reference=type_reference,
            name=name,
            id=id,
            description=description,
            is_hidden=is_hidden,
        )

        custom_data_type_summary.additional_properties = d
        return custom_data_type_summary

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
