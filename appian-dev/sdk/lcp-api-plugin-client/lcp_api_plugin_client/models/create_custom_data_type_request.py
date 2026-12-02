from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.custom_data_type_field_request import CustomDataTypeFieldRequest


T = TypeVar("T", bound="CreateCustomDataTypeRequest")


@_attrs_define
class CreateCustomDataTypeRequest:
    """Request body for creating a new Custom Data Type.

    Attributes:
        name (str): Unique name for the new CDT.
        app_uuid (str): UUID of the application that will own this CDT.
        description (str | Unset): Optional description.
        fields (list[CustomDataTypeFieldRequest] | Unset): Optional initial fields for the CDT.
    """

    name: str
    app_uuid: str
    description: str | Unset = UNSET
    fields: list[CustomDataTypeFieldRequest] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        app_uuid = self.app_uuid

        description = self.description

        fields: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.fields, Unset):
            fields = []
            for fields_item_data in self.fields:
                fields_item = fields_item_data.to_dict()
                fields.append(fields_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "appUuid": app_uuid,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if fields is not UNSET:
            field_dict["fields"] = fields

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.custom_data_type_field_request import CustomDataTypeFieldRequest  # noqa: PLC0415

        d = dict(src_dict)
        name = d.pop("name")

        app_uuid = d.pop("appUuid")

        description = d.pop("description", UNSET)

        _fields = d.pop("fields", UNSET)
        fields: list[CustomDataTypeFieldRequest] | Unset = UNSET
        if _fields is not UNSET:
            fields = []
            for fields_item_data in _fields:
                fields_item = CustomDataTypeFieldRequest.from_dict(fields_item_data)

                fields.append(fields_item)

        create_custom_data_type_request = cls(
            name=name,
            app_uuid=app_uuid,
            description=description,
            fields=fields,
        )

        return create_custom_data_type_request
