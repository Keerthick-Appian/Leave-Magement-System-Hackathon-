from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.create_translation_string_request_values import CreateTranslationStringRequestValues


T = TypeVar("T", bound="CreateTranslationStringRequest")


@_attrs_define
class CreateTranslationStringRequest:
    """
    Attributes:
        description (str): Developer-facing label used in translation!Key() SAIL expressions
        values (CreateTranslationStringRequestValues): Map of locale IETF tag to translated text; default locale value
            is required
        translator_notes (None | str | Unset): Notes for translators
    """

    description: str
    values: CreateTranslationStringRequestValues
    translator_notes: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        description = self.description

        values = self.values.to_dict()

        translator_notes: None | str | Unset
        if isinstance(self.translator_notes, Unset):
            translator_notes = UNSET
        else:
            translator_notes = self.translator_notes

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "description": description,
                "values": values,
            }
        )
        if translator_notes is not UNSET:
            field_dict["translatorNotes"] = translator_notes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_translation_string_request_values import CreateTranslationStringRequestValues  # noqa: PLC0415

        d = dict(src_dict)
        description = d.pop("description")

        values = CreateTranslationStringRequestValues.from_dict(d.pop("values"))

        def _parse_translator_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        translator_notes = _parse_translator_notes(d.pop("translatorNotes", UNSET))

        create_translation_string_request = cls(
            description=description,
            values=values,
            translator_notes=translator_notes,
        )

        return create_translation_string_request
