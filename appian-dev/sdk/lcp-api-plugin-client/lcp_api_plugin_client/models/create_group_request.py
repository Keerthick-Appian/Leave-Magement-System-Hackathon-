from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateGroupRequest")


@_attrs_define
class CreateGroupRequest:
    """Request body for creating a new group

    Attributes:
        name (str): The name of the group to create Example: APP_Reviewers.
        description (str | Unset): A text description of the group's purpose (optional) Example: Reviewer group for the
            application.
        parent_group_uuid (str | Unset): UUID of an existing parent group to add this group as a member of (optional)
            Example: a1b2c3d4-e5f6-7890-abcd-ef1234567890.
        app_uuid (str | Unset): UUID of the application to add this group to (optional). When provided, the group is
            created and automatically added to the application. Example: a1b2c3d4-e5f6-7890-abcd-ef1234567890.
    """

    name: str
    description: str | Unset = UNSET
    parent_group_uuid: str | Unset = UNSET
    app_uuid: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        description = self.description

        parent_group_uuid = self.parent_group_uuid

        app_uuid = self.app_uuid

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if parent_group_uuid is not UNSET:
            field_dict["parentGroupUuid"] = parent_group_uuid
        if app_uuid is not UNSET:
            field_dict["appUuid"] = app_uuid

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        description = d.pop("description", UNSET)

        parent_group_uuid = d.pop("parentGroupUuid", UNSET)

        app_uuid = d.pop("appUuid", UNSET)

        create_group_request = cls(
            name=name,
            description=description,
            parent_group_uuid=parent_group_uuid,
            app_uuid=app_uuid,
        )

        return create_group_request
