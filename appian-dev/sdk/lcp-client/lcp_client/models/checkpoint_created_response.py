from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.checkpoint_object_snapshot import CheckpointObjectSnapshot


T = TypeVar("T", bound="CheckpointCreatedResponse")


@_attrs_define
class CheckpointCreatedResponse:
    """Response returned when a checkpoint is successfully created. Includes the
    checkpoint UUID and per-object version information recorded at snapshot time.

        Attributes:
            uuid (UUID): Unique identifier for the created checkpoint.
            objects (list[CheckpointObjectSnapshot]): Per-object snapshot information, including the version recorded.
    """

    uuid: UUID
    objects: list[CheckpointObjectSnapshot]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = str(self.uuid)

        objects = []
        for objects_item_data in self.objects:
            objects_item = objects_item_data.to_dict()
            objects.append(objects_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
                "objects": objects,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.checkpoint_object_snapshot import CheckpointObjectSnapshot  # noqa: PLC0415

        d = dict(src_dict)
        uuid = UUID(d.pop("uuid"))

        objects = []
        _objects = d.pop("objects")
        for objects_item_data in _objects:
            objects_item = CheckpointObjectSnapshot.from_dict(objects_item_data)

            objects.append(objects_item)

        checkpoint_created_response = cls(
            uuid=uuid,
            objects=objects,
        )

        checkpoint_created_response.additional_properties = d
        return checkpoint_created_response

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
