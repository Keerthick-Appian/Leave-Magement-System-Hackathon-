from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.agent_parameter_definition_variable_type import AgentParameterDefinitionVariableType
from ..types import UNSET, Unset

T = TypeVar("T", bound="AgentParameterDefinition")


@_attrs_define
class AgentParameterDefinition:
    """
    Attributes:
        id (UUID): Unique identifier for the variable Example: 550e8400-e29b-41d4-a716-446655440000.
        name (str): Variable name Example: inputText.
        variable_type (AgentParameterDefinitionVariableType): Whether this is an input or output variable Example:
            USER_CONFIGURED_INPUT.
        required (bool): Whether the variable is required or optional Example: True.
        type_ (str): Type QName like {http://www.appian.com/ae/types/2009}Text,
            {http://www.appian.com/ae/types/2009}Integer, or {http://www.appian.com/ae/types/2009}Boolean Example:
            {http://www.appian.com/ae/types/2009}Text.
        description (None | str | Unset): Variable description Example: The input text to process.
    """

    id: UUID
    name: str
    variable_type: AgentParameterDefinitionVariableType
    required: bool
    type_: str
    description: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name = self.name

        variable_type = self.variable_type.value

        required = self.required

        type_ = self.type_

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "variableType": variable_type,
                "required": required,
                "type": type_,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

        variable_type = AgentParameterDefinitionVariableType(d.pop("variableType"))

        required = d.pop("required")

        type_ = d.pop("type")

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        agent_parameter_definition = cls(
            id=id,
            name=name,
            variable_type=variable_type,
            required=required,
            type_=type_,
            description=description,
        )

        agent_parameter_definition.additional_properties = d
        return agent_parameter_definition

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
