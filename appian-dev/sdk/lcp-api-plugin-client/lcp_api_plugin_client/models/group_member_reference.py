from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.group_member_reference_type import GroupMemberReferenceType

T = TypeVar("T", bound="GroupMemberReference")


@_attrs_define
class GroupMemberReference:
    """
    Attributes:
        type_ (GroupMemberReferenceType): Member type
        id (str): Username for users, group UUID for groups
    """

    type_: GroupMemberReferenceType
    id: str

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        id = self.id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "type": type_,
                "id": id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = GroupMemberReferenceType(d.pop("type"))

        id = d.pop("id")

        group_member_reference = cls(
            type_=type_,
            id=id,
        )

        return group_member_reference
