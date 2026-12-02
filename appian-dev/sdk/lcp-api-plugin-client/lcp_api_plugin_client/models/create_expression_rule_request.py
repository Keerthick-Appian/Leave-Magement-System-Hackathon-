from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.create_expression_rule_request_test_inputs_item import CreateExpressionRuleRequestTestInputsItem
    from ..models.create_expression_rule_request_validation_inputs_item import (
        CreateExpressionRuleRequestValidationInputsItem,
    )
    from ..models.typed_input import TypedInput


T = TypeVar("T", bound="CreateExpressionRuleRequest")


@_attrs_define
class CreateExpressionRuleRequest:
    """Request body for creating a new expression rule.

    Either `parentFolderUuid` or `appUuid` must be provided to determine where the expression rule will be created.

        Attributes:
            name (str): Expression rule name (required), at most 500 characters. A rule name is not all digits and has no
                spaces and no ASCII punctuation other than `_`; letters outside ASCII are allowed. Example: calculateTotal.
            description (str | Unset): Expression rule description (optional), at most 12000 characters. Example: Calculates
                order total with tax.
            parent_folder_uuid (str | Unset): UUID of the parent Rules and Constants folder where the expression rule will
                be created (optional).
                If provided, this takes precedence over `appUuid` for folder selection.
                 Example: _a-0000e0b2-7f2c-8000-cd82-011c48011c48_24303.
            app_uuid (str | Unset): Application UUID (optional). When provided:
                - The expression rule is added to the application and is given the same security role map
                - If `parentFolderUuid` is not provided, the tool automatically selects an appropriate Rules and Constants
                folder from the application (prefers folders named "<prefix> Rules and Constants")

                Either `parentFolderUuid` or `appUuid` must be provided.
                 Example: 2723d382-da1c-4a19-af4f-86498eb7b6eb.
            expression (str | Unset): An Appian SAIL expression. Validated on create/update via two-pass validation (parse +
                eval). Invalid expressions are rejected with HTTP 400.
            inputs (list[TypedInput] | Unset): Input parameter definitions (optional). Omit the field, or send null, to
                create the
                rule with no inputs.

                Each entry must have a non-empty name and a type that resolves, and `multiple`, if
                present, must be a JSON boolean rather than a truthy string or number. An entry that
                does not is refused with a 400 and nothing is created.
            validation_inputs (list[CreateExpressionRuleRequestValidationInputsItem] | Unset): Input values the save-time
                evaluation uses, stored nowhere. Every create and update evaluates the expression before saving and refuses the
                write if that evaluation errors; these values replace the typed nulls (on a create) or the stored test values
                (on an update) it would otherwise bind. Unlike testInputs, nothing is saved as a test case, so a caller that
                writes its own test cases through the test-case routes can supply them without creating a second copy. Sending
                both testInputs and validationInputs is refused.
            test_inputs (list[CreateExpressionRuleRequestTestInputsItem] | Unset): Test input values to use during
                validation and save as default test values.
                If not provided, validation uses null inputs (current behavior).
                Once saved, these become the default test values used on subsequent updates.
    """

    name: str
    description: str | Unset = UNSET
    parent_folder_uuid: str | Unset = UNSET
    app_uuid: str | Unset = UNSET
    expression: str | Unset = UNSET
    inputs: list[TypedInput] | Unset = UNSET
    validation_inputs: list[CreateExpressionRuleRequestValidationInputsItem] | Unset = UNSET
    test_inputs: list[CreateExpressionRuleRequestTestInputsItem] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        description = self.description

        parent_folder_uuid = self.parent_folder_uuid

        app_uuid = self.app_uuid

        expression = self.expression

        inputs: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.inputs, Unset):
            inputs = []
            for inputs_item_data in self.inputs:
                inputs_item = inputs_item_data.to_dict()
                inputs.append(inputs_item)

        validation_inputs: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.validation_inputs, Unset):
            validation_inputs = []
            for validation_inputs_item_data in self.validation_inputs:
                validation_inputs_item = validation_inputs_item_data.to_dict()
                validation_inputs.append(validation_inputs_item)

        test_inputs: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.test_inputs, Unset):
            test_inputs = []
            for test_inputs_item_data in self.test_inputs:
                test_inputs_item = test_inputs_item_data.to_dict()
                test_inputs.append(test_inputs_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if parent_folder_uuid is not UNSET:
            field_dict["parentFolderUuid"] = parent_folder_uuid
        if app_uuid is not UNSET:
            field_dict["appUuid"] = app_uuid
        if expression is not UNSET:
            field_dict["expression"] = expression
        if inputs is not UNSET:
            field_dict["inputs"] = inputs
        if validation_inputs is not UNSET:
            field_dict["validationInputs"] = validation_inputs
        if test_inputs is not UNSET:
            field_dict["testInputs"] = test_inputs

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_expression_rule_request_test_inputs_item import CreateExpressionRuleRequestTestInputsItem  # noqa: PLC0415
        from ..models.create_expression_rule_request_validation_inputs_item import (
            CreateExpressionRuleRequestValidationInputsItem,  # noqa: PLC0415
        )
        from ..models.typed_input import TypedInput  # noqa: PLC0415

        d = dict(src_dict)
        name = d.pop("name")

        description = d.pop("description", UNSET)

        parent_folder_uuid = d.pop("parentFolderUuid", UNSET)

        app_uuid = d.pop("appUuid", UNSET)

        expression = d.pop("expression", UNSET)

        _inputs = d.pop("inputs", UNSET)
        inputs: list[TypedInput] | Unset = UNSET
        if _inputs is not UNSET:
            inputs = []
            for inputs_item_data in _inputs:
                inputs_item = TypedInput.from_dict(inputs_item_data)

                inputs.append(inputs_item)

        _validation_inputs = d.pop("validationInputs", UNSET)
        validation_inputs: list[CreateExpressionRuleRequestValidationInputsItem] | Unset = UNSET
        if _validation_inputs is not UNSET:
            validation_inputs = []
            for validation_inputs_item_data in _validation_inputs:
                validation_inputs_item = CreateExpressionRuleRequestValidationInputsItem.from_dict(
                    validation_inputs_item_data
                )

                validation_inputs.append(validation_inputs_item)

        _test_inputs = d.pop("testInputs", UNSET)
        test_inputs: list[CreateExpressionRuleRequestTestInputsItem] | Unset = UNSET
        if _test_inputs is not UNSET:
            test_inputs = []
            for test_inputs_item_data in _test_inputs:
                test_inputs_item = CreateExpressionRuleRequestTestInputsItem.from_dict(test_inputs_item_data)

                test_inputs.append(test_inputs_item)

        create_expression_rule_request = cls(
            name=name,
            description=description,
            parent_folder_uuid=parent_folder_uuid,
            app_uuid=app_uuid,
            expression=expression,
            inputs=inputs,
            validation_inputs=validation_inputs,
            test_inputs=test_inputs,
        )

        return create_expression_rule_request
