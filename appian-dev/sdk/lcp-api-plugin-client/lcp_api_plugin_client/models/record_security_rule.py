from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.record_security_rule_condition_operator import RecordSecurityRuleConditionOperator
from ..models.record_security_rule_membership_type import RecordSecurityRuleMembershipType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.record_security_rule_relationship_paths import RecordSecurityRuleRelationshipPaths
    from ..models.security_rule_filter_condition import SecurityRuleFilterCondition


T = TypeVar("T", bound="RecordSecurityRule")


@_attrs_define
class RecordSecurityRule:
    """A security rule with membership type, type-specific config, and optional filter conditions. Used for record-level
    security (`securityRules`) and for the `securityRule` of a record view or record action in RULES mode. Readable and
    writable on both, but the two surfaces accept different membership types — see `membershipType`.

    `membershipType` is not listed as required, though a write without one is refused: a read can return a rule that has
    none, because a membership this API could not read is reported by omitting the type, with `unsupportedMembership`
    set. Marking it required would make a generated client refuse to deserialise exactly the rule the flag exists to
    describe.

        Attributes:
            uuid (str | Unset): The rule's own identifier, on a record type's row-level rules only. Echo it back unchanged
                to update a rule in place; a rule sent without one is given a new UUID. Echoing matters because other objects
                reference a rule by UUID — dropping it re-creates the rule under a new identity and breaks those references.
                Every rule in one `securityRules` list must carry a distinct UUID. A record view's or action's `securityRule`
                has no UUID of its own and refuses this field.
            is_active (bool | Unset): Whether the rule is enforced, on a record type's row-level rules only. Omitted means
                enabled, so a rule read back as disabled and echoed unchanged stays disabled. A record view's or action's
                `securityRule` has no such toggle and refuses this field; to stop restricting a view or action, send
                membershipType MEMBERSHIP_ALL with no conditions.
            membership_type (RecordSecurityRuleMembershipType | Unset): Who the rule admits. These five are the whole of
                what a record type can store — the platform's own closed set, with its internal INHERIT exposed here as
                RELATED_RECORDS. Which ones a surface accepts differs: record-level security (`securityRules`) uses GROUPS,
                FIELDS and RELATED_RECORDS, while a record view or action uses COMBINED or MEMBERSHIP_ALL and refuses the other
                three, because the record type designer stores a view or action rule only in those two shapes. COMBINED admits
                the union of its `groupUuids` and `fieldUuids` (the platform ORs the two halves), and MEMBERSHIP_ALL admits
                every user, so the rule restricts access only through its `conditions`. To restrict a view or action to groups,
                send COMBINED with `groupUuids` — not GROUPS. Absent from the response, with `unsupportedMembership` set, when
                the stored membership could not be read at all. Example: GROUPS.
            group_uuids (list[str] | Unset): Group UUIDs (GROUPS membership, or the groups half of a COMBINED one)
            field_uuids (list[str] | Unset): User or Group field UUIDs (FIELDS membership, or the fields half of a COMBINED
                one). A UUID may name a field on a related record type, in which case relationshipPaths says how to reach it.
            relationship_uuid (str | Unset): Relationship UUID (RELATED_RECORDS membership only)
            relationship_paths (RecordSecurityRuleRelationshipPaths | Unset): Field UUID → the relationship UUIDs traversed
                to reach that field, for FIELDS membership. Absent or empty means the field belongs to this record type. Only
                fields listed in fieldUuids may appear. Up to 5 relationships may be traversed, which is as far as the record
                type designer's own field picker reaches; each hop must be a relationship of the record type the hop before it
                arrives at.
            condition_operator (RecordSecurityRuleConditionOperator | Unset): How multiple conditions are joined. Defaults
                to AND; ignored for a single condition.
            conditions (list[SecurityRuleFilterCondition] | Unset): Row conditions that further limit which rows the rule
                admits. All are persisted, joined by `conditionOperator`. A condition may itself be a nested set of conditions
                with its own operator, so AND and OR can be mixed — see SecurityRuleFilterCondition.
            unsupported_filter (bool | Unset): Read-only. True when the stored data filter could not be represented in
                `conditions` — a filter type other than ALLOW_ALL/ALLOW_WHEN (such as DENY_ALL), or a filter whose stored JSON
                could not be parsed. A nested AND/OR set and a condition on a related record type's field are both represented,
                so neither sets this flag. It distinguishes "this rule filters nothing" from "this rule's filter is beyond this
                model", which matters because a write with no conditions stores ALLOW_ALL — for a DENY_ALL rule that would
                invert it from admitting no rows to admitting every row. A rule carrying this flag is refused on write with a
                400; edit it in the record type designer. To change other parts of the record type without touching such a rule,
                omit the whole `securityRules` field — the field replaces every rule, so dropping just the flagged one deletes
                it. On a record view or action, omit `securityRule` instead: a single rule that is absent from the request is
                left as it is stored.
            unsupported_membership (bool | Unset): Read-only. True when the stored membership could not be represented by
                `membershipType` and its identifiers — a membership type outside the five (which only a newer platform could
                store, and which is reported by omitting `membershipType` rather than by name), one of the five carrying a shape
                this API does not model, or membership JSON that could not be parsed. Separate from `unsupportedFilter` because
                the two halves fail independently: a rule can have a membership this API reads in full and a filter it does not,
                or the reverse. It distinguishes "this rule names no groups" from "this rule's groups are beyond this model",
                which matters because the identifiers that were read are the only ones a write would store. A rule carrying this
                flag is refused on write with a 400; the way out is the same as for `unsupportedFilter`.
    """

    uuid: str | Unset = UNSET
    is_active: bool | Unset = UNSET
    membership_type: RecordSecurityRuleMembershipType | Unset = UNSET
    group_uuids: list[str] | Unset = UNSET
    field_uuids: list[str] | Unset = UNSET
    relationship_uuid: str | Unset = UNSET
    relationship_paths: RecordSecurityRuleRelationshipPaths | Unset = UNSET
    condition_operator: RecordSecurityRuleConditionOperator | Unset = UNSET
    conditions: list[SecurityRuleFilterCondition] | Unset = UNSET
    unsupported_filter: bool | Unset = UNSET
    unsupported_membership: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        uuid = self.uuid

        is_active = self.is_active

        membership_type: str | Unset = UNSET
        if not isinstance(self.membership_type, Unset):
            membership_type = self.membership_type.value

        group_uuids: list[str] | Unset = UNSET
        if not isinstance(self.group_uuids, Unset):
            group_uuids = self.group_uuids

        field_uuids: list[str] | Unset = UNSET
        if not isinstance(self.field_uuids, Unset):
            field_uuids = self.field_uuids

        relationship_uuid = self.relationship_uuid

        relationship_paths: dict[str, Any] | Unset = UNSET
        if not isinstance(self.relationship_paths, Unset):
            relationship_paths = self.relationship_paths.to_dict()

        condition_operator: str | Unset = UNSET
        if not isinstance(self.condition_operator, Unset):
            condition_operator = self.condition_operator.value

        conditions: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.conditions, Unset):
            conditions = []
            for conditions_item_data in self.conditions:
                conditions_item = conditions_item_data.to_dict()
                conditions.append(conditions_item)

        unsupported_filter = self.unsupported_filter

        unsupported_membership = self.unsupported_membership

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if uuid is not UNSET:
            field_dict["uuid"] = uuid
        if is_active is not UNSET:
            field_dict["isActive"] = is_active
        if membership_type is not UNSET:
            field_dict["membershipType"] = membership_type
        if group_uuids is not UNSET:
            field_dict["groupUuids"] = group_uuids
        if field_uuids is not UNSET:
            field_dict["fieldUuids"] = field_uuids
        if relationship_uuid is not UNSET:
            field_dict["relationshipUuid"] = relationship_uuid
        if relationship_paths is not UNSET:
            field_dict["relationshipPaths"] = relationship_paths
        if condition_operator is not UNSET:
            field_dict["conditionOperator"] = condition_operator
        if conditions is not UNSET:
            field_dict["conditions"] = conditions
        if unsupported_filter is not UNSET:
            field_dict["unsupportedFilter"] = unsupported_filter
        if unsupported_membership is not UNSET:
            field_dict["unsupportedMembership"] = unsupported_membership

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.record_security_rule_relationship_paths import RecordSecurityRuleRelationshipPaths  # noqa: PLC0415
        from ..models.security_rule_filter_condition import SecurityRuleFilterCondition  # noqa: PLC0415

        d = dict(src_dict)
        uuid = d.pop("uuid", UNSET)

        is_active = d.pop("isActive", UNSET)

        _membership_type = d.pop("membershipType", UNSET)
        membership_type: RecordSecurityRuleMembershipType | Unset
        if isinstance(_membership_type, Unset):
            membership_type = UNSET
        else:
            membership_type = RecordSecurityRuleMembershipType(_membership_type)

        group_uuids = cast(list[str], d.pop("groupUuids", UNSET))

        field_uuids = cast(list[str], d.pop("fieldUuids", UNSET))

        relationship_uuid = d.pop("relationshipUuid", UNSET)

        _relationship_paths = d.pop("relationshipPaths", UNSET)
        relationship_paths: RecordSecurityRuleRelationshipPaths | Unset
        if isinstance(_relationship_paths, Unset):
            relationship_paths = UNSET
        else:
            relationship_paths = RecordSecurityRuleRelationshipPaths.from_dict(_relationship_paths)

        _condition_operator = d.pop("conditionOperator", UNSET)
        condition_operator: RecordSecurityRuleConditionOperator | Unset
        if isinstance(_condition_operator, Unset):
            condition_operator = UNSET
        else:
            condition_operator = RecordSecurityRuleConditionOperator(_condition_operator)

        _conditions = d.pop("conditions", UNSET)
        conditions: list[SecurityRuleFilterCondition] | Unset = UNSET
        if _conditions is not UNSET:
            conditions = []
            for conditions_item_data in _conditions:
                conditions_item = SecurityRuleFilterCondition.from_dict(conditions_item_data)

                conditions.append(conditions_item)

        unsupported_filter = d.pop("unsupportedFilter", UNSET)

        unsupported_membership = d.pop("unsupportedMembership", UNSET)

        record_security_rule = cls(
            uuid=uuid,
            is_active=is_active,
            membership_type=membership_type,
            group_uuids=group_uuids,
            field_uuids=field_uuids,
            relationship_uuid=relationship_uuid,
            relationship_paths=relationship_paths,
            condition_operator=condition_operator,
            conditions=conditions,
            unsupported_filter=unsupported_filter,
            unsupported_membership=unsupported_membership,
        )

        return record_security_rule
