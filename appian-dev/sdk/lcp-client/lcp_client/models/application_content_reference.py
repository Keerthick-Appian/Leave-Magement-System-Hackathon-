from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.application_content_reference_object_type import ApplicationContentReferenceObjectType
from ..types import UNSET, Unset

T = TypeVar("T", bound="ApplicationContentReference")


@_attrs_define
class ApplicationContentReference:
    """A reference to a design object within an application.

    Attributes:
        object_type (ApplicationContentReferenceObjectType): The type of design object. This is an extensible
            enumeration —
            new object types may be added in future API versions.
        appian_id (str): The Appian identifier (UUID or legacy ID) of the design object.
        name (str | Unset): Display name of the design object (included in GET responses).
    """

    object_type: ApplicationContentReferenceObjectType
    appian_id: str
    name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_type = self.object_type.value

        appian_id = self.appian_id

        name = self.name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "objectType": object_type,
                "appianId": appian_id,
            }
        )
        if name is not UNSET:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        object_type = ApplicationContentReferenceObjectType(d.pop("objectType"))

        appian_id = d.pop("appianId")

        name = d.pop("name", UNSET)

        application_content_reference = cls(
            object_type=object_type,
            appian_id=appian_id,
            name=name,
        )

        application_content_reference.additional_properties = d
        return application_content_reference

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
