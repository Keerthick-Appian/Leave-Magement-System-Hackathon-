from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.translation_string_detail_values import TranslationStringDetailValues


T = TypeVar("T", bound="TranslationStringDetail")


@_attrs_define
class TranslationStringDetail:
    """A translation string with all its translated values.

    Attributes:
        uuid (str | Unset):
        description (str | Unset): Developer-facing label used in translation!Key() SAIL expressions
        translator_notes (None | str | Unset): Notes for translators
        values (TranslationStringDetailValues | Unset): Map of locale IETF tag to translated text
        variables (list[str] | Unset): Variable names extracted from translated text (e.g. ["name"] from "{name}")
    """

    uuid: str | Unset = UNSET
    description: str | Unset = UNSET
    translator_notes: None | str | Unset = UNSET
    values: TranslationStringDetailValues | Unset = UNSET
    variables: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = self.uuid

        description = self.description

        translator_notes: None | str | Unset
        if isinstance(self.translator_notes, Unset):
            translator_notes = UNSET
        else:
            translator_notes = self.translator_notes

        values: dict[str, Any] | Unset = UNSET
        if not isinstance(self.values, Unset):
            values = self.values.to_dict()

        variables: list[str] | Unset = UNSET
        if not isinstance(self.variables, Unset):
            variables = self.variables

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if uuid is not UNSET:
            field_dict["uuid"] = uuid
        if description is not UNSET:
            field_dict["description"] = description
        if translator_notes is not UNSET:
            field_dict["translatorNotes"] = translator_notes
        if values is not UNSET:
            field_dict["values"] = values
        if variables is not UNSET:
            field_dict["variables"] = variables

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.translation_string_detail_values import TranslationStringDetailValues  # noqa: PLC0415

        d = dict(src_dict)
        uuid = d.pop("uuid", UNSET)

        description = d.pop("description", UNSET)

        def _parse_translator_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        translator_notes = _parse_translator_notes(d.pop("translatorNotes", UNSET))

        _values = d.pop("values", UNSET)
        values: TranslationStringDetailValues | Unset
        if isinstance(_values, Unset):
            values = UNSET
        else:
            values = TranslationStringDetailValues.from_dict(_values)

        variables = cast(list[str], d.pop("variables", UNSET))

        translation_string_detail = cls(
            uuid=uuid,
            description=description,
            translator_notes=translator_notes,
            values=values,
            variables=variables,
        )

        translation_string_detail.additional_properties = d
        return translation_string_detail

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
