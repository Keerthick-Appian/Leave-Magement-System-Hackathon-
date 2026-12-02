from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.translation_string_input import TranslationStringInput


T = TypeVar("T", bound="UpdateTranslationSetRequest")


@_attrs_define
class UpdateTranslationSetRequest:
    """Request body for updating a translation set. Every field is optional and an omitted field keeps its current value —
    except `strings`, which is the whole list and not a patch.

    Whether the body carries `strings` decides both what is written and what is answered. With `strings` (even `[]`) it
    is a whole-set write answered with `TranslationSet`, as `POST /objects/batch` serves it. Without `strings` the
    strings are left alone — manage them through `/translation-sets/{uuid}/strings` — and the answer is the
    `TranslationSetDetail` summary.

    `strings` is reconciled: a string the list repeats unchanged is not written at all, one that differs is updated, one
    carrying a uuid the set does not hold is created at that uuid, and one the list omits is deleted. The first of those
    is load-bearing rather than an optimisation — a write replaces a string's variable rows and mints uuids for them,
    and a reference literal's third segment addresses those uuids, so rewriting every string on every edit would break
    every variable reference in the set each time one word changed anywhere in it. Omitting `strings` entirely leaves
    them alone; sending `[]` deletes them all.

    Locale changes are applied in the order that makes them possible: a locale is enabled before the strings that use it
    are written, and the default locale is moved afterwards. That is what lets "add a locale, translate every string
    into it, and make it the default" be one request — the platform refuses a default-locale change while any string
    lacks a value in the new locale, so any other order would make that end state unreachable.

    A locale this environment cannot name is preserved. Such a locale is omitted from a read, so it cannot be in this
    body, so its absence here is not taken as a request to remove it — neither from `enabledLocales` nor from any
    string's `values`.

    Concurrency is opt-in: send the `versionUuid` from `GET /translation-sets/{uuid}` and a set changed since is refused
    with a 409. Without it the update overwrites unconditionally. The platform rotates the token on every write, strings
    included, and the whole-set answer does not carry it.

        Attributes:
            name (None | str | Unset): Display name of the set. Omit to keep the current name; it cannot be cleared.
                Example: Case labels.
            description (None | str | Unset): Description of the set. Omit to keep the current description; pass "" to clear
                it. Example: Every user-visible label, including the audit tab.
            default_locale (str | Unset): The set's default locale, as an IETF language tag. Omit to keep the current
                default. Must be in `enabledLocales` as this request leaves them, and every string must have a value in it once
                the request's strings are written. Example: en-US.
            enabled_locales (list[str] | None | Unset): Every locale the set carries text for, as language tags. Omit to
                keep the current set; must include the default locale. In a body without `strings`, a locale dropped here has
                its translated values deleted from every string in the set. In a whole-set body, a dropped locale loses no
                stored text on its strings unless those strings are also rewritten without it. Example: ['en-US', 'es'].
            strings (list[TranslationStringInput] | Unset): The set's complete string list, which makes this a whole-set
                write. Omit to leave every string untouched. Send `[]` to delete them all.
            version_uuid (None | str | Unset): Optional version UUID for optimistic concurrency. When provided, the update
                is rejected with 409 if the set has been modified since the version was read. Obtain the current value from `GET
                /translation-sets/{uuid}` (getTranslationSet).
    """

    name: None | str | Unset = UNSET
    description: None | str | Unset = UNSET
    default_locale: str | Unset = UNSET
    enabled_locales: list[str] | None | Unset = UNSET
    strings: list[TranslationStringInput] | Unset = UNSET
    version_uuid: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        default_locale = self.default_locale

        enabled_locales: list[str] | None | Unset
        if isinstance(self.enabled_locales, Unset):
            enabled_locales = UNSET
        elif isinstance(self.enabled_locales, list):
            enabled_locales = self.enabled_locales

        else:
            enabled_locales = self.enabled_locales

        strings: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.strings, Unset):
            strings = []
            for strings_item_data in self.strings:
                strings_item = strings_item_data.to_dict()
                strings.append(strings_item)

        version_uuid: None | str | Unset
        if isinstance(self.version_uuid, Unset):
            version_uuid = UNSET
        else:
            version_uuid = self.version_uuid

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if default_locale is not UNSET:
            field_dict["defaultLocale"] = default_locale
        if enabled_locales is not UNSET:
            field_dict["enabledLocales"] = enabled_locales
        if strings is not UNSET:
            field_dict["strings"] = strings
        if version_uuid is not UNSET:
            field_dict["versionUuid"] = version_uuid

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.translation_string_input import TranslationStringInput  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        default_locale = d.pop("defaultLocale", UNSET)

        def _parse_enabled_locales(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                enabled_locales_type_0 = cast(list[str], data)

                return enabled_locales_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        enabled_locales = _parse_enabled_locales(d.pop("enabledLocales", UNSET))

        _strings = d.pop("strings", UNSET)
        strings: list[TranslationStringInput] | Unset = UNSET
        if _strings is not UNSET:
            strings = []
            for strings_item_data in _strings:
                strings_item = TranslationStringInput.from_dict(strings_item_data)

                strings.append(strings_item)

        def _parse_version_uuid(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        version_uuid = _parse_version_uuid(d.pop("versionUuid", UNSET))

        update_translation_set_request = cls(
            name=name,
            description=description,
            default_locale=default_locale,
            enabled_locales=enabled_locales,
            strings=strings,
            version_uuid=version_uuid,
        )

        return update_translation_set_request
