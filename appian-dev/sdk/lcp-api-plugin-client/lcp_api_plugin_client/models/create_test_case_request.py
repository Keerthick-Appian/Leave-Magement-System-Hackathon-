from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.create_test_case_request_assertion_type import CreateTestCaseRequestAssertionType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.create_test_case_request_inputs_item import CreateTestCaseRequestInputsItem


T = TypeVar("T", bound="CreateTestCaseRequest")


@_attrs_define
class CreateTestCaseRequest:
    """Request body for creating or updating a test case

    Attributes:
        name (str): Test case name, or an empty string to write a case with NO name — the shape an interface's test tab
            stores, and the only shape 367 of 3321 cases across nine real applications have. Required, but empty is a legal
            value: sending "" states that the case has no name, whereas omitting the field is refused (400), because a
            caller that forgot the name would get a case it could not address again. A non-empty name must be unique on the
            object (409 otherwise); an empty one is not an identity, cannot collide, and so any number of nameless cases may
            coexist. When more than one does, the response identifies the case written by its position in the list, since
            nothing else can tell two nameless cases apart.
        description (None | str | Unset): Optional description of the test case
        is_default (bool | Unset): Whether this is the default test case. CAUTION: these routes set the flag without
            clearing it on the case that had it, so asking for it here can leave the object with two default cases — a state
            the designer's own UI cannot express. Measured against plugin 26.6.85, on both routes: a PUT setting it on a
            second case left both reporting true, and a POST asking for it while another case held it left two defaults as
            well. Neither response said anything about it. Set it only when no other case has it (for example after deleting
            the default, which promotes nobody), or move it through the parent object's PUT, whose path does keep the flag
            unique. Writing it back to false on the case that should not have it restores a single default. Default: False.
        inputs (list[CreateTestCaseRequestInputsItem] | Unset): List of test case input values
        assertion_type (CreateTestCaseRequestAssertionType | Unset): Assertion mode for expression rule test cases.
            Ignored for interfaces. NO_ERRORS: passes if no evaluation error. EXPECTED_OUTPUT: passes if output matches
            expectedOutput. RESULT_ASSERTIONS: passes if all resultAssertions return true. Defaults to NO_ERRORS if not
            specified.
        expected_output (None | str | Unset): SAIL expression for the expected output value — 42, or a text value
            written with its own quotes. Required when assertionType is EXPECTED_OUTPUT. Evaluated with no bindings, so it
            must be self-contained: no ri! or test! references. Its evaluated type is asserted as well as its value, so
            spell the type you want in the expression — todecimal(1) rather than 1 for a rule returning a Decimal.
        expected_output_type (None | str | Unset): Optional, and only ever "Any Type" (what an omitted value stores).
            The expected output is stored as an expression, and Appian pairs an expression only with Any Type, so a scalar
            type ("Text", "Boolean", "Number (Integer)", ...) is refused with 400: stored, it would leave the test case
            showing its expected output as read-only text rather than in the designer's expression editor. Spell the type in
            expectedOutput instead.
        result_assertion (None | str | Unset): SAIL expression returning true or false, with the rule output bound as
            test!output — e.g. "test!output = 42". Required when assertionType is RESULT_ASSERTIONS. "result" and
            "fv!result" are not bindings. Keep to test!output: the designer also binds rule inputs as ri!<name>, but running
            a test case through this API does not.
    """

    name: str
    description: None | str | Unset = UNSET
    is_default: bool | Unset = False
    inputs: list[CreateTestCaseRequestInputsItem] | Unset = UNSET
    assertion_type: CreateTestCaseRequestAssertionType | Unset = UNSET
    expected_output: None | str | Unset = UNSET
    expected_output_type: None | str | Unset = UNSET
    result_assertion: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        is_default = self.is_default

        inputs: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.inputs, Unset):
            inputs = []
            for inputs_item_data in self.inputs:
                inputs_item = inputs_item_data.to_dict()
                inputs.append(inputs_item)

        assertion_type: str | Unset = UNSET
        if not isinstance(self.assertion_type, Unset):
            assertion_type = self.assertion_type.value

        expected_output: None | str | Unset
        if isinstance(self.expected_output, Unset):
            expected_output = UNSET
        else:
            expected_output = self.expected_output

        expected_output_type: None | str | Unset
        if isinstance(self.expected_output_type, Unset):
            expected_output_type = UNSET
        else:
            expected_output_type = self.expected_output_type

        result_assertion: None | str | Unset
        if isinstance(self.result_assertion, Unset):
            result_assertion = UNSET
        else:
            result_assertion = self.result_assertion

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if is_default is not UNSET:
            field_dict["isDefault"] = is_default
        if inputs is not UNSET:
            field_dict["inputs"] = inputs
        if assertion_type is not UNSET:
            field_dict["assertionType"] = assertion_type
        if expected_output is not UNSET:
            field_dict["expectedOutput"] = expected_output
        if expected_output_type is not UNSET:
            field_dict["expectedOutputType"] = expected_output_type
        if result_assertion is not UNSET:
            field_dict["resultAssertion"] = result_assertion

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_test_case_request_inputs_item import CreateTestCaseRequestInputsItem  # noqa: PLC0415

        d = dict(src_dict)
        name = d.pop("name")

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        is_default = d.pop("isDefault", UNSET)

        _inputs = d.pop("inputs", UNSET)
        inputs: list[CreateTestCaseRequestInputsItem] | Unset = UNSET
        if _inputs is not UNSET:
            inputs = []
            for inputs_item_data in _inputs:
                inputs_item = CreateTestCaseRequestInputsItem.from_dict(inputs_item_data)

                inputs.append(inputs_item)

        _assertion_type = d.pop("assertionType", UNSET)
        assertion_type: CreateTestCaseRequestAssertionType | Unset
        if isinstance(_assertion_type, Unset):
            assertion_type = UNSET
        else:
            assertion_type = CreateTestCaseRequestAssertionType(_assertion_type)

        def _parse_expected_output(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        expected_output = _parse_expected_output(d.pop("expectedOutput", UNSET))

        def _parse_expected_output_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        expected_output_type = _parse_expected_output_type(d.pop("expectedOutputType", UNSET))

        def _parse_result_assertion(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        result_assertion = _parse_result_assertion(d.pop("resultAssertion", UNSET))

        create_test_case_request = cls(
            name=name,
            description=description,
            is_default=is_default,
            inputs=inputs,
            assertion_type=assertion_type,
            expected_output=expected_output,
            expected_output_type=expected_output_type,
            result_assertion=result_assertion,
        )

        return create_test_case_request
