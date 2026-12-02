from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.rule_input_definition import RuleInputDefinition


T = TypeVar("T", bound="InterfaceDesignObject")


@_attrs_define
class InterfaceDesignObject:
    """An Interface is a SAIL expression that defines a user interface component.
    Interfaces can accept input parameters and render interactive UI elements.

        Attributes:
            appian_id (str): Appian-specific identifier for the interface. This is not a standard UUIDv4
                and should not be parsed with standard UUID libraries. Use this identifier
                for all API operations referencing this interface.
            name (str): Name of the interface Example: Customer Details.
            description (None | str | Unset): Description of what this interface does
            expression (None | str | Unset): The SAIL expression that renders this interface Example: a!localVariables(
                  local!data: {},
                  {
                    a!textField(
                      label: "Customer Name",
                      value: local!data.name
                    )
                  }
                )
                .
            inputs (list[RuleInputDefinition] | None | Unset): Input parameters for the interface
    """

    appian_id: str
    name: str
    description: None | str | Unset = UNSET
    expression: None | str | Unset = UNSET
    inputs: list[RuleInputDefinition] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        appian_id = self.appian_id

        name = self.name

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        expression: None | str | Unset
        if isinstance(self.expression, Unset):
            expression = UNSET
        else:
            expression = self.expression

        inputs: list[dict[str, Any]] | None | Unset
        if isinstance(self.inputs, Unset):
            inputs = UNSET
        elif isinstance(self.inputs, list):
            inputs = []
            for inputs_type_0_item_data in self.inputs:
                inputs_type_0_item = inputs_type_0_item_data.to_dict()
                inputs.append(inputs_type_0_item)

        else:
            inputs = self.inputs

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "appianId": appian_id,
                "name": name,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if expression is not UNSET:
            field_dict["expression"] = expression
        if inputs is not UNSET:
            field_dict["inputs"] = inputs

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.rule_input_definition import RuleInputDefinition  # noqa: PLC0415

        d = dict(src_dict)
        appian_id = d.pop("appianId")

        name = d.pop("name")

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_expression(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        expression = _parse_expression(d.pop("expression", UNSET))

        def _parse_inputs(data: object) -> list[RuleInputDefinition] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                inputs_type_0 = []
                _inputs_type_0 = data
                for inputs_type_0_item_data in _inputs_type_0:
                    inputs_type_0_item = RuleInputDefinition.from_dict(inputs_type_0_item_data)

                    inputs_type_0.append(inputs_type_0_item)

                return inputs_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[RuleInputDefinition] | None | Unset, data)

        inputs = _parse_inputs(d.pop("inputs", UNSET))

        interface_design_object = cls(
            appian_id=appian_id,
            name=name,
            description=description,
            expression=expression,
            inputs=inputs,
        )

        interface_design_object.additional_properties = d
        return interface_design_object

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
