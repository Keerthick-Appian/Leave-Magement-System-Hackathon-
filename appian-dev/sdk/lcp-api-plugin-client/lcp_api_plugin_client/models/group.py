from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.rest_metadata import RestMetadata


T = TypeVar("T", bound="Group")


@_attrs_define
class Group:
    """Appian group metadata.

    Attributes:
        group_name (str): The unique name of the group (primary identifier) Example: APP_Administrators.
        uuid (str | Unset): The UUID of the group. Most groups have UUIDs assigned at creation time. Some legacy groups
            have none, and the field is then absent. Example: _a-0000ed97-98a4-8000-9bb5-011c48011c48_105467.
        group_id (int | Unset): The internal numeric identifier of the group — the integer an expression sees as
            `group(g, "id")`, and the value a group-typed record field or constant stores. Absent where the SDK object this
            group was read through carries none; an absent id means unknown, never zero. Example: 12345.
        display_name (str | Unset): The human-readable display name of the group Example: App Administrators.
        description (str | Unset): A text description of the group's purpose Example: Administrator group for the
            application.
        group_type (str | Unset): The type of group (STANDARD or DYNAMIC)
        creator (None | str | Unset): Username of the group's creator (response only). Reported by the server and
            accepted by no request body. Example: admin.user.
        created_at (datetime.datetime | Unset): Creation timestamp in ISO 8601 format
        modified_at (datetime.datetime | Unset): Last modification timestamp in ISO 8601 format
        field_rest (RestMetadata | Unset): Response metadata including the Designer URL for this object. Present on get,
            create, and update responses for design objects.
    """

    group_name: str
    uuid: str | Unset = UNSET
    group_id: int | Unset = UNSET
    display_name: str | Unset = UNSET
    description: str | Unset = UNSET
    group_type: str | Unset = UNSET
    creator: None | str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    modified_at: datetime.datetime | Unset = UNSET
    field_rest: RestMetadata | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        group_name = self.group_name

        uuid = self.uuid

        group_id = self.group_id

        display_name = self.display_name

        description = self.description

        group_type = self.group_type

        creator: None | str | Unset
        if isinstance(self.creator, Unset):
            creator = UNSET
        else:
            creator = self.creator

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        modified_at: str | Unset = UNSET
        if not isinstance(self.modified_at, Unset):
            modified_at = self.modified_at.isoformat()

        field_rest: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_rest, Unset):
            field_rest = self.field_rest.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "groupName": group_name,
            }
        )
        if uuid is not UNSET:
            field_dict["uuid"] = uuid
        if group_id is not UNSET:
            field_dict["groupId"] = group_id
        if display_name is not UNSET:
            field_dict["displayName"] = display_name
        if description is not UNSET:
            field_dict["description"] = description
        if group_type is not UNSET:
            field_dict["groupType"] = group_type
        if creator is not UNSET:
            field_dict["creator"] = creator
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if modified_at is not UNSET:
            field_dict["modifiedAt"] = modified_at
        if field_rest is not UNSET:
            field_dict["_rest"] = field_rest

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.rest_metadata import RestMetadata  # noqa: PLC0415

        d = dict(src_dict)
        group_name = d.pop("groupName")

        uuid = d.pop("uuid", UNSET)

        group_id = d.pop("groupId", UNSET)

        display_name = d.pop("displayName", UNSET)

        description = d.pop("description", UNSET)

        group_type = d.pop("groupType", UNSET)

        def _parse_creator(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        creator = _parse_creator(d.pop("creator", UNSET))

        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)

        _modified_at = d.pop("modifiedAt", UNSET)
        modified_at: datetime.datetime | Unset
        if isinstance(_modified_at, Unset):
            modified_at = UNSET
        else:
            modified_at = datetime.datetime.fromisoformat(_modified_at)

        _field_rest = d.pop("_rest", UNSET)
        field_rest: RestMetadata | Unset
        if isinstance(_field_rest, Unset):
            field_rest = UNSET
        else:
            field_rest = RestMetadata.from_dict(_field_rest)

        group = cls(
            group_name=group_name,
            uuid=uuid,
            group_id=group_id,
            display_name=display_name,
            description=description,
            group_type=group_type,
            creator=creator,
            created_at=created_at,
            modified_at=modified_at,
            field_rest=field_rest,
        )

        group.additional_properties = d
        return group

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
