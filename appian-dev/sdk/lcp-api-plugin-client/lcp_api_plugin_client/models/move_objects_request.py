from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="MoveObjectsRequest")


@_attrs_define
class MoveObjectsRequest:
    """Request body for moving content objects into a folder

    Attributes:
        object_uuids (list[str]): UUIDs of the objects to move into the folder. Movable objects are: documents, document
            folders, interfaces, expression rules, constants, decisions, and integrations (into a document or rules folder
            as appropriate); and process models and process model folders (into a process model folder). Example:
            ['550e8400-e29b-41d4-a716-446655440000', '660e8400-e29b-41d4-a716-446655440001'].
    """

    object_uuids: list[str]

    def to_dict(self) -> dict[str, Any]:
        object_uuids = self.object_uuids

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "objectUuids": object_uuids,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        object_uuids = cast(list[str], d.pop("objectUuids"))

        move_objects_request = cls(
            object_uuids=object_uuids,
        )

        return move_objects_request
