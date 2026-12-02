from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateCustomDataTypeRequest")


@_attrs_define
class UpdateCustomDataTypeRequest:
    """Request body for updating an existing Custom Data Type.

    Attributes:
        name (str | Unset): The CDT's existing name. A CDT cannot be renamed — its name forms the qualified name that
            identifies it — so this may only be the name the CDT already has, and any other value returns 400. Omit it
            unless you are echoing back an object you read.
        description (str | Unset): New description.
        is_hidden (bool | Unset): Set to true to hide this CDT from type pickers and the Designer UI. Set to false to
            make it visible again.
        version_id (str | Unset): Current versionId from a prior get/create response. If provided, the update fails with
            409 if the CDT has been modified since that version.
    """

    name: str | Unset = UNSET
    description: str | Unset = UNSET
    is_hidden: bool | Unset = UNSET
    version_id: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        description = self.description

        is_hidden = self.is_hidden

        version_id = self.version_id

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if is_hidden is not UNSET:
            field_dict["isHidden"] = is_hidden
        if version_id is not UNSET:
            field_dict["versionId"] = version_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

        is_hidden = d.pop("isHidden", UNSET)

        version_id = d.pop("versionId", UNSET)

        update_custom_data_type_request = cls(
            name=name,
            description=description,
            is_hidden=is_hidden,
            version_id=version_id,
        )

        return update_custom_data_type_request
