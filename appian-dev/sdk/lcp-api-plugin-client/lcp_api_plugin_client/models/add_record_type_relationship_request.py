from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.add_record_type_relationship_request_relationship_type import (
    AddRecordTypeRelationshipRequestRelationshipType,
)
from ..models.add_record_type_relationship_request_update_behavior import AddRecordTypeRelationshipRequestUpdateBehavior
from ..types import UNSET, Unset

T = TypeVar("T", bound="AddRecordTypeRelationshipRequest")


@_attrs_define
class AddRecordTypeRelationshipRequest:
    """Request body for adding a relationship to a record type

    Attributes:
        relationship_name (str): Name of the relationship (used in expressions) Example: orders.
        source_record_type_field_uuid (str): UUID of the field in the source record type Example: customer-id-field-
            uuid.
        target_record_type_field_uuid (str): UUID of the field in the target record type Example: order-customer-id-
            field-uuid.
        target_record_type_uuid (str): UUID of the target record type Example: order-uuid-456.
        relationship_type (AddRecordTypeRelationshipRequestRelationshipType): Type of relationship Example: ONE_TO_MANY.
        version_id (str | Unset): Current version ID for optimistic concurrency control
        update_behavior (AddRecordTypeRelationshipRequestUpdateBehavior | Unset): Whether a write to this record type's
            records also writes the related records. Optional: left out, the relationship gets what the record type designer
            saves when its user chooses nothing (rtd_rr_defineRelationship's defaultUpdateBehaviorForTypeFn) — CASCADING for
            a ONE_TO_MANY from any source field and for a ONE_TO_ONE from this record type's identifier to a field of the
            target that is not its identifier, unless either record type is backed by a view or either joined field is a
            custom field; CASCADING for either of those when the target field is part of a composite primary key;
            NON_CASCADING otherwise, and always for a MANY_TO_ONE. Whether the record types read a database table does not
            change it. A plugin whose /meta `features` lacks relationshipDesignerDefault instead gives a ONE_TO_MANY
            CASCADING and any other type NON_CASCADING. A value is stored only if Appian's record type designer could give
            it (rtd_rr_defineUpdateBehavior), and answered 400 otherwise, naming why: a ONE_TO_MANY may be either, a
            ONE_TO_ONE may cascade only from this record type's identifier to a field of the target that is not its
            identifier, a MANY_TO_ONE never cascades; and the choice exists only between two record types that read a
            database table (RDBMS, Snowflake or Databricks), neither backed by a view, neither joined field a custom field,
            the target field not part of a composite primary key — otherwise the one value the designer gives is the only
            one accepted. A plugin whose /meta `features` lacks relationshipUpdateBehavior ignores this key. Example:
            CASCADING.
    """

    relationship_name: str
    source_record_type_field_uuid: str
    target_record_type_field_uuid: str
    target_record_type_uuid: str
    relationship_type: AddRecordTypeRelationshipRequestRelationshipType
    version_id: str | Unset = UNSET
    update_behavior: AddRecordTypeRelationshipRequestUpdateBehavior | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        relationship_name = self.relationship_name

        source_record_type_field_uuid = self.source_record_type_field_uuid

        target_record_type_field_uuid = self.target_record_type_field_uuid

        target_record_type_uuid = self.target_record_type_uuid

        relationship_type = self.relationship_type.value

        version_id = self.version_id

        update_behavior: str | Unset = UNSET
        if not isinstance(self.update_behavior, Unset):
            update_behavior = self.update_behavior.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "relationshipName": relationship_name,
                "sourceRecordTypeFieldUuid": source_record_type_field_uuid,
                "targetRecordTypeFieldUuid": target_record_type_field_uuid,
                "targetRecordTypeUuid": target_record_type_uuid,
                "relationshipType": relationship_type,
            }
        )
        if version_id is not UNSET:
            field_dict["versionId"] = version_id
        if update_behavior is not UNSET:
            field_dict["updateBehavior"] = update_behavior

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        relationship_name = d.pop("relationshipName")

        source_record_type_field_uuid = d.pop("sourceRecordTypeFieldUuid")

        target_record_type_field_uuid = d.pop("targetRecordTypeFieldUuid")

        target_record_type_uuid = d.pop("targetRecordTypeUuid")

        relationship_type = AddRecordTypeRelationshipRequestRelationshipType(d.pop("relationshipType"))

        version_id = d.pop("versionId", UNSET)

        _update_behavior = d.pop("updateBehavior", UNSET)
        update_behavior: AddRecordTypeRelationshipRequestUpdateBehavior | Unset
        if isinstance(_update_behavior, Unset):
            update_behavior = UNSET
        else:
            update_behavior = AddRecordTypeRelationshipRequestUpdateBehavior(_update_behavior)

        add_record_type_relationship_request = cls(
            relationship_name=relationship_name,
            source_record_type_field_uuid=source_record_type_field_uuid,
            target_record_type_field_uuid=target_record_type_field_uuid,
            target_record_type_uuid=target_record_type_uuid,
            relationship_type=relationship_type,
            version_id=version_id,
            update_behavior=update_behavior,
        )

        return add_record_type_relationship_request
