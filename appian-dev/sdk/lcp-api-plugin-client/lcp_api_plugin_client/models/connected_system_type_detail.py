from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.conditional_property_group import ConditionalPropertyGroup
    from ..models.operation_summary import OperationSummary
    from ..models.property_descriptor import PropertyDescriptor


T = TypeVar("T", bound="ConnectedSystemTypeDetail")


@_attrs_define
class ConnectedSystemTypeDetail:
    """Full detail for a connected system type including configuration schema.

    Attributes:
        type_id (str): Type identifier Example: system.http.
        name (str): Display name Example: HTTP.
        description (str | Unset): Type description
        operations (list[OperationSummary] | Unset): Child operations for this type
        properties (list[PropertyDescriptor] | Unset): Base configuration schema properties
        one_of (list[ConditionalPropertyGroup] | Unset): Conditional property branches (e.g., auth-type-specific fields)
    """

    type_id: str
    name: str
    description: str | Unset = UNSET
    operations: list[OperationSummary] | Unset = UNSET
    properties: list[PropertyDescriptor] | Unset = UNSET
    one_of: list[ConditionalPropertyGroup] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_id = self.type_id

        name = self.name

        description = self.description

        operations: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.operations, Unset):
            operations = []
            for operations_item_data in self.operations:
                operations_item = operations_item_data.to_dict()
                operations.append(operations_item)

        properties: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.properties, Unset):
            properties = []
            for properties_item_data in self.properties:
                properties_item = properties_item_data.to_dict()
                properties.append(properties_item)

        one_of: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.one_of, Unset):
            one_of = []
            for one_of_item_data in self.one_of:
                one_of_item = one_of_item_data.to_dict()
                one_of.append(one_of_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "typeId": type_id,
                "name": name,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if operations is not UNSET:
            field_dict["operations"] = operations
        if properties is not UNSET:
            field_dict["properties"] = properties
        if one_of is not UNSET:
            field_dict["oneOf"] = one_of

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.conditional_property_group import ConditionalPropertyGroup  # noqa: PLC0415
        from ..models.operation_summary import OperationSummary  # noqa: PLC0415
        from ..models.property_descriptor import PropertyDescriptor  # noqa: PLC0415

        d = dict(src_dict)
        type_id = d.pop("typeId")

        name = d.pop("name")

        description = d.pop("description", UNSET)

        _operations = d.pop("operations", UNSET)
        operations: list[OperationSummary] | Unset = UNSET
        if _operations is not UNSET:
            operations = []
            for operations_item_data in _operations:
                operations_item = OperationSummary.from_dict(operations_item_data)

                operations.append(operations_item)

        _properties = d.pop("properties", UNSET)
        properties: list[PropertyDescriptor] | Unset = UNSET
        if _properties is not UNSET:
            properties = []
            for properties_item_data in _properties:
                properties_item = PropertyDescriptor.from_dict(properties_item_data)

                properties.append(properties_item)

        _one_of = d.pop("oneOf", UNSET)
        one_of: list[ConditionalPropertyGroup] | Unset = UNSET
        if _one_of is not UNSET:
            one_of = []
            for one_of_item_data in _one_of:
                one_of_item = ConditionalPropertyGroup.from_dict(one_of_item_data)

                one_of.append(one_of_item)

        connected_system_type_detail = cls(
            type_id=type_id,
            name=name,
            description=description,
            operations=operations,
            properties=properties,
            one_of=one_of,
        )

        connected_system_type_detail.additional_properties = d
        return connected_system_type_detail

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
