from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.create_translation_set_request_security_type_0 import CreateTranslationSetRequestSecurityType0
    from ..models.translation_string_input import TranslationStringInput


T = TypeVar("T", bound="CreateTranslationSetRequest")


@_attrs_define
class CreateTranslationSetRequest:
    """Request body for creating a translation set.

    Two forms share this route, told apart by whether the body carries `strings`. With `strings` (even `[]`) it is a
    whole-set create — the set and every string in it in one request, because a string is not addressable on its own
    (see `TranslationSet`) — and the 201 answers with the set exactly as `POST /objects/batch` serves it
    (`TranslationSet`). Without `strings` the set is created empty, strings are added through `POST /translation-
    sets/{uuid}/strings`, and the 201 answers with the `TranslationSetDetail` summary, which carries `versionUuid` and
    `stringCount`.

        Attributes:
            name (str): Display name of the set. Unique across the environment: a name another set already holds is refused
                with a 409. Example: Case labels.
            default_locale (str): The set's default locale, as an IETF language tag (from `GET /translation-locales`). Must
                be one of `enabledLocales`, and must be a tag this environment's locale table holds — an unknown tag is refused,
                naming it, rather than silently dropped. Example: en-US.
            enabled_locales (list[str]): Every locale the set carries text for, as language tags. Must include
                `defaultLocale`. Example: ['en-US', 'es'].
            description (None | str | Unset): Description of the set. Example: Every user-visible label in the case
                management interfaces.
            strings (list[TranslationStringInput] | Unset): The set's strings, which makes this a whole-set create answered
                with `TranslationSet`. Send an empty list to create a set with none — the normal first state of a set an author
                has not written into yet. Omit the key for the fields-only form answered with `TranslationSetDetail`.
            app_uuid (None | str | Unset): Application to add the set to. Also gives it that application's security, using a
                translation set's own roles. Only administrator and viewer are set: an application's role map has no editor tier
                for `TRANSLATION_SET_EDITOR` to be taken from, and inventing one would grant write access the application never
                granted. Example: _a-0000f020-147f-8000-9bc8-011c48011c48_18187.
            security (CreateTranslationSetRequestSecurityType0 | None | Unset): Optional role map to apply after creation
                (and after `appUuid`'s inherited security). Applied with the merge `PUT /objects/{uuid}/security` uses: each
                role named here replaces that role's groups, and a role not named keeps what it had. Valid roles are
                "administrator", "editor" and "viewer"; groups are named by uuid in `groupUuids`. A malformed value is refused
                before anything is created. If the set is created but the role map is refused (an unknown group, say), the error
                says so and names the set's uuid.
    """

    name: str
    default_locale: str
    enabled_locales: list[str]
    description: None | str | Unset = UNSET
    strings: list[TranslationStringInput] | Unset = UNSET
    app_uuid: None | str | Unset = UNSET
    security: CreateTranslationSetRequestSecurityType0 | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.create_translation_set_request_security_type_0 import CreateTranslationSetRequestSecurityType0  # noqa: PLC0415

        name = self.name

        default_locale = self.default_locale

        enabled_locales = self.enabled_locales

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        strings: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.strings, Unset):
            strings = []
            for strings_item_data in self.strings:
                strings_item = strings_item_data.to_dict()
                strings.append(strings_item)

        app_uuid: None | str | Unset
        if isinstance(self.app_uuid, Unset):
            app_uuid = UNSET
        else:
            app_uuid = self.app_uuid

        security: dict[str, Any] | None | Unset
        if isinstance(self.security, Unset):
            security = UNSET
        elif isinstance(self.security, CreateTranslationSetRequestSecurityType0):
            security = self.security.to_dict()
        else:
            security = self.security

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "defaultLocale": default_locale,
                "enabledLocales": enabled_locales,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if strings is not UNSET:
            field_dict["strings"] = strings
        if app_uuid is not UNSET:
            field_dict["appUuid"] = app_uuid
        if security is not UNSET:
            field_dict["security"] = security

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_translation_set_request_security_type_0 import CreateTranslationSetRequestSecurityType0  # noqa: PLC0415
        from ..models.translation_string_input import TranslationStringInput  # noqa: PLC0415

        d = dict(src_dict)
        name = d.pop("name")

        default_locale = d.pop("defaultLocale")

        enabled_locales = cast(list[str], d.pop("enabledLocales"))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        _strings = d.pop("strings", UNSET)
        strings: list[TranslationStringInput] | Unset = UNSET
        if _strings is not UNSET:
            strings = []
            for strings_item_data in _strings:
                strings_item = TranslationStringInput.from_dict(strings_item_data)

                strings.append(strings_item)

        def _parse_app_uuid(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        app_uuid = _parse_app_uuid(d.pop("appUuid", UNSET))

        def _parse_security(data: object) -> CreateTranslationSetRequestSecurityType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                security_type_0 = CreateTranslationSetRequestSecurityType0.from_dict(data)

                return security_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateTranslationSetRequestSecurityType0 | None | Unset, data)

        security = _parse_security(d.pop("security", UNSET))

        create_translation_set_request = cls(
            name=name,
            default_locale=default_locale,
            enabled_locales=enabled_locales,
            description=description,
            strings=strings,
            app_uuid=app_uuid,
            security=security,
        )

        return create_translation_set_request
