from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ValidateDesignObjectsResponse200Batch")


@_attrs_define
class ValidateDesignObjectsResponse200Batch:
    """App/package scope only — pagination cursor

    Attributes:
        start_index (int | Unset):
        page_size (int | Unset):
        objects_in_batch (int | Unset):
        total_objects (int | Unset):
        next_start_index (int | Unset):
        is_last_batch (bool | Unset):
    """

    start_index: int | Unset = UNSET
    page_size: int | Unset = UNSET
    objects_in_batch: int | Unset = UNSET
    total_objects: int | Unset = UNSET
    next_start_index: int | Unset = UNSET
    is_last_batch: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        start_index = self.start_index

        page_size = self.page_size

        objects_in_batch = self.objects_in_batch

        total_objects = self.total_objects

        next_start_index = self.next_start_index

        is_last_batch = self.is_last_batch

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if start_index is not UNSET:
            field_dict["startIndex"] = start_index
        if page_size is not UNSET:
            field_dict["pageSize"] = page_size
        if objects_in_batch is not UNSET:
            field_dict["objectsInBatch"] = objects_in_batch
        if total_objects is not UNSET:
            field_dict["totalObjects"] = total_objects
        if next_start_index is not UNSET:
            field_dict["nextStartIndex"] = next_start_index
        if is_last_batch is not UNSET:
            field_dict["isLastBatch"] = is_last_batch

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        start_index = d.pop("startIndex", UNSET)

        page_size = d.pop("pageSize", UNSET)

        objects_in_batch = d.pop("objectsInBatch", UNSET)

        total_objects = d.pop("totalObjects", UNSET)

        next_start_index = d.pop("nextStartIndex", UNSET)

        is_last_batch = d.pop("isLastBatch", UNSET)

        validate_design_objects_response_200_batch = cls(
            start_index=start_index,
            page_size=page_size,
            objects_in_batch=objects_in_batch,
            total_objects=total_objects,
            next_start_index=next_start_index,
            is_last_batch=is_last_batch,
        )

        validate_design_objects_response_200_batch.additional_properties = d
        return validate_design_objects_response_200_batch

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
