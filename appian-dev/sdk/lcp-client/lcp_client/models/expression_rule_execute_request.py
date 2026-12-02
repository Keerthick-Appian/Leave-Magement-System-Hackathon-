from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.expression_rule_execute_request_inputs_type_0 import ExpressionRuleExecuteRequestInputsType0


T = TypeVar("T", bound="ExpressionRuleExecuteRequest")


@_attrs_define
class ExpressionRuleExecuteRequest:
    """
    Attributes:
        inputs (ExpressionRuleExecuteRequestInputsType0 | None | Unset): Map of input name to LcpTypedValueJson string.
            Each value is a JSON string in the #t/#v/#s LcpTypedValue format. Null or empty if the rule has no inputs.
    """

    inputs: ExpressionRuleExecuteRequestInputsType0 | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.expression_rule_execute_request_inputs_type_0 import ExpressionRuleExecuteRequestInputsType0  # noqa: PLC0415

        inputs: dict[str, Any] | None | Unset
        if isinstance(self.inputs, Unset):
            inputs = UNSET
        elif isinstance(self.inputs, ExpressionRuleExecuteRequestInputsType0):
            inputs = self.inputs.to_dict()
        else:
            inputs = self.inputs

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if inputs is not UNSET:
            field_dict["inputs"] = inputs

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.expression_rule_execute_request_inputs_type_0 import ExpressionRuleExecuteRequestInputsType0  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_inputs(data: object) -> ExpressionRuleExecuteRequestInputsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                inputs_type_0 = ExpressionRuleExecuteRequestInputsType0.from_dict(data)

                return inputs_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ExpressionRuleExecuteRequestInputsType0 | None | Unset, data)

        inputs = _parse_inputs(d.pop("inputs", UNSET))

        expression_rule_execute_request = cls(
            inputs=inputs,
        )

        return expression_rule_execute_request
