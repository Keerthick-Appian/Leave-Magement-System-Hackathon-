from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_design_guidance_response_200_batch import GetDesignGuidanceResponse200Batch
    from ..models.get_design_guidance_response_200_items_item import GetDesignGuidanceResponse200ItemsItem


T = TypeVar("T", bound="GetDesignGuidanceResponse200")


@_attrs_define
class GetDesignGuidanceResponse200:
    """
    Attributes:
        items (list[GetDesignGuidanceResponse200ItemsItem] | Unset): Objects that have design guidance findings
        total_findings (int | Unset):
        total_objects (int | Unset):
        total_objects_scanned (int | Unset): Present for app and package scans
        batch (GetDesignGuidanceResponse200Batch | Unset): Pagination cursor for app and package scans
        field_warnings (list[str] | Unset): Warnings about failed sources or skipped scopes
    """

    items: list[GetDesignGuidanceResponse200ItemsItem] | Unset = UNSET
    total_findings: int | Unset = UNSET
    total_objects: int | Unset = UNSET
    total_objects_scanned: int | Unset = UNSET
    batch: GetDesignGuidanceResponse200Batch | Unset = UNSET
    field_warnings: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        items: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.items, Unset):
            items = []
            for items_item_data in self.items:
                items_item = items_item_data.to_dict()
                items.append(items_item)

        total_findings = self.total_findings

        total_objects = self.total_objects

        total_objects_scanned = self.total_objects_scanned

        batch: dict[str, Any] | Unset = UNSET
        if not isinstance(self.batch, Unset):
            batch = self.batch.to_dict()

        field_warnings: list[str] | Unset = UNSET
        if not isinstance(self.field_warnings, Unset):
            field_warnings = self.field_warnings

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if items is not UNSET:
            field_dict["items"] = items
        if total_findings is not UNSET:
            field_dict["totalFindings"] = total_findings
        if total_objects is not UNSET:
            field_dict["totalObjects"] = total_objects
        if total_objects_scanned is not UNSET:
            field_dict["totalObjectsScanned"] = total_objects_scanned
        if batch is not UNSET:
            field_dict["batch"] = batch
        if field_warnings is not UNSET:
            field_dict["_warnings"] = field_warnings

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_design_guidance_response_200_batch import GetDesignGuidanceResponse200Batch  # noqa: PLC0415
        from ..models.get_design_guidance_response_200_items_item import GetDesignGuidanceResponse200ItemsItem  # noqa: PLC0415

        d = dict(src_dict)
        _items = d.pop("items", UNSET)
        items: list[GetDesignGuidanceResponse200ItemsItem] | Unset = UNSET
        if _items is not UNSET:
            items = []
            for items_item_data in _items:
                items_item = GetDesignGuidanceResponse200ItemsItem.from_dict(items_item_data)

                items.append(items_item)

        total_findings = d.pop("totalFindings", UNSET)

        total_objects = d.pop("totalObjects", UNSET)

        total_objects_scanned = d.pop("totalObjectsScanned", UNSET)

        _batch = d.pop("batch", UNSET)
        batch: GetDesignGuidanceResponse200Batch | Unset
        if isinstance(_batch, Unset):
            batch = UNSET
        else:
            batch = GetDesignGuidanceResponse200Batch.from_dict(_batch)

        field_warnings = cast(list[str], d.pop("_warnings", UNSET))

        get_design_guidance_response_200 = cls(
            items=items,
            total_findings=total_findings,
            total_objects=total_objects,
            total_objects_scanned=total_objects_scanned,
            batch=batch,
            field_warnings=field_warnings,
        )

        get_design_guidance_response_200.additional_properties = d
        return get_design_guidance_response_200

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
