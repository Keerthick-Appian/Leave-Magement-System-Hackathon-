from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="DataStoreEntityMappingColumnsType0Item")


@_attrs_define
class DataStoreEntityMappingColumnsType0Item:
    """
    Attributes:
        field (str): The field's name, as the data type spells it.
             Example: createdOn.
        column (str): The column the field is stored in.
             Example: CREATED_ON.
        id (bool): Whether the field is the entity's primary key.
             Example: False.
    """

    field: str
    column: str
    id: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field = self.field

        column = self.column

        id = self.id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "field": field,
                "column": column,
                "id": id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        field = d.pop("field")

        column = d.pop("column")

        id = d.pop("id")

        data_store_entity_mapping_columns_type_0_item = cls(
            field=field,
            column=column,
            id=id,
        )

        data_store_entity_mapping_columns_type_0_item.additional_properties = d
        return data_store_entity_mapping_columns_type_0_item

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
