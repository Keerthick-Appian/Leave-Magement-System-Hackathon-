from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.record_type_relationship_relationship_type import RecordTypeRelationshipRelationshipType
from ..models.record_type_relationship_update_behavior import RecordTypeRelationshipUpdateBehavior
from ..types import UNSET, Unset

T = TypeVar("T", bound="RecordTypeRelationship")


@_attrs_define
class RecordTypeRelationship:
    """
    Attributes:
        name (str): Name of the relationship. Only letters and digits are allowed.
        relationship_type (RecordTypeRelationshipRelationshipType): Cardinality of the relationship
        target_record_type_uuid (str): UUID of the related record type
        uuid (str | Unset): Server-generated unique identifier for the relationship
        source_field_uuid (None | str | Unset): UUID of the field on this record type used in the relationship
        target_field_uuid (None | str | Unset): UUID of the field on the target record type used in the relationship
        source_field_name (None | str | Unset): Name of the field on this record type (alternative to sourceFieldUuid,
            resolved at creation time)
        target_field_name (None | str | Unset): Name of the field on the target record type (alternative to
            targetFieldUuid, resolved at creation time)
        update_behavior (RecordTypeRelationshipUpdateBehavior | Unset): Update behavior for this relationship (CASCADING
            means writes to the parent cascade to the related record)
    """

    name: str
    relationship_type: RecordTypeRelationshipRelationshipType
    target_record_type_uuid: str
    uuid: str | Unset = UNSET
    source_field_uuid: None | str | Unset = UNSET
    target_field_uuid: None | str | Unset = UNSET
    source_field_name: None | str | Unset = UNSET
    target_field_name: None | str | Unset = UNSET
    update_behavior: RecordTypeRelationshipUpdateBehavior | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        relationship_type = self.relationship_type.value

        target_record_type_uuid = self.target_record_type_uuid

        uuid = self.uuid

        source_field_uuid: None | str | Unset
        if isinstance(self.source_field_uuid, Unset):
            source_field_uuid = UNSET
        else:
            source_field_uuid = self.source_field_uuid

        target_field_uuid: None | str | Unset
        if isinstance(self.target_field_uuid, Unset):
            target_field_uuid = UNSET
        else:
            target_field_uuid = self.target_field_uuid

        source_field_name: None | str | Unset
        if isinstance(self.source_field_name, Unset):
            source_field_name = UNSET
        else:
            source_field_name = self.source_field_name

        target_field_name: None | str | Unset
        if isinstance(self.target_field_name, Unset):
            target_field_name = UNSET
        else:
            target_field_name = self.target_field_name

        update_behavior: str | Unset = UNSET
        if not isinstance(self.update_behavior, Unset):
            update_behavior = self.update_behavior.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "relationshipType": relationship_type,
                "targetRecordTypeUuid": target_record_type_uuid,
            }
        )
        if uuid is not UNSET:
            field_dict["uuid"] = uuid
        if source_field_uuid is not UNSET:
            field_dict["sourceFieldUuid"] = source_field_uuid
        if target_field_uuid is not UNSET:
            field_dict["targetFieldUuid"] = target_field_uuid
        if source_field_name is not UNSET:
            field_dict["sourceFieldName"] = source_field_name
        if target_field_name is not UNSET:
            field_dict["targetFieldName"] = target_field_name
        if update_behavior is not UNSET:
            field_dict["updateBehavior"] = update_behavior

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        relationship_type = RecordTypeRelationshipRelationshipType(d.pop("relationshipType"))

        target_record_type_uuid = d.pop("targetRecordTypeUuid")

        uuid = d.pop("uuid", UNSET)

        def _parse_source_field_uuid(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        source_field_uuid = _parse_source_field_uuid(d.pop("sourceFieldUuid", UNSET))

        def _parse_target_field_uuid(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        target_field_uuid = _parse_target_field_uuid(d.pop("targetFieldUuid", UNSET))

        def _parse_source_field_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        source_field_name = _parse_source_field_name(d.pop("sourceFieldName", UNSET))

        def _parse_target_field_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        target_field_name = _parse_target_field_name(d.pop("targetFieldName", UNSET))

        _update_behavior = d.pop("updateBehavior", UNSET)
        update_behavior: RecordTypeRelationshipUpdateBehavior | Unset
        if isinstance(_update_behavior, Unset):
            update_behavior = UNSET
        else:
            update_behavior = RecordTypeRelationshipUpdateBehavior(_update_behavior)

        record_type_relationship = cls(
            name=name,
            relationship_type=relationship_type,
            target_record_type_uuid=target_record_type_uuid,
            uuid=uuid,
            source_field_uuid=source_field_uuid,
            target_field_uuid=target_field_uuid,
            source_field_name=source_field_name,
            target_field_name=target_field_name,
            update_behavior=update_behavior,
        )

        return record_type_relationship
