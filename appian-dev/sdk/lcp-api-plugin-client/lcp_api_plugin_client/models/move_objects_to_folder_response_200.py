from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MoveObjectsToFolderResponse200")


@_attrs_define
class MoveObjectsToFolderResponse200:
    """
    Attributes:
        moved (bool | Unset):
        target_folder_uuid (str | Unset):
        count (int | Unset):
    """

    moved: bool | Unset = UNSET
    target_folder_uuid: str | Unset = UNSET
    count: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        moved = self.moved

        target_folder_uuid = self.target_folder_uuid

        count = self.count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if moved is not UNSET:
            field_dict["moved"] = moved
        if target_folder_uuid is not UNSET:
            field_dict["targetFolderUuid"] = target_folder_uuid
        if count is not UNSET:
            field_dict["count"] = count

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        moved = d.pop("moved", UNSET)

        target_folder_uuid = d.pop("targetFolderUuid", UNSET)

        count = d.pop("count", UNSET)

        move_objects_to_folder_response_200 = cls(
            moved=moved,
            target_folder_uuid=target_folder_uuid,
            count=count,
        )

        move_objects_to_folder_response_200.additional_properties = d
        return move_objects_to_folder_response_200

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
