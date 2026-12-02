from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="TaskSummary")


@_attrs_define
class TaskSummary:
    """Summary information about an Appian task assigned to the current user.

    Attributes:
        id (int | Unset): The numeric task ID
        display_name (str | Unset): Display name of the task
        status (str | Unset): Current status of the task (e.g., assigned, accepted)
        priority (str | Unset): Priority level of the task (e.g., NORMAL, HIGH, URGENT)
        process_id (int | Unset): The numeric ID of the process instance this task belongs to
        process_name (str | Unset): Name of the originating process model
        assigned_time (datetime.datetime | Unset): ISO 8601 timestamp when the task was assigned
    """

    id: int | Unset = UNSET
    display_name: str | Unset = UNSET
    status: str | Unset = UNSET
    priority: str | Unset = UNSET
    process_id: int | Unset = UNSET
    process_name: str | Unset = UNSET
    assigned_time: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        display_name = self.display_name

        status = self.status

        priority = self.priority

        process_id = self.process_id

        process_name = self.process_name

        assigned_time: str | Unset = UNSET
        if not isinstance(self.assigned_time, Unset):
            assigned_time = self.assigned_time.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if display_name is not UNSET:
            field_dict["displayName"] = display_name
        if status is not UNSET:
            field_dict["status"] = status
        if priority is not UNSET:
            field_dict["priority"] = priority
        if process_id is not UNSET:
            field_dict["processId"] = process_id
        if process_name is not UNSET:
            field_dict["processName"] = process_name
        if assigned_time is not UNSET:
            field_dict["assignedTime"] = assigned_time

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        display_name = d.pop("displayName", UNSET)

        status = d.pop("status", UNSET)

        priority = d.pop("priority", UNSET)

        process_id = d.pop("processId", UNSET)

        process_name = d.pop("processName", UNSET)

        _assigned_time = d.pop("assignedTime", UNSET)
        assigned_time: datetime.datetime | Unset
        if isinstance(_assigned_time, Unset):
            assigned_time = UNSET
        else:
            assigned_time = datetime.datetime.fromisoformat(_assigned_time)

        task_summary = cls(
            id=id,
            display_name=display_name,
            status=status,
            priority=priority,
            process_id=process_id,
            process_name=process_name,
            assigned_time=assigned_time,
        )

        task_summary.additional_properties = d
        return task_summary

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
