from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="UpdateExpressionRuleRequestValidationInputsItem")


@_attrs_define
class UpdateExpressionRuleRequestValidationInputsItem:
    """
    Attributes:
        name (str): Input parameter name (must match an input in the 'inputs' array) Example: basePrice.
        value (str): SAIL expression representing the value. It is evaluated, not treated as a literal, so text values
            need embedded quotes ('"abc"'). Example: 100.50.
    """

    name: str
    value: str

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        value = self.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "value": value,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        value = d.pop("value")

        update_expression_rule_request_validation_inputs_item = cls(
            name=name,
            value=value,
        )

        return update_expression_rule_request_validation_inputs_item
