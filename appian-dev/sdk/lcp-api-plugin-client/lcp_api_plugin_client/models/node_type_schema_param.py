from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="NodeTypeSchemaParam")


@_attrs_define
class NodeTypeSchemaParam:
    """A parameter in a node type schema.

    Attributes:
        name (str | Unset):
        type_ (str | Unset):
        required (bool | Unset):
        multiple (bool | Unset):
        description (str | Unset):
        local_id (str | Unset): The parameter's localId, present only where it differs from name. A node's input or
            output is matched by either, so a name check against this schema accepts both.
        needs_value (bool | Unset): On every input: whether a write that leaves it out, or gives it neither a value nor
            an expression, is refused. Narrower than required, which a schema default or a hidden input also meets — except
            on a type that only runs unattended, where a non-nullable input is refused empty whatever required and hidden
            say. Absent from a plugin that predates the field.
        nullable (bool | Unset): On an input whose schema states it: whether an unattended node may leave it with
            neither a value nor an expression. The platform refuses a non-nullable one there ("Non-nullable input ACP(s) for
            unattended node(s) must not be null"), except on a Write Records node. needsValue already holds it for a type
            that only runs unattended; for a type that can run either way it is the node's attended flag that decides.
    """

    name: str | Unset = UNSET
    type_: str | Unset = UNSET
    required: bool | Unset = UNSET
    multiple: bool | Unset = UNSET
    description: str | Unset = UNSET
    local_id: str | Unset = UNSET
    needs_value: bool | Unset = UNSET
    nullable: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        type_ = self.type_

        required = self.required

        multiple = self.multiple

        description = self.description

        local_id = self.local_id

        needs_value = self.needs_value

        nullable = self.nullable

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if type_ is not UNSET:
            field_dict["type"] = type_
        if required is not UNSET:
            field_dict["required"] = required
        if multiple is not UNSET:
            field_dict["multiple"] = multiple
        if description is not UNSET:
            field_dict["description"] = description
        if local_id is not UNSET:
            field_dict["localId"] = local_id
        if needs_value is not UNSET:
            field_dict["needsValue"] = needs_value
        if nullable is not UNSET:
            field_dict["nullable"] = nullable

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        type_ = d.pop("type", UNSET)

        required = d.pop("required", UNSET)

        multiple = d.pop("multiple", UNSET)

        description = d.pop("description", UNSET)

        local_id = d.pop("localId", UNSET)

        needs_value = d.pop("needsValue", UNSET)

        nullable = d.pop("nullable", UNSET)

        node_type_schema_param = cls(
            name=name,
            type_=type_,
            required=required,
            multiple=multiple,
            description=description,
            local_id=local_id,
            needs_value=needs_value,
            nullable=nullable,
        )

        node_type_schema_param.additional_properties = d
        return node_type_schema_param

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
