from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.expression_rule_execute_request_inputs import ExpressionRuleExecuteRequestInputs


T = TypeVar("T", bound="ExpressionRuleExecuteRequest")


@_attrs_define
class ExpressionRuleExecuteRequest:
    """
    Attributes:
        inputs (ExpressionRuleExecuteRequestInputs | Unset): Map of input name to LcpTypedValueJson string. Each value
            is a JSON string in the #t/#v/#s LcpTypedValue format.
    """

    inputs: ExpressionRuleExecuteRequestInputs | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        inputs: dict[str, Any] | Unset = UNSET
        if not isinstance(self.inputs, Unset):
            inputs = self.inputs.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if inputs is not UNSET:
            field_dict["inputs"] = inputs

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.expression_rule_execute_request_inputs import ExpressionRuleExecuteRequestInputs  # noqa: PLC0415

        d = dict(src_dict)
        _inputs = d.pop("inputs", UNSET)
        inputs: ExpressionRuleExecuteRequestInputs | Unset
        if isinstance(_inputs, Unset):
            inputs = UNSET
        else:
            inputs = ExpressionRuleExecuteRequestInputs.from_dict(_inputs)

        expression_rule_execute_request = cls(
            inputs=inputs,
        )

        return expression_rule_execute_request
