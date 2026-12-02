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


T = TypeVar("T", bound="Decision")


@_attrs_define
class Decision:
    """A decision — the table the decision designer draws, stored as rule subtype 4 and called with `rule!` syntax like any
    other rule.

    Subtype 4 and only subtype 4. `SUBTYPE_RULE_DECISION_TABLE` (2) is a different, legacy object; a uuid naming one is
    refused under its own name rather than served as this, because "decision table" is what a person would call either.

    The first six fields are a rule's, because to the content engine a decision is one: same `ri!` inputs, same version
    chain, same security. The last three are what makes it a table.

    `expression` is the load-bearing caveat. It is not authored — it is what the decision designer generates for the
    table, an `a!override_exception_appian_internal(a!with(… a!decisiondesigner_cache(…)))` wrapper several kilobytes
    long with the rows inside it. It is served because it is the object's definition and a reader resolving `rule!`
    calls needs it, and it is written back verbatim. What cannot be done from here is restructuring the table: adding an
    input with a lookup restriction is a derivation the platform performs from a `DecisionDefinition` CDT, moving data
    between the definition and the metadata lists on the way. Restructure in the designer; edit values here.

    Security can be read and written (`GET`/`PUT /objects/{uuid}/security`). The designer can save default test values
    for a decision; this API does not read or write them, and `updateDecision` preserves them across the new version it
    creates. There is no `/decisions/{uuid}/test-cases`.

        Attributes:
            uuid (str): The decision's identifier, assigned by the server. A content-style `_a-…_nnn` id, since a decision
                is a content object. Example: _a-0000f020-147f-8000-9bc8-011c48011c48_20412.
            name (str): Display name, at most 500 characters. This is what `rule!` addresses, so renaming a decision is a
                breaking change to every expression that calls it. A new name is checked as the decision designer checks a rule
                name. Example: routeByAmount.
            description (str | Unset): Description of the decision, at most 12000 characters; empty rather than absent when
                unset. Example: which approver tier an amount needs.
            expression (str | Unset): An Appian SAIL expression. Validated on create/update via two-pass validation (parse +
                eval). Invalid expressions are rejected with HTTP 400.
            inputs (list[TypedInput] | Unset): The decision's rule inputs, read by the same extractor an expression rule's
                are. These are the columns a row matches on.
            version_id (str | Unset): The content version id, the change token every content object carries. Pass it back on
                an update for optimistic concurrency.

                It is not the same thing as the `versionKey` inside `expression`, which is a cache key the platform re-mints at
                random on every save — including its own. Two reads either side of any save therefore differ in that key, so a
                decision cannot round-trip byte-identically and a `versionKey`-only difference is not a content change. Example:
                4.
            hit_policy (str | Unset): How the table resolves when more than one row matches: UNIQUE, FIRST or RULE_ORDER.

                Absent when the stored object's attribute is unset, and absent means unset rather than UNIQUE. UNIQUE is the
                decision designer's default for a new table, not the stored object's, so reporting it for an object that does
                not carry it would put a value in the body the author never chose — and a write-back would then set it.

                Served as a name and not as an enum, so a platform that adds a fourth policy reaches a client as a name it can
                report rather than as a deserialization failure over the whole object. Example: RULE_ORDER.
            input_metadata (list[DecisionInputMetadata] | Unset): The designer's extra metadata for the inputs that have
                any. Genuinely optional and usually short: the platform adds an entry only for an input whose restriction is a
                lookup, so a decision whose inputs are all plain types carries none.

                Absent rather than empty when the platform could not read it. The stored form is marshalled XML in the content
                attribute map and the platform's own getter logs an unmarshalling failure and returns null — so absent means "no
                readable list", empty means "a list with nothing in it", and the two must not be conflated by a client deciding
                whether to write one back.
            output_metadata (list[DecisionOutputMetadata] | Unset): One entry per output column. Not optional decoration the
                way the input side is — a decision's outputs are its columns — but absent on the same terms, for the same
                unmarshalling reason.
            warning (str | Unset): Present on a write response only when the write succeeded with a caveat — the expression
                carried no `a!decisiondesigner_cache` call to remint, or the decision's saved test values could not be carried
                to the new version an update made.
    """

    uuid: str
    name: str
    description: str | Unset = UNSET
    expression: str | Unset = UNSET
    inputs: list[TypedInput] | Unset = UNSET
    version_id: str | Unset = UNSET
    hit_policy: str | Unset = UNSET
    input_metadata: list[DecisionInputMetadata] | Unset = UNSET
    output_metadata: list[DecisionOutputMetadata] | Unset = UNSET
    warning: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = self.uuid

        name = self.name

        description = self.description

        expression = self.expression

        inputs: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.inputs, Unset):
            inputs = []
            for inputs_item_data in self.inputs:
                inputs_item = inputs_item_data.to_dict()
                inputs.append(inputs_item)

        version_id = self.version_id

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

        warning = self.warning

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
        if expression is not UNSET:
            field_dict["expression"] = expression
        if inputs is not UNSET:
            field_dict["inputs"] = inputs
        if version_id is not UNSET:
            field_dict["versionId"] = version_id
        if hit_policy is not UNSET:
            field_dict["hitPolicy"] = hit_policy
        if input_metadata is not UNSET:
            field_dict["inputMetadata"] = input_metadata
        if output_metadata is not UNSET:
            field_dict["outputMetadata"] = output_metadata
        if warning is not UNSET:
            field_dict["warning"] = warning

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.decision_input_metadata import DecisionInputMetadata  # noqa: PLC0415
        from ..models.decision_output_metadata import DecisionOutputMetadata  # noqa: PLC0415
        from ..models.typed_input import TypedInput  # noqa: PLC0415

        d = dict(src_dict)
        uuid = d.pop("uuid")

        name = d.pop("name")

        description = d.pop("description", UNSET)

        expression = d.pop("expression", UNSET)

        _inputs = d.pop("inputs", UNSET)
        inputs: list[TypedInput] | Unset = UNSET
        if _inputs is not UNSET:
            inputs = []
            for inputs_item_data in _inputs:
                inputs_item = TypedInput.from_dict(inputs_item_data)

                inputs.append(inputs_item)

        version_id = d.pop("versionId", UNSET)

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

        warning = d.pop("warning", UNSET)

        decision = cls(
            uuid=uuid,
            name=name,
            description=description,
            expression=expression,
            inputs=inputs,
            version_id=version_id,
            hit_policy=hit_policy,
            input_metadata=input_metadata,
            output_metadata=output_metadata,
            warning=warning,
        )

        decision.additional_properties = d
        return decision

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
