from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.checkpoint_object_type import CheckpointObjectType

T = TypeVar("T", bound="CheckpointObject")


@_attrs_define
class CheckpointObject:
    """A reference to a design object to include in a checkpoint.

    Attributes:
        object_type (CheckpointObjectType): The type of design object that can be included in a checkpoint.
            Limited to object types that support version IDs.
        appian_id (str): The Appian identifier or UUID of the design object.
    """

    object_type: CheckpointObjectType
    appian_id: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_type = self.object_type.value

        appian_id = self.appian_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "objectType": object_type,
                "appianId": appian_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        object_type = CheckpointObjectType(d.pop("objectType"))

        appian_id = d.pop("appianId")

        checkpoint_object = cls(
            object_type=object_type,
            appian_id=appian_id,
        )

        checkpoint_object.additional_properties = d
        return checkpoint_object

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
