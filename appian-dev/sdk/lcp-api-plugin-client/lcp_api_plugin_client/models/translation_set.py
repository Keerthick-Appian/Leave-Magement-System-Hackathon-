from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.translation_string import TranslationString


T = TypeVar("T", bound="TranslationSet")


@_attrs_define
class TranslationSet:
    """A translation set and every string in it: the unit an application lists, secures and versions, and the only one of
    the three translation types that is a design object.

    No path serves this schema, for the reason `PhqDashboard` gives: the manifest lists a set under `objectType:
    TRANSLATION_SET` and `POST /objects/batch` returns its body. There is no `GET /translation-sets/{uuid}`.

    A set's strings are IN this body rather than behind a route of their own, and that follows the platform:
    `ix.Type.TRANSLATION_STRING` is not a design object, an application's `translationString` bucket is empty because
    strings reach an export as dependents of the set, and a string's role map, version and fallback role are all its
    set's. So a set without its strings is an empty shell — read an empty `strings` list as "this set has none", never
    as "they were not asked for", because a set whose strings could not be read is refused outright rather than served
    without them.

    Security can be read and written (`GET`/`PUT /objects/{uuid}/security`); a string has no role map of its own, so the
    set's governs every string in it.

        Attributes:
            uuid (str): The set's unique identifier, assigned by the server. A content-style `_a-…_nnn` id, not a plain
                UUID: a translation set is a content object, unlike a Process HQ dashboard. Example:
                _a-0000f020-147f-8000-9bc8-011c48011c48_20412.
            name (str): Display name of the translation set Example: Case labels.
            strings (list[TranslationString]): Every string in the set, sorted by `uuid` — the complete list, not a page.
                Sorted by uuid rather than by name because a uuid is what a reference resolves on and is the one ordering no
                edit to prose can change.
            description (str | Unset): Description of the translation set Example: Every user-visible label in the case
                management interfaces.
            default_locale (str | Unset): The set's default locale, as an IETF language tag (`en-US`, `es`) rather than as
                the numeric locale id the platform stores — an id is a row in one site's `ts_locale` table and identifies
                nothing anywhere else. It is one of `enabledLocales`, and it is reported separately because it is the locale a
                `translation!` reference's trailing text is taken from and the one the platform extracts a string's variables
                from. Example: en-US.
            enabled_locales (list[str] | Unset): Every locale the set carries text for, as language tags, sorted. Sorted
                because the platform holds them as a Set whose iteration order is not a contract, so an unsorted list would let
                two reads of an unedited set differ. Example: ['en-US', 'es'].
    """

    uuid: str
    name: str
    strings: list[TranslationString]
    description: str | Unset = UNSET
    default_locale: str | Unset = UNSET
    enabled_locales: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = self.uuid

        name = self.name

        strings = []
        for strings_item_data in self.strings:
            strings_item = strings_item_data.to_dict()
            strings.append(strings_item)

        description = self.description

        default_locale = self.default_locale

        enabled_locales: list[str] | Unset = UNSET
        if not isinstance(self.enabled_locales, Unset):
            enabled_locales = self.enabled_locales

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
                "name": name,
                "strings": strings,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if default_locale is not UNSET:
            field_dict["defaultLocale"] = default_locale
        if enabled_locales is not UNSET:
            field_dict["enabledLocales"] = enabled_locales

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.translation_string import TranslationString  # noqa: PLC0415

        d = dict(src_dict)
        uuid = d.pop("uuid")

        name = d.pop("name")

        strings = []
        _strings = d.pop("strings")
        for strings_item_data in _strings:
            strings_item = TranslationString.from_dict(strings_item_data)

            strings.append(strings_item)

        description = d.pop("description", UNSET)

        default_locale = d.pop("defaultLocale", UNSET)

        enabled_locales = cast(list[str], d.pop("enabledLocales", UNSET))

        translation_set = cls(
            uuid=uuid,
            name=name,
            strings=strings,
            description=description,
            default_locale=default_locale,
            enabled_locales=enabled_locales,
        )

        translation_set.additional_properties = d
        return translation_set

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
