from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ApiVersionInfo")


@_attrs_define
class ApiVersionInfo:
    """
    Attributes:
        version (str): Version identifier in YYYY-MM-DD format Example: 2026-05-11.
        carried_until (None | str | Unset): Last date this version is guaranteed to be carried, in YYYY-MM-DD format.
            Null means always carried. Example: 2026-06-11.
        successor_version (None | str | Unset): The version that replaces this one, if available. Null if this is the
            latest.
    """

    version: str
    carried_until: None | str | Unset = UNSET
    successor_version: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        version = self.version

        carried_until: None | str | Unset
        if isinstance(self.carried_until, Unset):
            carried_until = UNSET
        else:
            carried_until = self.carried_until

        successor_version: None | str | Unset
        if isinstance(self.successor_version, Unset):
            successor_version = UNSET
        else:
            successor_version = self.successor_version

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "version": version,
            }
        )
        if carried_until is not UNSET:
            field_dict["carriedUntil"] = carried_until
        if successor_version is not UNSET:
            field_dict["successorVersion"] = successor_version

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        version = d.pop("version")

        def _parse_carried_until(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        carried_until = _parse_carried_until(d.pop("carriedUntil", UNSET))

        def _parse_successor_version(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        successor_version = _parse_successor_version(d.pop("successorVersion", UNSET))

        api_version_info = cls(
            version=version,
            carried_until=carried_until,
            successor_version=successor_version,
        )

        api_version_info.additional_properties = d
        return api_version_info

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
