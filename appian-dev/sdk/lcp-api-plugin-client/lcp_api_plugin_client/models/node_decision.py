from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.gateway_condition import GatewayCondition


T = TypeVar("T", bound="NodeDecision")


@_attrs_define
class NodeDecision:
    """Decision tab configuration for gateway nodes (XOR, OR).

    Attributes:
        conditions (list[GatewayCondition] | Unset): Ordered list of condition rules evaluated top-to-bottom.
        default_path (int | Unset): Target node ID for the default branch (taken when no condition matches). Example: 4.
    """

    conditions: list[GatewayCondition] | Unset = UNSET
    default_path: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        conditions: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.conditions, Unset):
            conditions = []
            for conditions_item_data in self.conditions:
                conditions_item = conditions_item_data.to_dict()
                conditions.append(conditions_item)

        default_path = self.default_path

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if conditions is not UNSET:
            field_dict["conditions"] = conditions
        if default_path is not UNSET:
            field_dict["defaultPath"] = default_path

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.gateway_condition import GatewayCondition  # noqa: PLC0415

        d = dict(src_dict)
        _conditions = d.pop("conditions", UNSET)
        conditions: list[GatewayCondition] | Unset = UNSET
        if _conditions is not UNSET:
            conditions = []
            for conditions_item_data in _conditions:
                conditions_item = GatewayCondition.from_dict(conditions_item_data)

                conditions.append(conditions_item)

        default_path = d.pop("defaultPath", UNSET)

        node_decision = cls(
            conditions=conditions,
            default_path=default_path,
        )

        return node_decision
