from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.checkpoint_object_type import CheckpointObjectType
from ..models.checkpoint_restore_result_status import CheckpointRestoreResultStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="CheckpointRestoreResult")


@_attrs_define
class CheckpointRestoreResult:
    """The restore outcome for a single design object.

    Attributes:
        object_type (CheckpointObjectType): The type of design object that can be included in a checkpoint.
            Limited to object types that support version IDs.
        appian_id (str): The Appian identifier or UUID of the design object.
        status (CheckpointRestoreResultStatus): Whether the restore succeeded, failed, or was skipped for this object.
            SKIPPED indicates the object is already at the checkpointed version.
        error (None | str | Unset): Error message if the restore failed for this object (e.g., object deleted, version
            not found, permission denied).
    """

    object_type: CheckpointObjectType
    appian_id: str
    status: CheckpointRestoreResultStatus
    error: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_type = self.object_type.value

        appian_id = self.appian_id

        status = self.status.value

        error: None | str | Unset
        if isinstance(self.error, Unset):
            error = UNSET
        else:
            error = self.error

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "objectType": object_type,
                "appianId": appian_id,
                "status": status,
            }
        )
        if error is not UNSET:
            field_dict["error"] = error

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        object_type = CheckpointObjectType(d.pop("objectType"))

        appian_id = d.pop("appianId")

        status = CheckpointRestoreResultStatus(d.pop("status"))

        def _parse_error(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        error = _parse_error(d.pop("error", UNSET))

        checkpoint_restore_result = cls(
            object_type=object_type,
            appian_id=appian_id,
            status=status,
            error=error,
        )

        checkpoint_restore_result.additional_properties = d
        return checkpoint_restore_result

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
