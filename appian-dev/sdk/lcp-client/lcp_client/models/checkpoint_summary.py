from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CheckpointSummary")


@_attrs_define
class CheckpointSummary:
    """Aggregate counts providing a quick health check of the checkpoint without
    inspecting each object individually.

        Attributes:
            total_objects (int | Unset): Total number of objects in the checkpoint.
            modified_count (int | Unset): Number of objects that have been modified since the checkpoint was created
                (includes inaccessible objects).
            deleted_count (int | Unset): Number of objects that are inaccessible (deleted or permissions revoked) since the
                checkpoint was created.
    """

    total_objects: int | Unset = UNSET
    modified_count: int | Unset = UNSET
    deleted_count: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        total_objects = self.total_objects

        modified_count = self.modified_count

        deleted_count = self.deleted_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if total_objects is not UNSET:
            field_dict["totalObjects"] = total_objects
        if modified_count is not UNSET:
            field_dict["modifiedCount"] = modified_count
        if deleted_count is not UNSET:
            field_dict["deletedCount"] = deleted_count

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        total_objects = d.pop("totalObjects", UNSET)

        modified_count = d.pop("modifiedCount", UNSET)

        deleted_count = d.pop("deletedCount", UNSET)

        checkpoint_summary = cls(
            total_objects=total_objects,
            modified_count=modified_count,
            deleted_count=deleted_count,
        )

        checkpoint_summary.additional_properties = d
        return checkpoint_summary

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
