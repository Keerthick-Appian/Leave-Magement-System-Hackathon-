from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.application_content_reference_write_object_type import ApplicationContentReferenceWriteObjectType

T = TypeVar("T", bound="ApplicationContentReferenceWrite")


@_attrs_define
class ApplicationContentReferenceWrite:
    """A write-only reference to a design object (used in request bodies).

    Attributes:
        object_type (ApplicationContentReferenceWriteObjectType): The type of design object. This is an extensible
            enumeration —
            new object types may be added in future API versions.
        appian_id (str): The Appian identifier (UUID or legacy ID) of the design object.
    """

    object_type: ApplicationContentReferenceWriteObjectType
    appian_id: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_type = self.object_type.value

        appian_id = self.appian_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "objectType": object_type,
                "appianId": appian_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        object_type = ApplicationContentReferenceWriteObjectType(d.pop("objectType"))

        appian_id = d.pop("appianId")

        application_content_reference_write = cls(
            object_type=object_type,
            appian_id=appian_id,
        )

        application_content_reference_write.additional_properties = d
        return application_content_reference_write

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
