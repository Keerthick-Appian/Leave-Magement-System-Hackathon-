from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.decision_input_metadata import DecisionInputMetadata
    from ..models.decision_output_metadata import DecisionOutputMetadata
    from ..models.typed_input import TypedInput


T = TypeVar("T", bound="CreateDecisionRequest")


@_attrs_define
class CreateDecisionRequest:
    """Request body for creating a decision.

    Either `parentFolderUuid` or `appUuid` must be provided, as for an expression rule.

    `expression` is required here where an expression rule's is optional, and that difference is deliberate. A rule with
    no definition is an empty rule a designer then writes; a decision with no definition is an object the decision
    designer cannot open, and this API cannot generate the text — only the designer can. So a blank one is refused,
    naming the designer, rather than accepted into a state nothing can recover from.

    The practical path to a new decision is therefore: create it in the decision designer, read it, and write it back —
    or copy an existing decision's `expression` and edit the rows.

        Attributes:
            name (str): Display name of the decision. Checked as the designer checks a rule name — not all digits, no spaces
                or special characters, not used by another rule or function — and a bad one is a 400 naming the problem.
                Example: routeByAmount.
            expression (str): An Appian SAIL expression. Validated on create/update via two-pass validation (parse + eval).
                Invalid expressions are rejected with HTTP 400.
            description (str | Unset): Description of the decision. Example: which approver tier an amount needs.
            parent_folder_uuid (str | Unset): UUID of the Rules and Constants folder to create the decision in. Takes
                precedence over `appUuid` for folder selection. Example: _a-0000e0b2-7f2c-8000-cd82-011c48011c48_24303.
            app_uuid (str | Unset): Application to add the decision to, which also gives it that application's security. If
                `parentFolderUuid` is absent, a Rules and Constants folder is selected from the application. Example:
                2723d382-da1c-4a19-af4f-86498eb7b6eb.
            inputs (list[TypedInput] | Unset): The decision's rule inputs. Omit for none. These must agree with the inputs
                named inside `expression`, which this API does not check and the designer will.
            hit_policy (str | Unset): UNIQUE, FIRST or RULE_ORDER, case-insensitively. An unrecognised name is refused,
                listing the three, rather than falling back to a default. Omit to leave it unset — which is not the same as
                UNIQUE. Example: RULE_ORDER.
            input_metadata (list[DecisionInputMetadata] | Unset): The designer's input metadata. Omit for none.
            output_metadata (list[DecisionOutputMetadata] | Unset): The output columns' metadata. Omit for none.
    """

    name: str
    expression: str
    description: str | Unset = UNSET
    parent_folder_uuid: str | Unset = UNSET
    app_uuid: str | Unset = UNSET
    inputs: list[TypedInput] | Unset = UNSET
    hit_policy: str | Unset = UNSET
    input_metadata: list[DecisionInputMetadata] | Unset = UNSET
    output_metadata: list[DecisionOutputMetadata] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        expression = self.expression

        description = self.description

        parent_folder_uuid = self.parent_folder_uuid

        app_uuid = self.app_uuid

        inputs: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.inputs, Unset):
            inputs = []
            for inputs_item_data in self.inputs:
                inputs_item = inputs_item_data.to_dict()
                inputs.append(inputs_item)

        hit_policy = self.hit_policy

        input_metadata: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.input_metadata, Unset):
            input_metadata = []
            for input_metadata_item_data in self.input_metadata:
                input_metadata_item = input_metadata_item_data.to_dict()
                input_metadata.append(input_metadata_item)

        output_metadata: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.output_metadata, Unset):
            output_metadata = []
            for output_metadata_item_data in self.output_metadata:
                output_metadata_item = output_metadata_item_data.to_dict()
                output_metadata.append(output_metadata_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "expression": expression,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if parent_folder_uuid is not UNSET:
            field_dict["parentFolderUuid"] = parent_folder_uuid
        if app_uuid is not UNSET:
            field_dict["appUuid"] = app_uuid
        if inputs is not UNSET:
            field_dict["inputs"] = inputs
        if hit_policy is not UNSET:
            field_dict["hitPolicy"] = hit_policy
        if input_metadata is not UNSET:
            field_dict["inputMetadata"] = input_metadata
        if output_metadata is not UNSET:
            field_dict["outputMetadata"] = output_metadata

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.decision_input_metadata import DecisionInputMetadata  # noqa: PLC0415
        from ..models.decision_output_metadata import DecisionOutputMetadata  # noqa: PLC0415
        from ..models.typed_input import TypedInput  # noqa: PLC0415

        d = dict(src_dict)
        name = d.pop("name")

        expression = d.pop("expression")

        description = d.pop("description", UNSET)

        parent_folder_uuid = d.pop("parentFolderUuid", UNSET)

        app_uuid = d.pop("appUuid", UNSET)

        _inputs = d.pop("inputs", UNSET)
        inputs: list[TypedInput] | Unset = UNSET
        if _inputs is not UNSET:
            inputs = []
            for inputs_item_data in _inputs:
                inputs_item = TypedInput.from_dict(inputs_item_data)

                inputs.append(inputs_item)

        hit_policy = d.pop("hitPolicy", UNSET)

        _input_metadata = d.pop("inputMetadata", UNSET)
        input_metadata: list[DecisionInputMetadata] | Unset = UNSET
        if _input_metadata is not UNSET:
            input_metadata = []
            for input_metadata_item_data in _input_metadata:
                input_metadata_item = DecisionInputMetadata.from_dict(input_metadata_item_data)

                input_metadata.append(input_metadata_item)

        _output_metadata = d.pop("outputMetadata", UNSET)
        output_metadata: list[DecisionOutputMetadata] | Unset = UNSET
        if _output_metadata is not UNSET:
            output_metadata = []
            for output_metadata_item_data in _output_metadata:
                output_metadata_item = DecisionOutputMetadata.from_dict(output_metadata_item_data)

                output_metadata.append(output_metadata_item)

        create_decision_request = cls(
            name=name,
            expression=expression,
            description=description,
            parent_folder_uuid=parent_folder_uuid,
            app_uuid=app_uuid,
            inputs=inputs,
            hit_policy=hit_policy,
            input_metadata=input_metadata,
            output_metadata=output_metadata,
        )

        create_decision_request.additional_properties = d
        return create_decision_request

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
