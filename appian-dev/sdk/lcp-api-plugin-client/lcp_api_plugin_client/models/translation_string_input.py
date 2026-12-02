from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.translation_string_input_values import TranslationStringInputValues


T = TypeVar("T", bound="TranslationStringInput")


@_attrs_define
class TranslationStringInput:
    """One string as a write describes it. Separate from `TranslationString` for one reason: there, `uuid` is read-only,
    and here it is required and honoured.

    Honoured because it has to be. A string's uuid is what an expression addresses (`translation!{setUuid}Set
    Name.{stringUuid}TEXT`), so writing a set back with fresh uuids would produce a set that looks correct and that
    every reference to it has stopped resolving. The platform allows this — a supplied uuid is kept and only an absent
    one is minted — and a uuid belonging to a different set is refused rather than moved.

    `variables` is accepted but never taken: it is checked against what the platform derives from the default-locale
    text and the request is refused if the two disagree, so a body read from this API can be sent straight back while a
    hand-edited list cannot claim something the text does not say.

        Attributes:
            uuid (str): The string's identifier, kept as given. Required, including on create: there is no way to add a
                string and learn its uuid afterwards, because a string has no route of its own, so a new string needs a UUID
                invented for it here. Example: 11111111-1111-4111-8111-111111111111.
            values (TranslationStringInputValues): The translated text, keyed by IETF language tag. Every tag must be one of
                the set's `enabledLocales` — a value in a locale the set does not enable is refused rather than stored, because
                the platform would store it, the designer would not show it, and the next read would return a locale the author
                never added. The default locale's value must be present and non-blank. Example: {'en-US': 'Open', 'es':
                'Abierto'}.
            description (str | Unset): Free prose describing what the string is for. Pass "" or omit for none. Example:
                Label above the status column.
            translator_notes (str | Unset): Notes for whoever translates the string. Example: Keep under 20 characters: this
                is a column header..
            variables (list[str] | Unset): The dynamic variables the text interpolates, by name. Optional; checked against
                the derivation and refused if it disagrees, never used in its place. Example: ['count', 'userName'].
    """

    uuid: str
    values: TranslationStringInputValues
    description: str | Unset = UNSET
    translator_notes: str | Unset = UNSET
    variables: list[str] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        uuid = self.uuid

        values = self.values.to_dict()

        description = self.description

        translator_notes = self.translator_notes

        variables: list[str] | Unset = UNSET
        if not isinstance(self.variables, Unset):
            variables = self.variables

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "uuid": uuid,
                "values": values,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if translator_notes is not UNSET:
            field_dict["translatorNotes"] = translator_notes
        if variables is not UNSET:
            field_dict["variables"] = variables

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.translation_string_input_values import TranslationStringInputValues  # noqa: PLC0415

        d = dict(src_dict)
        uuid = d.pop("uuid")

        values = TranslationStringInputValues.from_dict(d.pop("values"))

        description = d.pop("description", UNSET)

        translator_notes = d.pop("translatorNotes", UNSET)

        variables = cast(list[str], d.pop("variables", UNSET))

        translation_string_input = cls(
            uuid=uuid,
            values=values,
            description=description,
            translator_notes=translator_notes,
            variables=variables,
        )

        return translation_string_input
