from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.typed_input import TypedInput
    from ..models.update_interface_request_test_inputs_item import UpdateInterfaceRequestTestInputsItem
    from ..models.update_interface_request_validation_inputs_item import UpdateInterfaceRequestValidationInputsItem


T = TypeVar("T", bound="UpdateInterfaceRequest")


@_attrs_define
class UpdateInterfaceRequest:
    """Request body for updating an existing interface. At least one field must be provided.
    Only the fields provided will be updated; other fields remain unchanged.

        Attributes:
            version_id (str | Unset): Version ID for optimistic concurrency control. If provided, validates against current
                version.
            name (str | Unset): Name of the interface (cannot be empty if provided), at most 500 characters. A rule name is
                not all digits and has no spaces and no ASCII punctuation other than `_`; letters outside ASCII are allowed.
                Example: UpdatedCustomerForm.
            description (None | str | Unset): Description of what this interface does, at most 12000 characters. Example:
                Updated form for editing customer information.
            expression (None | str | Unset): The SAIL expression that renders this interface Example: a!formLayout(
                  label: "Customer Information",
                  contents: {
                    a!textField(
                      label: "Name",
                      value: ri!customerName,
                      saveInto: ri!customerName,
                      required: true
                    )
                  }
                )
                .
            inputs (list[TypedInput] | Unset): Input parameters for the interface. Replaces all existing parameters, so send
                the
                complete set whenever you send it at all.

                Omit the field (or send null) to leave the existing inputs unchanged — an update
                that only changes the name, description or expression does not need to re-send them.
                Send an empty array to remove every input.

                Each entry must have a non-empty name and a type that resolves, and `multiple`, if
                present, must be a JSON boolean rather than a truthy string or number. An entry that
                does not is refused with a 400 and nothing is saved: because this replaces the whole
                set, storing only the readable entries would silently drop the rest.
                 Example: [{'name': 'customerId', 'type': 'Number (Integer)'}, {'name': 'customerName', 'type': 'Text'},
                {'name': 'email', 'type': 'Text'}].
            validation_inputs (list[UpdateInterfaceRequestValidationInputsItem] | Unset): Input values the save-time
                evaluation uses, stored nowhere. Every create and update evaluates the expression before saving and refuses the
                write if that evaluation errors; these values replace the typed nulls (on a create) or the stored test values
                (on an update) it would otherwise bind. Unlike testInputs, nothing is saved as a test case, so a caller that
                writes its own test cases through the test-case routes can supply them without creating a second copy. Sending
                both testInputs and validationInputs is refused.
            test_inputs (list[UpdateInterfaceRequestTestInputsItem] | Unset): Test input values to use during validation and
                save as default test values.
                Required when the interface has inputs and no Default test case is saved yet (including when this update adds
                inputs); the request is rejected without them. A value for at least one input is enough; any input you leave out
                is tested as null. If omitted and a Default test case exists, it is reused.
    """

    version_id: str | Unset = UNSET
    name: str | Unset = UNSET
    description: None | str | Unset = UNSET
    expression: None | str | Unset = UNSET
    inputs: list[TypedInput] | Unset = UNSET
    validation_inputs: list[UpdateInterfaceRequestValidationInputsItem] | Unset = UNSET
    test_inputs: list[UpdateInterfaceRequestTestInputsItem] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        version_id = self.version_id

        name = self.name

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        expression: None | str | Unset
        if isinstance(self.expression, Unset):
            expression = UNSET
        else:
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
        from ..models.update_interface_request_test_inputs_item import UpdateInterfaceRequestTestInputsItem  # noqa: PLC0415
        from ..models.update_interface_request_validation_inputs_item import UpdateInterfaceRequestValidationInputsItem  # noqa: PLC0415

        d = dict(src_dict)
        version_id = d.pop("versionId", UNSET)

        name = d.pop("name", UNSET)

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_expression(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        expression = _parse_expression(d.pop("expression", UNSET))

        _inputs = d.pop("inputs", UNSET)
        inputs: list[TypedInput] | Unset = UNSET
        if _inputs is not UNSET:
            inputs = []
            for inputs_item_data in _inputs:
                inputs_item = TypedInput.from_dict(inputs_item_data)

                inputs.append(inputs_item)

        _validation_inputs = d.pop("validationInputs", UNSET)
        validation_inputs: list[UpdateInterfaceRequestValidationInputsItem] | Unset = UNSET
        if _validation_inputs is not UNSET:
            validation_inputs = []
            for validation_inputs_item_data in _validation_inputs:
                validation_inputs_item = UpdateInterfaceRequestValidationInputsItem.from_dict(
                    validation_inputs_item_data
                )

                validation_inputs.append(validation_inputs_item)

        _test_inputs = d.pop("testInputs", UNSET)
        test_inputs: list[UpdateInterfaceRequestTestInputsItem] | Unset = UNSET
        if _test_inputs is not UNSET:
            test_inputs = []
            for test_inputs_item_data in _test_inputs:
                test_inputs_item = UpdateInterfaceRequestTestInputsItem.from_dict(test_inputs_item_data)

                test_inputs.append(test_inputs_item)

        update_interface_request = cls(
            version_id=version_id,
            name=name,
            description=description,
            expression=expression,
            inputs=inputs,
            validation_inputs=validation_inputs,
            test_inputs=test_inputs,
        )

        return update_interface_request
