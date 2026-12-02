from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.rule_folder_object_object_type import RuleFolderObjectObjectType
from ..types import UNSET, Unset

T = TypeVar("T", bound="RuleFolderObject")


@_attrs_define
class RuleFolderObject:
    """A design object returned in a folder's objects list — an interface, expression rule, constant, decision, or
    integration.

        Attributes:
            uuid (str):
            name (str):
            object_type (RuleFolderObjectObjectType): The kind of design object — interface, expression rule, constant,
                decision, or integration.
            description (str | Unset):
            parent_folder_uuid (None | str | Unset):
    """

    uuid: str
    name: str
    object_type: RuleFolderObjectObjectType
    description: str | Unset = UNSET
    parent_folder_uuid: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = self.uuid

        name = self.name

        object_type = self.object_type.value

        description = self.description

        parent_folder_uuid: None | str | Unset
        if isinstance(self.parent_folder_uuid, Unset):
            parent_folder_uuid = UNSET
        else:
            parent_folder_uuid = self.parent_folder_uuid

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
                "name": name,
                "objectType": object_type,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if parent_folder_uuid is not UNSET:
            field_dict["parentFolderUuid"] = parent_folder_uuid

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        uuid = d.pop("uuid")

        name = d.pop("name")

        object_type = RuleFolderObjectObjectType(d.pop("objectType"))

        description = d.pop("description", UNSET)

        def _parse_parent_folder_uuid(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        parent_folder_uuid = _parse_parent_folder_uuid(d.pop("parentFolderUuid", UNSET))

        rule_folder_object = cls(
            uuid=uuid,
            name=name,
            object_type=object_type,
            description=description,
            parent_folder_uuid=parent_folder_uuid,
        )

        rule_folder_object.additional_properties = d
        return rule_folder_object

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
