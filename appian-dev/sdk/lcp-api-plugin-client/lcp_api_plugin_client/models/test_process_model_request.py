from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.test_process_model_request_input_expressions_type_0 import (
        TestProcessModelRequestInputExpressionsType0,
    )
    from ..models.test_process_model_request_inputs_type_0 import TestProcessModelRequestInputsType0


T = TypeVar("T", bound="TestProcessModelRequest")


@_attrs_define
class TestProcessModelRequest:
    """Request body for testing a process model.

    Attributes:
        inputs (None | TestProcessModelRequestInputsType0 | Unset): Process parameter values to pass on start, keyed by
            parameter name. These are
            literal values, not SAIL expressions.

            Temporal formats: DATE `yyyy-MM-dd`, DATETIME `yyyy-MM-dd HH:mm:ss` (the ISO
            "T" separator is not accepted), TIME `HH:mm:ss`.
        input_expressions (None | TestProcessModelRequestInputExpressionsType0 | Unset): Process parameters spelled as
            Appian expressions rather than as JSON values, keyed
            by parameter name. Use this for a value whose type JSON cannot carry.

            A JSON value carries no type, so the type has to arrive from somewhere else, and
            there are only three places it can come from: a top-level parameter takes it from
            its own declaration; a field inside a record row takes it from the record cast the
            endpoint wraps around the map; an entry inside a **Map** takes it from nobody, and
            is flattened. A Map parameter given `{"to": "a@b.c"}` reaches the process with that
            entry as Text (3), and no JSON spelling makes it an Email Address (34) — so send
            `{"inputExpressions": {"m": "a!map(to: toemailaddress(\\"a@b.c\\"))"}}` instead.

            Each expression is evaluated once, server-side, in the caller's own service
            context, and the result is bound to the parameter. A top-level parameter is still
            cast into its declared type by the parameter binder afterwards, so naming the type
            twice is harmless.

            Send each parameter in exactly one of `inputs` and `inputExpressions`. A parameter
            given in both, an entry that is not a non-empty string, or an `inputExpressions`
            that is not an object is refused with 400 naming the parameter — to send a null,
            use `inputs`, where a null arrives as the typed null of the declaration.
             Example: {'recipients': 'a!map(to: toemailaddress("a@b.c"), cc: toemailaddress("d@e.f"))', 'requestedOn':
            'fn!date(2026, 3, 20)'}.
        timeout_seconds (int | None | Unset): Maximum time to wait for the process to complete. Default 30, max 60.
            Default: 30.
        max_response_size_bytes (int | None | Unset): Maximum response size to return. Default 5120 (5KB), max 1048576
            (1MB). Default: 5120.
    """

    inputs: None | TestProcessModelRequestInputsType0 | Unset = UNSET
    input_expressions: None | TestProcessModelRequestInputExpressionsType0 | Unset = UNSET
    timeout_seconds: int | None | Unset = 30
    max_response_size_bytes: int | None | Unset = 5120

    def to_dict(self) -> dict[str, Any]:
        from ..models.test_process_model_request_input_expressions_type_0 import (
            TestProcessModelRequestInputExpressionsType0,  # noqa: PLC0415
        )
        from ..models.test_process_model_request_inputs_type_0 import TestProcessModelRequestInputsType0  # noqa: PLC0415

        inputs: dict[str, Any] | None | Unset
        if isinstance(self.inputs, Unset):
            inputs = UNSET
        elif isinstance(self.inputs, TestProcessModelRequestInputsType0):
            inputs = self.inputs.to_dict()
        else:
            inputs = self.inputs

        input_expressions: dict[str, Any] | None | Unset
        if isinstance(self.input_expressions, Unset):
            input_expressions = UNSET
        elif isinstance(self.input_expressions, TestProcessModelRequestInputExpressionsType0):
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
        from ..models.test_process_model_request_input_expressions_type_0 import (
            TestProcessModelRequestInputExpressionsType0,  # noqa: PLC0415
        )
        from ..models.test_process_model_request_inputs_type_0 import TestProcessModelRequestInputsType0  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_inputs(data: object) -> None | TestProcessModelRequestInputsType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                inputs_type_0 = TestProcessModelRequestInputsType0.from_dict(data)

                return inputs_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TestProcessModelRequestInputsType0 | Unset, data)

        inputs = _parse_inputs(d.pop("inputs", UNSET))

        def _parse_input_expressions(data: object) -> None | TestProcessModelRequestInputExpressionsType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                input_expressions_type_0 = TestProcessModelRequestInputExpressionsType0.from_dict(data)

                return input_expressions_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TestProcessModelRequestInputExpressionsType0 | Unset, data)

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

        test_process_model_request = cls(
            inputs=inputs,
            input_expressions=input_expressions,
            timeout_seconds=timeout_seconds,
            max_response_size_bytes=max_response_size_bytes,
        )

        return test_process_model_request
