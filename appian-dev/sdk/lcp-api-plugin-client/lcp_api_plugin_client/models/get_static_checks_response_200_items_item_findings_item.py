from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetStaticChecksResponse200ItemsItemFindingsItem")


@_attrs_define
class GetStaticChecksResponse200ItemsItemFindingsItem:
    """
    Attributes:
        source (str | Unset): Always STATIC_CHECK for this endpoint
        key (str | Unset): The static-check rule identifier
        severity (str | Unset): HIGH or MEDIUM
        message (str | Unset): Object-specific finding message
        key_description (str | Unset): Generic human-readable description of this finding's key
    """

    source: str | Unset = UNSET
    key: str | Unset = UNSET
    severity: str | Unset = UNSET
    message: str | Unset = UNSET
    key_description: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        source = self.source

        key = self.key

        severity = self.severity

        message = self.message

        key_description = self.key_description

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if source is not UNSET:
            field_dict["source"] = source
        if key is not UNSET:
            field_dict["key"] = key
        if severity is not UNSET:
            field_dict["severity"] = severity
        if message is not UNSET:
            field_dict["message"] = message
        if key_description is not UNSET:
            field_dict["keyDescription"] = key_description

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        source = d.pop("source", UNSET)

        key = d.pop("key", UNSET)

        severity = d.pop("severity", UNSET)

        message = d.pop("message", UNSET)

        key_description = d.pop("keyDescription", UNSET)

        get_static_checks_response_200_items_item_findings_item = cls(
            source=source,
            key=key,
            severity=severity,
            message=message,
            key_description=key_description,
        )

        get_static_checks_response_200_items_item_findings_item.additional_properties = d
        return get_static_checks_response_200_items_item_findings_item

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
