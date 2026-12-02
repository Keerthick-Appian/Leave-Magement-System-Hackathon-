from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.translation_string_values import TranslationStringValues


T = TypeVar("T", bound="TranslationString")


@_attrs_define
class TranslationString:
    """One string inside a translation set: its translated text in each locale, plus the notes and variables around it.

    Not addressable on its own — it has no manifest entry, no route, no security and no change token a client could
    compare, because the platform gives it none of those (see `TranslationSet`). It is read as part of its set's body
    and written as part of its set.

        Attributes:
            uuid (str): The string's unique identifier, assigned by the server. This is what an expression addresses: a
                reference literal is `translation!{setUuid}Set Name.{stringUuid}TEXT`, and the trailing TEXT is the default-
                locale value as of the expression's last save — it goes stale and must not be matched on. Resolve on this uuid.
                Example: 11111111-1111-4111-8111-111111111111.
            description (str | Unset): Free prose describing what the string is for. Empty for most strings in practice, and
                it is neither the reference label nor an identifier — do not match on it. Example: Label above the status
                column.
            translator_notes (str | Unset): Notes for whoever translates the string Example: Keep under 20 characters: this
                is a column header..
            values (TranslationStringValues | Unset): The translated text, keyed by IETF language tag (`en-US`, `es`) — not
                by the numeric locale id the platform stores, for the reason `TranslationSet.defaultLocale` gives. A locale this
                environment cannot resolve to a tag is omitted rather than reported under its number, so a key here is always a
                tag another site could honour. Example: {'en-US': 'Open', 'es': 'Abierto'}.
            variables (list[str] | Unset): The dynamic variables the text interpolates, by NAME, sorted. The platform
                derives these from the default-locale text on every write, so they are a reading of the text rather than an
                independent field. Names and not uuids: a variable's uuid is minted per site, so carrying one would put a value
                in the body no other site could honour — and a reference literal's third segment
                (`.translationvariables.{variableUuid}name`) does carry it, which means a resolver matching on that uuid cannot
                do it from here. Example: ['count', 'userName'].
    """

    uuid: str
    description: str | Unset = UNSET
    translator_notes: str | Unset = UNSET
    values: TranslationStringValues | Unset = UNSET
    variables: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = self.uuid

        description = self.description

        translator_notes = self.translator_notes

        values: dict[str, Any] | Unset = UNSET
        if not isinstance(self.values, Unset):
            values = self.values.to_dict()

        variables: list[str] | Unset = UNSET
        if not isinstance(self.variables, Unset):
            variables = self.variables

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
            }
        )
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
        from ..models.translation_string_values import TranslationStringValues  # noqa: PLC0415

        d = dict(src_dict)
        uuid = d.pop("uuid")

        description = d.pop("description", UNSET)

        translator_notes = d.pop("translatorNotes", UNSET)

        _values = d.pop("values", UNSET)
        values: TranslationStringValues | Unset
        if isinstance(_values, Unset):
            values = UNSET
        else:
            values = TranslationStringValues.from_dict(_values)

        variables = cast(list[str], d.pop("variables", UNSET))

        translation_string = cls(
            uuid=uuid,
            description=description,
            translator_notes=translator_notes,
            values=values,
            variables=variables,
        )

        translation_string.additional_properties = d
        return translation_string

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
