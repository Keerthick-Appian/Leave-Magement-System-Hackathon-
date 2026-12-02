from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="TranslationSetDetail")


@_attrs_define
class TranslationSetDetail:
    """Full detail of an Appian translation set.

    Attributes:
        uuid (str | Unset):
        name (str | Unset):
        description (None | str | Unset):
        default_locale (str | Unset): IETF language tag of the default locale
        enabled_locales (list[str] | Unset): List of enabled locale IETF tags
        version_uuid (None | str | Unset): Version UUID for optimistic concurrency
        string_count (int | Unset): Number of translation strings in this set
    """

    uuid: str | Unset = UNSET
    name: str | Unset = UNSET
    description: None | str | Unset = UNSET
    default_locale: str | Unset = UNSET
    enabled_locales: list[str] | Unset = UNSET
    version_uuid: None | str | Unset = UNSET
    string_count: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = self.uuid

        name = self.name

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        default_locale = self.default_locale

        enabled_locales: list[str] | Unset = UNSET
        if not isinstance(self.enabled_locales, Unset):
            enabled_locales = self.enabled_locales

        version_uuid: None | str | Unset
        if isinstance(self.version_uuid, Unset):
            version_uuid = UNSET
        else:
            version_uuid = self.version_uuid

        string_count = self.string_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if uuid is not UNSET:
            field_dict["uuid"] = uuid
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if default_locale is not UNSET:
            field_dict["defaultLocale"] = default_locale
        if enabled_locales is not UNSET:
            field_dict["enabledLocales"] = enabled_locales
        if version_uuid is not UNSET:
            field_dict["versionUuid"] = version_uuid
        if string_count is not UNSET:
            field_dict["stringCount"] = string_count

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        uuid = d.pop("uuid", UNSET)

        name = d.pop("name", UNSET)

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        default_locale = d.pop("defaultLocale", UNSET)

        enabled_locales = cast(list[str], d.pop("enabledLocales", UNSET))

        def _parse_version_uuid(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        version_uuid = _parse_version_uuid(d.pop("versionUuid", UNSET))

        string_count = d.pop("stringCount", UNSET)

        translation_set_detail = cls(
            uuid=uuid,
            name=name,
            description=description,
            default_locale=default_locale,
            enabled_locales=enabled_locales,
            version_uuid=version_uuid,
            string_count=string_count,
        )

        translation_set_detail.additional_properties = d
        return translation_set_detail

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
