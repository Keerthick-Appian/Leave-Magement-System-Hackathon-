from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.checkpoint_object_status import CheckpointObjectStatus
from ..models.checkpoint_object_type import CheckpointObjectType
from ..types import UNSET, Unset

T = TypeVar("T", bound="CheckpointObjectDetail")


@_attrs_define
class CheckpointObjectDetail:
    """Detailed status of a single object within a checkpoint, including whether it
    has been modified since the checkpoint was created and whether it still exists.

        Attributes:
            object_type (CheckpointObjectType): The type of design object that can be included in a checkpoint.
                Limited to object types that support version IDs.
            appian_id (str): The Appian identifier or UUID of the design object.
            object_status (CheckpointObjectStatus): Whether the underlying design object is accessible.
                - `EXISTS` — The object still exists and can be inspected or restored.
                - `INACCESSIBLE` — The object was deleted or the user's permissions were revoked. It cannot be restored.
            checkpointed_version_id (str): The version ID that was recorded when the checkpoint was created.
            modified (bool): True if the object's current version differs from the checkpointed version.
                Always true when objectStatus is INACCESSIBLE.
            name (None | str | Unset): Display name of the design object. Null if the object has been deleted.
            current_version_id (None | str | Unset): The version ID the object is at right now. Null if the object has been
                deleted.
                Compare with checkpointedVersionId to determine if it has been changed.
            last_modified_by (None | str | Unset): Username or identifier of the last user who saved this object. Null if
                the
                object has not been modified since the checkpoint.
            last_modified_at (datetime.datetime | None | Unset): Timestamp of the last modification. Null if the object has
                not been modified.
    """

    object_type: CheckpointObjectType
    appian_id: str
    object_status: CheckpointObjectStatus
    checkpointed_version_id: str
    modified: bool
    name: None | str | Unset = UNSET
    current_version_id: None | str | Unset = UNSET
    last_modified_by: None | str | Unset = UNSET
    last_modified_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_type = self.object_type.value

        appian_id = self.appian_id

        object_status = self.object_status.value

        checkpointed_version_id = self.checkpointed_version_id

        modified = self.modified

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        current_version_id: None | str | Unset
        if isinstance(self.current_version_id, Unset):
            current_version_id = UNSET
        else:
            current_version_id = self.current_version_id

        last_modified_by: None | str | Unset
        if isinstance(self.last_modified_by, Unset):
            last_modified_by = UNSET
        else:
            last_modified_by = self.last_modified_by

        last_modified_at: None | str | Unset
        if isinstance(self.last_modified_at, Unset):
            last_modified_at = UNSET
        elif isinstance(self.last_modified_at, datetime.datetime):
            last_modified_at = self.last_modified_at.isoformat()
        else:
            last_modified_at = self.last_modified_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "objectType": object_type,
                "appianId": appian_id,
                "objectStatus": object_status,
                "checkpointedVersionId": checkpointed_version_id,
                "modified": modified,
            }
        )
        if name is not UNSET:
            field_dict["name"] = name
        if current_version_id is not UNSET:
            field_dict["currentVersionId"] = current_version_id
        if last_modified_by is not UNSET:
            field_dict["lastModifiedBy"] = last_modified_by
        if last_modified_at is not UNSET:
            field_dict["lastModifiedAt"] = last_modified_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        object_type = CheckpointObjectType(d.pop("objectType"))

        appian_id = d.pop("appianId")

        object_status = CheckpointObjectStatus(d.pop("objectStatus"))

        checkpointed_version_id = d.pop("checkpointedVersionId")

        modified = d.pop("modified")

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_current_version_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        current_version_id = _parse_current_version_id(d.pop("currentVersionId", UNSET))

        def _parse_last_modified_by(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        last_modified_by = _parse_last_modified_by(d.pop("lastModifiedBy", UNSET))

        def _parse_last_modified_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_modified_at_type_0 = datetime.datetime.fromisoformat(data)

                return last_modified_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_modified_at = _parse_last_modified_at(d.pop("lastModifiedAt", UNSET))

        checkpoint_object_detail = cls(
            object_type=object_type,
            appian_id=appian_id,
            object_status=object_status,
            checkpointed_version_id=checkpointed_version_id,
            modified=modified,
            name=name,
            current_version_id=current_version_id,
            last_modified_by=last_modified_by,
            last_modified_at=last_modified_at,
        )

        checkpoint_object_detail.additional_properties = d
        return checkpoint_object_detail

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
