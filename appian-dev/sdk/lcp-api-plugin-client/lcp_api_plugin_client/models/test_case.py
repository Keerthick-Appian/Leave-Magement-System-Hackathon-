from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.test_case_assertion_type import TestCaseAssertionType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.test_case_inputs_item import TestCaseInputsItem


T = TypeVar("T", bound="TestCase")


@_attrs_define
class TestCase:
    """A test case for an expression rule or interface

    Attributes:
        uuid (str): Unique identifier for the test case
        name (str): Test case name, unique within the parent object, or an empty string for a case with no name. Empty
            is common rather than exceptional: an interface's test tab stores the values a designer types into the rule-
            input panel as a nameless case, and across nine real applications 367 of 3321 cases had no name — in 365 of
            those it was the object's only case. A nameless case is therefore identified by its POSITION in this list, which
            is stable across a write, and not by name.
        description (str | Unset): Optional description of the test case
        is_default (bool | Unset): Whether this is the default test case. More than one case in a list can report true,
            because the write routes do not keep the flag unique — see isDefault on CreateTestCaseRequest. Default: False.
        inputs (list[TestCaseInputsItem] | Unset): List of test case input values
        assertion_type (TestCaseAssertionType | Unset): Assertion mode for expression rule test cases. Ignored for
            interfaces. NO_ERRORS passes if there is no evaluation error; EXPECTED_OUTPUT passes if the output matches
            expectedOutput; RESULT_ASSERTIONS passes if every resultAssertion returns true. Defaults to NO_ERRORS if not
            specified. Absent if the test case has no assertion mode.
        expected_output (str | Unset): An Appian SAIL expression. Validated on create/update via two-pass validation
            (parse + eval). Invalid expressions are rejected with HTTP 400.
        expected_output_type (str | Unset): The type the expected output is asserted against. "Any Type" for every test
            case created through this API: the expected output is stored as an expression, and its own evaluated type is
            what gets asserted. A scalar or list type here means the test case was authored in the designer; the type
            "Expression" means it was written by an older version of this API and the designer cannot edit it — PUT it back
            with expectedOutputType omitted to repair it.
        result_assertion (str | Unset): An Appian SAIL expression. Validated on create/update via two-pass validation
            (parse + eval). Invalid expressions are rejected with HTTP 400.
    """

    uuid: str
    name: str
    description: str | Unset = UNSET
    is_default: bool | Unset = False
    inputs: list[TestCaseInputsItem] | Unset = UNSET
    assertion_type: TestCaseAssertionType | Unset = UNSET
    expected_output: str | Unset = UNSET
    expected_output_type: str | Unset = UNSET
    result_assertion: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = self.uuid

        name = self.name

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

        expected_output = self.expected_output

        expected_output_type = self.expected_output_type

        result_assertion = self.result_assertion

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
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
        from ..models.test_case_inputs_item import TestCaseInputsItem  # noqa: PLC0415

        d = dict(src_dict)
        uuid = d.pop("uuid")

        name = d.pop("name")

        description = d.pop("description", UNSET)

        is_default = d.pop("isDefault", UNSET)

        _inputs = d.pop("inputs", UNSET)
        inputs: list[TestCaseInputsItem] | Unset = UNSET
        if _inputs is not UNSET:
            inputs = []
            for inputs_item_data in _inputs:
                inputs_item = TestCaseInputsItem.from_dict(inputs_item_data)

                inputs.append(inputs_item)

        _assertion_type = d.pop("assertionType", UNSET)
        assertion_type: TestCaseAssertionType | Unset
        if isinstance(_assertion_type, Unset):
            assertion_type = UNSET
        else:
            assertion_type = TestCaseAssertionType(_assertion_type)

        expected_output = d.pop("expectedOutput", UNSET)

        expected_output_type = d.pop("expectedOutputType", UNSET)

        result_assertion = d.pop("resultAssertion", UNSET)

        test_case = cls(
            uuid=uuid,
            name=name,
            description=description,
            is_default=is_default,
            inputs=inputs,
            assertion_type=assertion_type,
            expected_output=expected_output,
            expected_output_type=expected_output_type,
            result_assertion=result_assertion,
        )

        test_case.additional_properties = d
        return test_case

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
