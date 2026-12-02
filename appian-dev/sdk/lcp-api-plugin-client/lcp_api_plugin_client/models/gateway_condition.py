from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="GatewayCondition")


@_attrs_define
class GatewayCondition:
    """A single condition rule in a gateway Decision tab.

    Attributes:
        expression (str): An Appian SAIL expression. Validated on create/update via two-pass validation (parse + eval).
            Invalid expressions are rejected with HTTP 400.
        target_node_id (int): Target node ID if condition is true. Example: 3.
        label (str | Unset): Optional flow label. Example: High value.
    """

    expression: str
    target_node_id: int
    label: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        expression = self.expression

        target_node_id = self.target_node_id

        label = self.label

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "expression": expression,
                "targetNodeId": target_node_id,
            }
        )
        if label is not UNSET:
            field_dict["label"] = label

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        expression = d.pop("expression")

        target_node_id = d.pop("targetNodeId")

        label = d.pop("label", UNSET)

        gateway_condition = cls(
            expression=expression,
            target_node_id=target_node_id,
            label=label,
        )

        return gateway_condition
