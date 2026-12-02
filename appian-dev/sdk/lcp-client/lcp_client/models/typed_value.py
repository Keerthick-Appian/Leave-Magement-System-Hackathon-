from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="TypedValue")


@_attrs_define
class TypedValue:
    """Appian TypedValue as first-class JSON, produced by JsonConverter.toJson().
    Uses #t for the type QName, #v for the value, and optionally #s for
    embedded type definitions. The shapes of #v and #s depend on #t and may
    be arbitrarily nested. Consumers should read the raw response body and
    pass it to JsonConverter.fromJson(). See ARG-0008 §6 for details.

    """

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        typed_value = cls()

        typed_value.additional_properties = d
        return typed_value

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
