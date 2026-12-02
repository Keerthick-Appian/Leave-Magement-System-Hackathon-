from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="EnvironmentFunctionParameter")


@_attrs_define
class EnvironmentFunctionParameter:
    """
    Attributes:
        name (str): The keyword this parameter is passed by. Example: operator.
        required (bool):  Example: True.
        unlimited (bool | Unset): Present and `true` when this parameter absorbs any number of arguments. Example: True.
        type_name (str | Unset): The parameter's system type name, when it has one. Example: Text.
        description (str | Unset): The designer's help text for the parameter, when the function declares one. Example:
            The comparison operator to apply..
        enumeration (str | Unset): The name of the enumeration the parameter's valid values come from, when it has one.
            Example: queryFilterOperators.
    """

    name: str
    required: bool
    unlimited: bool | Unset = UNSET
    type_name: str | Unset = UNSET
    description: str | Unset = UNSET
    enumeration: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        required = self.required

        unlimited = self.unlimited

        type_name = self.type_name

        description = self.description

        enumeration = self.enumeration

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "required": required,
            }
        )
        if unlimited is not UNSET:
            field_dict["unlimited"] = unlimited
        if type_name is not UNSET:
            field_dict["typeName"] = type_name
        if description is not UNSET:
            field_dict["description"] = description
        if enumeration is not UNSET:
            field_dict["enumeration"] = enumeration

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        required = d.pop("required")

        unlimited = d.pop("unlimited", UNSET)

        type_name = d.pop("typeName", UNSET)

        description = d.pop("description", UNSET)

        enumeration = d.pop("enumeration", UNSET)

        environment_function_parameter = cls(
            name=name,
            required=required,
            unlimited=unlimited,
            type_name=type_name,
            description=description,
            enumeration=enumeration,
        )

        environment_function_parameter.additional_properties = d
        return environment_function_parameter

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
