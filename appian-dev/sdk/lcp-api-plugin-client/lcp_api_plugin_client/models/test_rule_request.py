from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.test_rule_request_input_expressions_type_0 import TestRuleRequestInputExpressionsType0
    from ..models.test_rule_request_inputs_type_0 import TestRuleRequestInputsType0


T = TypeVar("T", bound="TestRuleRequest")


@_attrs_define
class TestRuleRequest:
    """Request body for testing a rule-type design object (expression rule, integration, or decision).

    Attributes:
        inputs (None | TestRuleRequestInputsType0 | Unset): Input values to pass to the rule, keyed by input name. These
            are literal
            values, not SAIL expressions — text is sent as plain text (`abc`, not `"abc"`).

            Temporal formats: DATE `yyyy-MM-dd`, DATETIME `yyyy-MM-dd HH:mm:ss` (the ISO
            "T" separator is not accepted), TIME `HH:mm:ss`.
        input_expressions (None | TestRuleRequestInputExpressionsType0 | Unset): Inputs spelled as Appian expressions
            rather than as JSON values, keyed by input
            name. Use this for a value whose type JSON cannot carry.

            A JSON value carries no type, so the type has to arrive from somewhere else, and
            there are only three places it can come from: a top-level input takes it from the
            input's own declaration; a field inside a record row takes it from the record cast
            the endpoint wraps around the map; an entry inside a **Map** takes it from nobody,
            and is flattened. `{"to": "a@b.c"}` becomes Text (3) with no JSON spelling that
            would make it an Email Address (34) — so send
            `{"inputExpressions": {"m": "a!map(to: toemailaddress(\\"a@b.c\\"))"}}` instead.

            Each expression is evaluated once, server-side, in the caller's own service
            context, and the result is passed to the input. A top-level input is still cast
            into its declared type afterwards, so naming the type twice is harmless.

            Send each input in exactly one of `inputs` and `inputExpressions`. An input given
            in both, an entry that is not a non-empty string, or an `inputExpressions` that is
            not an object is refused with 400 naming the input — to send a null, use `inputs`,
            where a null arrives as the typed null of the input's own declaration.
             Example: {'recipients': 'a!map(to: toemailaddress("a@b.c"), cc: toemailaddress("d@e.f"))', 'attachment':
            'todocument(2331)'}.
        timeout_seconds (int | None | Unset): Maximum time to wait for execution. Default 5, max 60. Default: 5.
        max_response_size_bytes (int | None | Unset): Maximum response size to return. Default 5120 (5KB), max 1048576
            (1MB). Truncated at byte boundary if exceeded. Default: 5120.
    """

    inputs: None | TestRuleRequestInputsType0 | Unset = UNSET
    input_expressions: None | TestRuleRequestInputExpressionsType0 | Unset = UNSET
    timeout_seconds: int | None | Unset = 5
    max_response_size_bytes: int | None | Unset = 5120

    def to_dict(self) -> dict[str, Any]:
        from ..models.test_rule_request_input_expressions_type_0 import TestRuleRequestInputExpressionsType0  # noqa: PLC0415
        from ..models.test_rule_request_inputs_type_0 import TestRuleRequestInputsType0  # noqa: PLC0415

        inputs: dict[str, Any] | None | Unset
        if isinstance(self.inputs, Unset):
            inputs = UNSET
        elif isinstance(self.inputs, TestRuleRequestInputsType0):
            inputs = self.inputs.to_dict()
        else:
            inputs = self.inputs

        input_expressions: dict[str, Any] | None | Unset
        if isinstance(self.input_expressions, Unset):
            input_expressions = UNSET
        elif isinstance(self.input_expressions, TestRuleRequestInputExpressionsType0):
            input_expressions = self.input_expressions.to_dict()
        else:
            input_expressions = self.input_expressions

        timeout_seconds: int | None | Unset
        if isinstance(self.timeout_seconds, Unset):
            timeout_seconds = UNSET
        else:
            timeout_seconds = self.timeout_seconds

        max_response_size_bytes: int | None | Unset
        if isinstance(self.max_response_size_bytes, Unset):
            max_response_size_bytes = UNSET
        else:
            max_response_size_bytes = self.max_response_size_bytes

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if inputs is not UNSET:
            field_dict["inputs"] = inputs
        if input_expressions is not UNSET:
            field_dict["inputExpressions"] = input_expressions
        if timeout_seconds is not UNSET:
            field_dict["timeoutSeconds"] = timeout_seconds
        if max_response_size_bytes is not UNSET:
            field_dict["maxResponseSizeBytes"] = max_response_size_bytes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.test_rule_request_input_expressions_type_0 import TestRuleRequestInputExpressionsType0  # noqa: PLC0415
        from ..models.test_rule_request_inputs_type_0 import TestRuleRequestInputsType0  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_inputs(data: object) -> None | TestRuleRequestInputsType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                inputs_type_0 = TestRuleRequestInputsType0.from_dict(data)

                return inputs_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TestRuleRequestInputsType0 | Unset, data)

        inputs = _parse_inputs(d.pop("inputs", UNSET))

        def _parse_input_expressions(data: object) -> None | TestRuleRequestInputExpressionsType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                input_expressions_type_0 = TestRuleRequestInputExpressionsType0.from_dict(data)

                return input_expressions_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TestRuleRequestInputExpressionsType0 | Unset, data)

        input_expressions = _parse_input_expressions(d.pop("inputExpressions", UNSET))

        def _parse_timeout_seconds(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        timeout_seconds = _parse_timeout_seconds(d.pop("timeoutSeconds", UNSET))

        def _parse_max_response_size_bytes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_response_size_bytes = _parse_max_response_size_bytes(d.pop("maxResponseSizeBytes", UNSET))

        test_rule_request = cls(
            inputs=inputs,
            input_expressions=input_expressions,
            timeout_seconds=timeout_seconds,
            max_response_size_bytes=max_response_size_bytes,
        )

        return test_rule_request
