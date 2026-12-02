from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="RemoveObjectsFromApplicationRequest")


@_attrs_define
class RemoveObjectsFromApplicationRequest:
    """Request body for removing design objects from an application.

    Attributes:
        object_uuids (list[str]): UUIDs of the objects to unassociate from the application. For a custom data type, pass
            the type's qualified name (e.g. {urn:com:appian:types:MyApp}OrderItem) in place of a UUID. The objects are only
            unassociated, not deleted. Example: ['a1b2c3d4-e5f6-7890-abcd-ef1234567890',
            '{urn:com:appian:types:MyApp}OrderItem'].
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

        remove_objects_from_application_request = cls(
            object_uuids=object_uuids,
        )

        return remove_objects_from_application_request
