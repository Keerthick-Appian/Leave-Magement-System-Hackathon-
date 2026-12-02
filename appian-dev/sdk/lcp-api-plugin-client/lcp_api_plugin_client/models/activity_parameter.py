from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ActivityParameter")


@_attrs_define
class ActivityParameter:
    """A parameter for an activity class in a process node

    Attributes:
        name (str | Unset): Parameter name Example: assignees.
        key (str | Unset): Parameter key Example: assignees.
        expression (str | Unset): Expression value for the parameter Example: pv!approvers.
        value (str | Unset): Literal value for the parameter Example: admin.
        data_type (int | Unset): Data type of the parameter Example: 3.
    """

    name: str | Unset = UNSET
    key: str | Unset = UNSET
    expression: str | Unset = UNSET
    value: str | Unset = UNSET
    data_type: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        key = self.key

        expression = self.expression

        value = self.value

        data_type = self.data_type

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if key is not UNSET:
            field_dict["key"] = key
        if expression is not UNSET:
            field_dict["expression"] = expression
        if value is not UNSET:
            field_dict["value"] = value
        if data_type is not UNSET:
            field_dict["dataType"] = data_type

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        key = d.pop("key", UNSET)

        expression = d.pop("expression", UNSET)

        value = d.pop("value", UNSET)

        data_type = d.pop("dataType", UNSET)

        activity_parameter = cls(
            name=name,
            key=key,
            expression=expression,
            value=value,
            data_type=data_type,
        )

        activity_parameter.additional_properties = d
        return activity_parameter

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
