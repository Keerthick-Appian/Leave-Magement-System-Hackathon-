from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.rule_input_definition import RuleInputDefinition


T = TypeVar("T", bound="CreateInterfaceRequest")


@_attrs_define
class CreateInterfaceRequest:
    """Schema for creating a new interface (omits server-managed appianId field)

    Attributes:
        name (str): Name of the interface. Must contain at least one non-numeric character.
            Cannot contain special characters or whitespace.
             Example: CustomerDetails.
        parent_folder_uuid (str): The parent rule folder appian-specific uuid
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

    name: str
    parent_folder_uuid: str
    description: None | str | Unset = UNSET
    expression: None | str | Unset = UNSET
    inputs: list[RuleInputDefinition] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        parent_folder_uuid = self.parent_folder_uuid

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

        field_dict.update(
            {
                "name": name,
                "parentFolderUuid": parent_folder_uuid,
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
        name = d.pop("name")

        parent_folder_uuid = d.pop("parentFolderUuid")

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

        create_interface_request = cls(
            name=name,
            parent_folder_uuid=parent_folder_uuid,
            description=description,
            expression=expression,
            inputs=inputs,
        )

        return create_interface_request
