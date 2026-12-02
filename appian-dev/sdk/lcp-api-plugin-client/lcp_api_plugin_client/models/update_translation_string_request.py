from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.update_translation_string_request_values import UpdateTranslationStringRequestValues


T = TypeVar("T", bound="UpdateTranslationStringRequest")


@_attrs_define
class UpdateTranslationStringRequest:
    """
    Attributes:
        uuid (str): UUID of the string to update
        description (str): Developer-facing label used in translation!Key() SAIL expressions
        values (UpdateTranslationStringRequestValues): Map of locale IETF tag to translated text; default locale value
            is required
        translator_notes (None | str | Unset):
    """

    uuid: str
    description: str
    values: UpdateTranslationStringRequestValues
    translator_notes: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = self.uuid

        description = self.description

        values = self.values.to_dict()

        translator_notes: None | str | Unset
        if isinstance(self.translator_notes, Unset):
            translator_notes = UNSET
        else:
            translator_notes = self.translator_notes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
                "description": description,
                "values": values,
            }
        )
        if translator_notes is not UNSET:
            field_dict["translatorNotes"] = translator_notes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_translation_string_request_values import UpdateTranslationStringRequestValues  # noqa: PLC0415

        d = dict(src_dict)
        uuid = d.pop("uuid")

        description = d.pop("description")

        values = UpdateTranslationStringRequestValues.from_dict(d.pop("values"))

        def _parse_translator_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        translator_notes = _parse_translator_notes(d.pop("translatorNotes", UNSET))

        update_translation_string_request = cls(
            uuid=uuid,
            description=description,
            values=values,
            translator_notes=translator_notes,
        )

        update_translation_string_request.additional_properties = d
        return update_translation_string_request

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
