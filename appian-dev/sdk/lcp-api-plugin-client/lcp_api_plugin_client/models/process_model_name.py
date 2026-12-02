from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ProcessModelName")


@_attrs_define
class ProcessModelName:
    """Process model name, ALWAYS a map of locale code to the localized name — the mapper runs it through
    LocaleStringSerializer.toMap, so a single-locale model comes back as {en_US: "…"} and never as a bare string.
    Creation and update requests may send either a bare string (stored in the primary locale of the site) or a map; see
    CreateProcessModelRequest.name.

        Example:
            {'en_US': 'Order Approval Process'}

    """

    additional_properties: dict[str, str] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        process_model_name = cls()

        process_model_name.additional_properties = d
        return process_model_name

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> str:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: str) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
