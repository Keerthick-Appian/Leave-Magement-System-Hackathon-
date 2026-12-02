from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="AddObjectsToApplicationRequest")


@_attrs_define
class AddObjectsToApplicationRequest:
    """Request body for adding design objects to an application.

    Attributes:
        object_uuids (list[str]): UUIDs of the objects to add to the application. The object's type is inferred from
            each UUID server-side, so no type is declared. For a custom data type, pass the type's qualified name (e.g.
            {urn:com:appian:types:MyApp}OrderItem) in place of a UUID. A UUID that resolves to nothing, or to an object that
            cannot belong to an application, is rejected per-object. Example: ['a1b2c3d4-e5f6-7890-abcd-ef1234567890',
            '_a-0000e5bd-0e0e-8000-4d53-01ef9001ef90_6844', '{urn:com:appian:types:MyApp}OrderItem'].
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

        add_objects_to_application_request = cls(
            object_uuids=object_uuids,
        )

        return add_objects_to_application_request
