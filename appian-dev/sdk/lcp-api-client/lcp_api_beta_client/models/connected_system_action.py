from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.connected_system_action_input_schema_type_0 import ConnectedSystemActionInputSchemaType0


T = TypeVar("T", bound="ConnectedSystemAction")


@_attrs_define
class ConnectedSystemAction:
    """An action exposed by a connected system (e.g., an MCP tool)

    Example:
        {'name': 'echo', 'description': 'Echoes back the input', 'inputSchema': {'type': 'object', 'properties':
            {'message': {'type': 'string', 'description': 'Message to echo'}}, 'required': ['message']}}

    Attributes:
        name (str): Action name (e.g., MCP tool name)
        description (None | str | Unset): Human-readable description of what this action does
        input_schema (ConnectedSystemActionInputSchemaType0 | None | Unset): JSON Schema describing the action's input
            parameters
    """

    name: str
    description: None | str | Unset = UNSET
    input_schema: ConnectedSystemActionInputSchemaType0 | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.connected_system_action_input_schema_type_0 import (
            ConnectedSystemActionInputSchemaType0,  # noqa: PLC0415
        )

        name = self.name

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        input_schema: dict[str, Any] | None | Unset
        if isinstance(self.input_schema, Unset):
            input_schema = UNSET
        elif isinstance(self.input_schema, ConnectedSystemActionInputSchemaType0):
            input_schema = self.input_schema.to_dict()
        else:
            input_schema = self.input_schema

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if input_schema is not UNSET:
            field_dict["inputSchema"] = input_schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.connected_system_action_input_schema_type_0 import (
            ConnectedSystemActionInputSchemaType0,  # noqa: PLC0415
        )

        d = dict(src_dict)
        name = d.pop("name")

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_input_schema(data: object) -> ConnectedSystemActionInputSchemaType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                input_schema_type_0 = ConnectedSystemActionInputSchemaType0.from_dict(data)

                return input_schema_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ConnectedSystemActionInputSchemaType0 | None | Unset, data)

        input_schema = _parse_input_schema(d.pop("inputSchema", UNSET))

        connected_system_action = cls(
            name=name,
            description=description,
            input_schema=input_schema,
        )

        connected_system_action.additional_properties = d
        return connected_system_action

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
