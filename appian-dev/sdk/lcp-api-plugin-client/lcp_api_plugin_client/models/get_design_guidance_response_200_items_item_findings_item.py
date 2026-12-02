from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetDesignGuidanceResponse200ItemsItemFindingsItem")


@_attrs_define
class GetDesignGuidanceResponse200ItemsItemFindingsItem:
    """
    Attributes:
        key (str | Unset): The guidance rule identifier
        severity (str | Unset): HIGH or MEDIUM
        instance_count (int | Unset):
        message_parameters (list[str] | Unset):
        guidance_type (str | Unset): RECOMMENDATION or SECURITY — distinguishes design recommendations from security
            warnings
    """

    key: str | Unset = UNSET
    severity: str | Unset = UNSET
    instance_count: int | Unset = UNSET
    message_parameters: list[str] | Unset = UNSET
    guidance_type: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        severity = self.severity

        instance_count = self.instance_count

        message_parameters: list[str] | Unset = UNSET
        if not isinstance(self.message_parameters, Unset):
            message_parameters = self.message_parameters

        guidance_type = self.guidance_type

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if key is not UNSET:
            field_dict["key"] = key
        if severity is not UNSET:
            field_dict["severity"] = severity
        if instance_count is not UNSET:
            field_dict["instanceCount"] = instance_count
        if message_parameters is not UNSET:
            field_dict["messageParameters"] = message_parameters
        if guidance_type is not UNSET:
            field_dict["guidanceType"] = guidance_type

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        key = d.pop("key", UNSET)

        severity = d.pop("severity", UNSET)

        instance_count = d.pop("instanceCount", UNSET)

        message_parameters = cast(list[str], d.pop("messageParameters", UNSET))

        guidance_type = d.pop("guidanceType", UNSET)

        get_design_guidance_response_200_items_item_findings_item = cls(
            key=key,
            severity=severity,
            instance_count=instance_count,
            message_parameters=message_parameters,
            guidance_type=guidance_type,
        )

        get_design_guidance_response_200_items_item_findings_item.additional_properties = d
        return get_design_guidance_response_200_items_item_findings_item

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
