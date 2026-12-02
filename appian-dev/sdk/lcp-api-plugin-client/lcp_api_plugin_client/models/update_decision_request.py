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


T = TypeVar("T", bound="UpdateDecisionRequest")


@_attrs_define
class UpdateDecisionRequest:
    """Request body for updating a decision. At least one field is required, and an omitted field keeps its current value.

    `expression` may be omitted but not blanked: an empty definition is not an empty decision, it is a decision with no
    table, so `""` is refused and an update that means to leave the table alone simply omits the key. When it is
    present, its `versionKey` is re-minted.

    Each metadata list is replaced whole rather than merged, because an entry has no address of its own — `inputId`
    pairs it with an input and means nothing outside the list. Omitting a list leaves the stored one alone; sending `[]`
    clears it.

    A new `name` is checked the way the designer checks a rule name (not all digits, no spaces or special characters,
    not used by another rule or function) and a bad one is a 400 naming the problem. Test values saved for the decision
    in the designer are carried to the new version.

        Attributes:
            version_id (str | Unset): The `versionId` from the read, for optimistic concurrency. A stale one is refused with
                a 409 before anything is written. Example: 4.
            name (str | Unset): Display name. Omit to keep it; it cannot be cleared. Renaming breaks every `rule!` reference
                to the decision. Example: routeByAmountV2.
            description (str | Unset): Description. Omit to keep it; pass "" to clear it. Example: which approver tier an
                amount needs, including the audit tier.
            expression (str | Unset): An Appian SAIL expression. Validated on create/update via two-pass validation (parse +
                eval). Invalid expressions are rejected with HTTP 400.
            inputs (list[TypedInput] | Unset): The decision's rule inputs, as a complete list. Omit to leave them alone.
            hit_policy (str | Unset): UNIQUE, FIRST or RULE_ORDER, case-insensitively. Omit to leave the stored policy alone
                — an omitted policy is not a request to set UNIQUE, which would change how an existing decision decides.
                Example: FIRST.
            input_metadata (list[DecisionInputMetadata] | Unset): The complete input metadata list. Omit to leave it alone;
                `[]` clears it.
            output_metadata (list[DecisionOutputMetadata] | Unset): The complete output metadata list. Omit to leave it
                alone; `[]` clears it.
    """

    version_id: str | Unset = UNSET
    name: str | Unset = UNSET
    description: str | Unset = UNSET
    expression: str | Unset = UNSET
    inputs: list[TypedInput] | Unset = UNSET
    hit_policy: str | Unset = UNSET
    input_metadata: list[DecisionInputMetadata] | Unset = UNSET
    output_metadata: list[DecisionOutputMetadata] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        version_id = self.version_id

        name = self.name

        description = self.description

        expression = self.expression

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
        version_id = d.pop("versionId", UNSET)

        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

        expression = d.pop("expression", UNSET)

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

        update_decision_request = cls(
            version_id=version_id,
            name=name,
            description=description,
            expression=expression,
            inputs=inputs,
            hit_policy=hit_policy,
            input_metadata=input_metadata,
            output_metadata=output_metadata,
        )

        update_decision_request.additional_properties = d
        return update_decision_request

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
