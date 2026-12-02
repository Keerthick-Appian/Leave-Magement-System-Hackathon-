from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.process_status import ProcessStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="ProcessStartResult")


@_attrs_define
class ProcessStartResult:
    """
    Attributes:
        id (int): Process instance ID
        process_model_appian_id (str):
        status (ProcessStatus | Unset): Lifecycle state of a process instance. Values match the state names shown
            in the designer's process monitoring views.

            Whether a process has unresolved errors is independent of its state — a
            process can be completed, canceled, or stopped and still have errors. See
            the hasErrors field.

            - QUEUED              — Enqueued but not yet picked up for execution. Shown
                                    as "Queued". Distinguishes a process that has not
                                    started from one that has finished and had its data
                                    removed.
            - ACTIVE              — Executing. Shown as "Active". Replaces RUNNING from
                                    API versions 2026-07-17 and earlier.
            - TERMINATING         — Ending, but the end node has not completed. Shown as
                                    "Terminating" or "Active - Pending Cancel".
            - PAUSED              — Deliberately paused. Will not progress until
                                    resumed. Shown as "Paused".
            - PAUSED_BY_EXCEPTION — Paused by the engine because of an exception. Shown
                                    as "Paused by Exception". May resume once the cause
                                    is resolved. Replaces FAILED from API versions
                                    2026-07-17 and earlier.
            - COMPLETED           — Finished successfully. Shown as "Completed".
            - STOPPED             — Ended without completing and is no longer active.
                                    Shown as "Stopped".
            - CANCELED            — Cancelled and cannot be resumed. Shown as
                                    "Canceled". Also covers processes that ended
                                    because a parent process ended ("Unfinished").
                                    Replaces CANCELLED from API versions 2026-07-17
                                    and earlier.

            This list is not exhaustive of platform process states, and additional
            values may be introduced in future API versions. Clients SHOULD tolerate
            unknown values.
        created_at (datetime.datetime | Unset):
    """

    id: int
    process_model_appian_id: str
    status: ProcessStatus | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        process_model_appian_id = self.process_model_appian_id

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "processModelAppianId": process_model_appian_id,
            }
        )
        if status is not UNSET:
            field_dict["status"] = status
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        process_model_appian_id = d.pop("processModelAppianId")

        _status = d.pop("status", UNSET)
        status: ProcessStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = ProcessStatus(_status)

        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)

        process_start_result = cls(
            id=id,
            process_model_appian_id=process_model_appian_id,
            status=status,
            created_at=created_at,
        )

        process_start_result.additional_properties = d
        return process_start_result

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
