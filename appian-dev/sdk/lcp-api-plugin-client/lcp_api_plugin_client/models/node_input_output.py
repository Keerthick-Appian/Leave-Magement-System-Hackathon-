from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="NodeInputOutput")


@_attrs_define
class NodeInputOutput:
    """An input or output parameter on an activity node. For customOutputs, only expression and saveInto are used (name and
    type are absent).

        Attributes:
            name (str | Unset): Parameter identifier (absent for customOutputs)
            type_ (str | Unset): Type of a custom input only. An input the node type declares has a fixed type that cannot
                be changed, so declaring a different one is refused with a 400 rather than ignored — omit it, or send the type
                the node-type schema reports. Either a primitive name (TEXT, BOOLEAN, INTEGER, DECIMAL, DATE, DATETIME) or, for
                a record type, the typeReference from GET /record-types/{uuid} used verbatim:
                "{urn:com:appian:recordtype:datatype}<record-type-uuid>" — nothing before the brace and no record type name
                after the UUID. "recordType!{uuid}Name" is an expression reference to a record type, not a type name, and is not
                accepted.
            required (bool | Unset): Whether the input must be provided
            expression (str | Unset): An Appian SAIL expression. Validated on create/update via two-pass validation (parse +
                eval). Invalid expressions are rejected with HTTP 400.
            value (Any | Unset): Literal value — UUID for reference types (auto-translated)
            save_into (str | Unset): Process variable to save into (e.g., "pv!result")
    """

    name: str | Unset = UNSET
    type_: str | Unset = UNSET
    required: bool | Unset = UNSET
    expression: str | Unset = UNSET
    value: Any | Unset = UNSET
    save_into: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        type_ = self.type_

        required = self.required

        expression = self.expression

        value = self.value

        save_into = self.save_into

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if type_ is not UNSET:
            field_dict["type"] = type_
        if required is not UNSET:
            field_dict["required"] = required
        if expression is not UNSET:
            field_dict["expression"] = expression
        if value is not UNSET:
            field_dict["value"] = value
        if save_into is not UNSET:
            field_dict["saveInto"] = save_into

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        type_ = d.pop("type", UNSET)

        required = d.pop("required", UNSET)

        expression = d.pop("expression", UNSET)

        value = d.pop("value", UNSET)

        save_into = d.pop("saveInto", UNSET)

        node_input_output = cls(
            name=name,
            type_=type_,
            required=required,
            expression=expression,
            value=value,
            save_into=save_into,
        )

        return node_input_output
