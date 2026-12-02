from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.typed_input import TypedInput
    from ..models.update_expression_rule_request_test_inputs_item import UpdateExpressionRuleRequestTestInputsItem
    from ..models.update_expression_rule_request_validation_inputs_item import (
        UpdateExpressionRuleRequestValidationInputsItem,
    )


T = TypeVar("T", bound="UpdateExpressionRuleRequest")


@_attrs_define
class UpdateExpressionRuleRequest:
    """Request body for updating an existing expression rule (at least one field required)

    Attributes:
        version_id (str | Unset): Version ID for optimistic concurrency control. If provided, validates against current
            version.
        name (str | Unset): Expression rule name (optional), at most 500 characters. A rule name is not all digits and
            has no spaces and no ASCII punctuation other than `_`; letters outside ASCII are allowed. Example:
            calculateTotalWithTax.
        description (str | Unset): Expression rule description (optional), at most 12000 characters. Example: Calculates
            order total including tax.
        expression (str | Unset): An Appian SAIL expression. Validated on create/update via two-pass validation (parse +
            eval). Invalid expressions are rejected with HTTP 400.
        inputs (list[TypedInput] | None | Unset): Input parameters for the rule. Replaces all existing parameters, so
            send the
            complete set whenever you send it at all.

            Omit the field (or send null) to leave the existing inputs unchanged — an update
            that only changes the name, description or expression does not need to re-send them.
            Send an empty array to remove every input.

            Each entry must have a non-empty name and a type that resolves, and `multiple`, if
            present, must be a JSON boolean rather than a truthy string or number. An entry that
            does not is refused with a 400 and nothing is saved: because this replaces the whole
            set, storing only the readable entries would silently drop the rest.
        validation_inputs (list[UpdateExpressionRuleRequestValidationInputsItem] | Unset): Input values the save-time
            evaluation uses, stored nowhere. Every create and update evaluates the expression before saving and refuses the
            write if that evaluation errors; these values replace the typed nulls (on a create) or the stored test values
            (on an update) it would otherwise bind. Unlike testInputs, nothing is saved as a test case, so a caller that
            writes its own test cases through the test-case routes can supply them without creating a second copy. Sending
            both testInputs and validationInputs is refused.
        test_inputs (list[UpdateExpressionRuleRequestTestInputsItem] | Unset): Test input values to use during
            validation and save as default test values.
            If not provided, existing test values are reused. If none exist, validation uses null inputs.
    """

    version_id: str | Unset = UNSET
    name: str | Unset = UNSET
    description: str | Unset = UNSET
    expression: str | Unset = UNSET
    inputs: list[TypedInput] | None | Unset = UNSET
    validation_inputs: list[UpdateExpressionRuleRequestValidationInputsItem] | Unset = UNSET
    test_inputs: list[UpdateExpressionRuleRequestTestInputsItem] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        version_id = self.version_id

        name = self.name

        description = self.description

        expression = self.expression

        inputs: list[dict[str, Any]] | None | Unset
        if isinstance(self.inputs, Unset):
            inputs = UNSET
        elif isinstance(self.inputs, list):
            inputs = []
            for inputs_type_0_item_data in self.inputs:
                inputs_type_0_item = inputs_type_0_item_data.to_dict()
                inputs.append(inputs_type_0_item)

        else:
            inputs = self.inputs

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

        field_dict.update({})
        if version_id is not UNSET:
            field_dict["versionId"] = version_id
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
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
        from ..models.typed_input import TypedInput  # noqa: PLC0415
        from ..models.update_expression_rule_request_test_inputs_item import UpdateExpressionRuleRequestTestInputsItem  # noqa: PLC0415
        from ..models.update_expression_rule_request_validation_inputs_item import (
            UpdateExpressionRuleRequestValidationInputsItem,  # noqa: PLC0415
        )

        d = dict(src_dict)
        version_id = d.pop("versionId", UNSET)

        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

        expression = d.pop("expression", UNSET)

        def _parse_inputs(data: object) -> list[TypedInput] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                inputs_type_0 = []
                _inputs_type_0 = data
                for inputs_type_0_item_data in _inputs_type_0:
                    inputs_type_0_item = TypedInput.from_dict(inputs_type_0_item_data)

                    inputs_type_0.append(inputs_type_0_item)

                return inputs_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[TypedInput] | None | Unset, data)

        inputs = _parse_inputs(d.pop("inputs", UNSET))

        _validation_inputs = d.pop("validationInputs", UNSET)
        validation_inputs: list[UpdateExpressionRuleRequestValidationInputsItem] | Unset = UNSET
        if _validation_inputs is not UNSET:
            validation_inputs = []
            for validation_inputs_item_data in _validation_inputs:
                validation_inputs_item = UpdateExpressionRuleRequestValidationInputsItem.from_dict(
                    validation_inputs_item_data
                )

                validation_inputs.append(validation_inputs_item)

        _test_inputs = d.pop("testInputs", UNSET)
        test_inputs: list[UpdateExpressionRuleRequestTestInputsItem] | Unset = UNSET
        if _test_inputs is not UNSET:
            test_inputs = []
            for test_inputs_item_data in _test_inputs:
                test_inputs_item = UpdateExpressionRuleRequestTestInputsItem.from_dict(test_inputs_item_data)

                test_inputs.append(test_inputs_item)

        update_expression_rule_request = cls(
            version_id=version_id,
            name=name,
            description=description,
            expression=expression,
            inputs=inputs,
            validation_inputs=validation_inputs,
            test_inputs=test_inputs,
        )

        return update_expression_rule_request
