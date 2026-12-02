from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_design_guidance_response_200_items_item_findings_item import (
        GetDesignGuidanceResponse200ItemsItemFindingsItem,
    )


T = TypeVar("T", bound="GetDesignGuidanceResponse200ItemsItem")


@_attrs_define
class GetDesignGuidanceResponse200ItemsItem:
    """
    Attributes:
        object_uuid (str | Unset):
        object_type (str | Unset):
        object_name (str | Unset):
        findings (list[GetDesignGuidanceResponse200ItemsItemFindingsItem] | Unset):
    """

    object_uuid: str | Unset = UNSET
    object_type: str | Unset = UNSET
    object_name: str | Unset = UNSET
    findings: list[GetDesignGuidanceResponse200ItemsItemFindingsItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_uuid = self.object_uuid

        object_type = self.object_type

        object_name = self.object_name

        findings: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.findings, Unset):
            findings = []
            for findings_item_data in self.findings:
                findings_item = findings_item_data.to_dict()
                findings.append(findings_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if object_uuid is not UNSET:
            field_dict["objectUuid"] = object_uuid
        if object_type is not UNSET:
            field_dict["objectType"] = object_type
        if object_name is not UNSET:
            field_dict["objectName"] = object_name
        if findings is not UNSET:
            field_dict["findings"] = findings

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_design_guidance_response_200_items_item_findings_item import (
            GetDesignGuidanceResponse200ItemsItemFindingsItem,  # noqa: PLC0415
        )

        d = dict(src_dict)
        object_uuid = d.pop("objectUuid", UNSET)

        object_type = d.pop("objectType", UNSET)

        object_name = d.pop("objectName", UNSET)

        _findings = d.pop("findings", UNSET)
        findings: list[GetDesignGuidanceResponse200ItemsItemFindingsItem] | Unset = UNSET
        if _findings is not UNSET:
            findings = []
            for findings_item_data in _findings:
                findings_item = GetDesignGuidanceResponse200ItemsItemFindingsItem.from_dict(findings_item_data)

                findings.append(findings_item)

        get_design_guidance_response_200_items_item = cls(
            object_uuid=object_uuid,
            object_type=object_type,
            object_name=object_name,
            findings=findings,
        )

        get_design_guidance_response_200_items_item.additional_properties = d
        return get_design_guidance_response_200_items_item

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
