from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.process_model_variable_parameter_mode import ProcessModelVariableParameterMode
from ..types import UNSET, Unset

T = TypeVar("T", bound="ProcessModelVariable")


@_attrs_define
class ProcessModelVariable:
    """
    Attributes:
        name (str):
        type_ (str): Type QName (e.g., {http://www.appian.com/ae/types/2009}Text)
        multiple (bool): Whether the variable is a list type
        description (None | str | Unset):
        required (bool | Unset): Whether the variable is required as a process input
        parameter_mode (ProcessModelVariableParameterMode | Unset): Whether the variable is an input, output, or both
        hidden (bool | Unset): Whether the designer marked the variable Hidden, which hides it from parent
            processes, reports and process history. This is the single "Hidden" checkbox on
            the process variable, not a separate subprocess-visibility concept. Consumers use
            it to exclude such variables from process-model tool results.
    """

    name: str
    type_: str
    multiple: bool
    description: None | str | Unset = UNSET
    required: bool | Unset = UNSET
    parameter_mode: ProcessModelVariableParameterMode | Unset = UNSET
    hidden: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        type_ = self.type_

        multiple = self.multiple

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        required = self.required

        parameter_mode: str | Unset = UNSET
        if not isinstance(self.parameter_mode, Unset):
            parameter_mode = self.parameter_mode.value

        hidden = self.hidden

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "type": type_,
                "multiple": multiple,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if required is not UNSET:
            field_dict["required"] = required
        if parameter_mode is not UNSET:
            field_dict["parameterMode"] = parameter_mode
        if hidden is not UNSET:
            field_dict["hidden"] = hidden

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        type_ = d.pop("type")

        multiple = d.pop("multiple")

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        required = d.pop("required", UNSET)

        _parameter_mode = d.pop("parameterMode", UNSET)
        parameter_mode: ProcessModelVariableParameterMode | Unset
        if isinstance(_parameter_mode, Unset):
            parameter_mode = UNSET
        else:
            parameter_mode = ProcessModelVariableParameterMode(_parameter_mode)

        hidden = d.pop("hidden", UNSET)

        process_model_variable = cls(
            name=name,
            type_=type_,
            multiple=multiple,
            description=description,
            required=required,
            parameter_mode=parameter_mode,
            hidden=hidden,
        )

        process_model_variable.additional_properties = d
        return process_model_variable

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
