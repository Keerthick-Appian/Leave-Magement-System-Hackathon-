from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.security_rule_filter_condition_condition_operator import SecurityRuleFilterConditionConditionOperator
from ..models.security_rule_filter_condition_value_type import SecurityRuleFilterConditionValueType
from ..types import UNSET, Unset

T = TypeVar("T", bound="SecurityRuleFilterCondition")


@_attrs_define
class SecurityRuleFilterCondition:
    """One node of a security rule's row filter: either a comparison against a field, or a nested set of conditions joined
    by their own operator. The two shapes have no keys in common, so which one a node is follows from the keys it
    carries — `conditions` makes it a set, and a node carrying both a comparison key and `conditions` is refused. A set
    is how AND and OR are mixed: `conditionOperator: OR` on a rule whose second condition is an AND set over two
    comparisons reads as "A, or (B and C)". Nesting is read to any depth the record type designer produced and written
    up to 10 levels.

        Attributes:
            field (str | Unset): Record field UUID to compare (a comparison only; a nested set has none). May name a field
                on a related record type, in which case `relationshipPath` says how to reach it.
            operator (str | Unset): Comparison operator (a comparison only). One of `=`, `<>`, `>`, `>=`, `<`, `<=`, `in`,
                `not in`, `is null`, `not null` — spelled exactly that way, lower case, with the spaces. `in` and `not in` test
                membership of a list and require `valueType` CONSTANT, because the list of values has to come from a constant
                object. `is null` and `not null` test whether the field is set at all and take no `value`. Every other operator
                requires a `value`. Not an enum in this schema on purpose: a stored operator this API does not know is reported
                verbatim rather than dropped, and a generated client that validated against a closed list would fail the whole
                read. Example: =.
            value (Any | Unset): Comparison value (string, number, or boolean); for `valueType` CONSTANT, the UUID of a
                constant object. Omitted for `is null` and `not null`, which compare against nothing, and for a nested set of
                conditions.
            value_type (SecurityRuleFilterConditionValueType | Unset): Whether `value` holds the comparison value itself
                (`LITERAL`, the default) or the UUID of a constant object whose value is compared (`CONSTANT`). Absent when the
                condition does not set one; the plugin omits the field rather than sending null.
            relationship_path (list[str] | Unset): The relationship UUIDs traversed to reach `field`. Absent or empty means
                the field belongs to this record type. Spelled per-condition rather than as the rule-level `relationshipPaths`
                map the membership half uses, because that is how the stored configuration spells it. Up to 5 relationships may
                be traversed, which is as far as the record type designer's own field picker reaches; each hop must be a
                relationship of the record type the hop before it arrives at. A condition naming a related field without its
                path, or a path that does not reach the field it names, is refused with a 400.
            condition_operator (SecurityRuleFilterConditionConditionOperator | Unset): How this node's own `conditions` are
                joined, when it is a nested set rather than a comparison. Defaults to AND. A leaf carries none, and the plugin
                omits the field rather than sending null.
            conditions (list[SecurityRuleFilterCondition] | Unset): Present when this node is a nested set rather than a
                comparison: the conditions it joins with its `conditionOperator`, each of which may itself be another set. An
                empty list is refused — it would store a set that filters nothing.
    """

    field: str | Unset = UNSET
    operator: str | Unset = UNSET
    value: Any | Unset = UNSET
    value_type: SecurityRuleFilterConditionValueType | Unset = UNSET
    relationship_path: list[str] | Unset = UNSET
    condition_operator: SecurityRuleFilterConditionConditionOperator | Unset = UNSET
    conditions: list[SecurityRuleFilterCondition] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        field = self.field

        operator = self.operator

        value = self.value

        value_type: str | Unset = UNSET
        if not isinstance(self.value_type, Unset):
            value_type = self.value_type.value

        relationship_path: list[str] | Unset = UNSET
        if not isinstance(self.relationship_path, Unset):
            relationship_path = self.relationship_path

        condition_operator: str | Unset = UNSET
        if not isinstance(self.condition_operator, Unset):
            condition_operator = self.condition_operator.value

        conditions: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.conditions, Unset):
            conditions = []
            for conditions_item_data in self.conditions:
                conditions_item = conditions_item_data.to_dict()
                conditions.append(conditions_item)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if field is not UNSET:
            field_dict["field"] = field
        if operator is not UNSET:
            field_dict["operator"] = operator
        if value is not UNSET:
            field_dict["value"] = value
        if value_type is not UNSET:
            field_dict["valueType"] = value_type
        if relationship_path is not UNSET:
            field_dict["relationshipPath"] = relationship_path
        if condition_operator is not UNSET:
            field_dict["conditionOperator"] = condition_operator
        if conditions is not UNSET:
            field_dict["conditions"] = conditions

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        field = d.pop("field", UNSET)

        operator = d.pop("operator", UNSET)

        value = d.pop("value", UNSET)

        _value_type = d.pop("valueType", UNSET)
        value_type: SecurityRuleFilterConditionValueType | Unset
        if isinstance(_value_type, Unset):
            value_type = UNSET
        else:
            value_type = SecurityRuleFilterConditionValueType(_value_type)

        relationship_path = cast(list[str], d.pop("relationshipPath", UNSET))

        _condition_operator = d.pop("conditionOperator", UNSET)
        condition_operator: SecurityRuleFilterConditionConditionOperator | Unset
        if isinstance(_condition_operator, Unset):
            condition_operator = UNSET
        else:
            condition_operator = SecurityRuleFilterConditionConditionOperator(_condition_operator)

        _conditions = d.pop("conditions", UNSET)
        conditions: list[SecurityRuleFilterCondition] | Unset = UNSET
        if _conditions is not UNSET:
            conditions = []
            for conditions_item_data in _conditions:
                conditions_item = SecurityRuleFilterCondition.from_dict(conditions_item_data)

                conditions.append(conditions_item)

        security_rule_filter_condition = cls(
            field=field,
            operator=operator,
            value=value,
            value_type=value_type,
            relationship_path=relationship_path,
            condition_operator=condition_operator,
            conditions=conditions,
        )

        return security_rule_filter_condition
