from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="TranslationStringInputValues")


@_attrs_define
class TranslationStringInputValues:
    """The translated text, keyed by IETF language tag. Every tag must be one of the set's `enabledLocales` — a value in a
    locale the set does not enable is refused rather than stored, because the platform would store it, the designer
    would not show it, and the next read would return a locale the author never added. The default locale's value must
    be present and non-blank.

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
        translation_string_input_values = cls()

        translation_string_input_values.additional_properties = d
        return translation_string_input_values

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
