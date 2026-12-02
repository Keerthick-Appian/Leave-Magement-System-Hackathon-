from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.update_record_type_relationship_request_relationship_type import (
    UpdateRecordTypeRelationshipRequestRelationshipType,
)
from ..models.update_record_type_relationship_request_update_behavior import (
    UpdateRecordTypeRelationshipRequestUpdateBehavior,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateRecordTypeRelationshipRequest")


@_attrs_define
class UpdateRecordTypeRelationshipRequest:
    """Request body for updating a relationship on a record type. Only provided fields are changed.

    Attributes:
        version_id (str | Unset): Current version ID for optimistic concurrency control
        relationship_name (str | Unset): Name of the relationship (used in expressions) Example: orders.
        source_record_type_field_uuid (str | Unset): UUID of the field in the source record type Example: customer-id-
            field-uuid.
        target_record_type_field_uuid (str | Unset): UUID of the field in the target record type Example: order-
            customer-id-field-uuid.
        target_record_type_uuid (str | Unset): UUID of the target record type Example: order-uuid-456.
        relationship_type (UpdateRecordTypeRelationshipRequestRelationshipType | Unset): Type of relationship Example:
            ONE_TO_MANY.
        update_behavior (UpdateRecordTypeRelationshipRequestUpdateBehavior | Unset): Whether a write to this record
            type's records also writes the related records, under the same rules as on create. Checked when it differs from
            the stored value or the request changes the relationship's type, fields or target; the stored value on an
            unchanged join is accepted as it is. Left out, the stored value is kept on an unchanged join; a request that
            changes the type, fields or target gets what the record type designer's edit would leave: the stored value while
            the type is unchanged, the relationship is a ONE_TO_ONE or ONE_TO_MANY onto a target field that is neither the
            target's identifier nor in a composite key, and the value is still allowed — the designer's default (see
            AddRecordTypeRelationshipRequest) otherwise. A plugin whose /meta `features` lacks relationshipDesignerDefault
            instead sets a changed type's default as CASCADING for ONE_TO_MANY and NON_CASCADING otherwise. Example:
            NON_CASCADING.
    """

    version_id: str | Unset = UNSET
    relationship_name: str | Unset = UNSET
    source_record_type_field_uuid: str | Unset = UNSET
    target_record_type_field_uuid: str | Unset = UNSET
    target_record_type_uuid: str | Unset = UNSET
    relationship_type: UpdateRecordTypeRelationshipRequestRelationshipType | Unset = UNSET
    update_behavior: UpdateRecordTypeRelationshipRequestUpdateBehavior | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        version_id = self.version_id

        relationship_name = self.relationship_name

        source_record_type_field_uuid = self.source_record_type_field_uuid

        target_record_type_field_uuid = self.target_record_type_field_uuid

        target_record_type_uuid = self.target_record_type_uuid

        relationship_type: str | Unset = UNSET
        if not isinstance(self.relationship_type, Unset):
            relationship_type = self.relationship_type.value

        update_behavior: str | Unset = UNSET
        if not isinstance(self.update_behavior, Unset):
            update_behavior = self.update_behavior.value

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if version_id is not UNSET:
            field_dict["versionId"] = version_id
        if relationship_name is not UNSET:
            field_dict["relationshipName"] = relationship_name
        if source_record_type_field_uuid is not UNSET:
            field_dict["sourceRecordTypeFieldUuid"] = source_record_type_field_uuid
        if target_record_type_field_uuid is not UNSET:
            field_dict["targetRecordTypeFieldUuid"] = target_record_type_field_uuid
        if target_record_type_uuid is not UNSET:
            field_dict["targetRecordTypeUuid"] = target_record_type_uuid
        if relationship_type is not UNSET:
            field_dict["relationshipType"] = relationship_type
        if update_behavior is not UNSET:
            field_dict["updateBehavior"] = update_behavior

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        version_id = d.pop("versionId", UNSET)

        relationship_name = d.pop("relationshipName", UNSET)

        source_record_type_field_uuid = d.pop("sourceRecordTypeFieldUuid", UNSET)

        target_record_type_field_uuid = d.pop("targetRecordTypeFieldUuid", UNSET)

        target_record_type_uuid = d.pop("targetRecordTypeUuid", UNSET)

        _relationship_type = d.pop("relationshipType", UNSET)
        relationship_type: UpdateRecordTypeRelationshipRequestRelationshipType | Unset
        if isinstance(_relationship_type, Unset):
            relationship_type = UNSET
        else:
            relationship_type = UpdateRecordTypeRelationshipRequestRelationshipType(_relationship_type)

        _update_behavior = d.pop("updateBehavior", UNSET)
        update_behavior: UpdateRecordTypeRelationshipRequestUpdateBehavior | Unset
        if isinstance(_update_behavior, Unset):
            update_behavior = UNSET
        else:
            update_behavior = UpdateRecordTypeRelationshipRequestUpdateBehavior(_update_behavior)

        update_record_type_relationship_request = cls(
            version_id=version_id,
            relationship_name=relationship_name,
            source_record_type_field_uuid=source_record_type_field_uuid,
            target_record_type_field_uuid=target_record_type_field_uuid,
            target_record_type_uuid=target_record_type_uuid,
            relationship_type=relationship_type,
            update_behavior=update_behavior,
        )

        return update_record_type_relationship_request
