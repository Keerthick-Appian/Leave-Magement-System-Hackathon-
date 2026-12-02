from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="TranslationStringValues")


@_attrs_define
class TranslationStringValues:
    """The translated text, keyed by IETF language tag (`en-US`, `es`) — not by the numeric locale id the platform stores,
    for the reason `TranslationSet.defaultLocale` gives. A locale this environment cannot resolve to a tag is omitted
    rather than reported under its number, so a key here is always a tag another site could honour.

        Example:
            {'en-US': 'Open', 'es': 'Abierto'}

    """

    additional_properties: dict[str, str] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        translation_string_values = cls()

        translation_string_values.additional_properties = d
        return translation_string_values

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
