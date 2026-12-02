from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.process_instance_details_status import ProcessInstanceDetailsStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.process_instance_details_variables import ProcessInstanceDetailsVariables


T = TypeVar("T", bound="ProcessInstanceDetails")


@_attrs_define
class ProcessInstanceDetails:
    """Full details of a single runtime process instance, including runtime variables.

    Attributes:
        process_id (int): The runtime process instance id.
        name (str | Unset): The process instance name.
        status (ProcessInstanceDetailsStatus | Unset): Process status: ACTIVE, COMPLETED, PAUSED, CANCELLED,
            PAUSED_BY_EXCEPTION, or UNKNOWN.
        status_name (None | str | Unset): Platform-provided human-readable status label.
        initiator (None | str | Unset): Username of the user who started the process.
        priority (None | str | Unset): The process priority name.
        process_model_id (int | None | Unset): The id of the process model this instance was started from.
        process_model_name (None | str | Unset): Name of the process model this instance was started from.
        process_model_version (None | str | Unset): The process model version this instance is running.
        start_time (datetime.datetime | None | Unset): ISO-8601 start timestamp.
        end_time (datetime.datetime | None | Unset): ISO-8601 end timestamp; null while the process is still active.
        deadline (datetime.datetime | None | Unset): ISO-8601 deadline timestamp.
        elapsed_milliseconds (int | None | Unset): Milliseconds elapsed since the process started.
        current_task_count (int | None | Unset): Number of active tasks.
        completed_task_count (int | None | Unset): Number of completed tasks.
        parent_id (int | None | Unset): The parent process instance id; null for a top-level process.
        timezone (None | str | Unset): The timezone id associated with the process.
        locked_by (None | str | Unset): Username of the user currently editing the process; null if unlocked.
        error (None | str | Unset): Description of the exception the process is paused by; null when healthy.
        variables (ProcessInstanceDetailsVariables | Unset): Current runtime process-variable values keyed by variable
            name.
    """

    process_id: int
    name: str | Unset = UNSET
    status: ProcessInstanceDetailsStatus | Unset = UNSET
    status_name: None | str | Unset = UNSET
    initiator: None | str | Unset = UNSET
    priority: None | str | Unset = UNSET
    process_model_id: int | None | Unset = UNSET
    process_model_name: None | str | Unset = UNSET
    process_model_version: None | str | Unset = UNSET
    start_time: datetime.datetime | None | Unset = UNSET
    end_time: datetime.datetime | None | Unset = UNSET
    deadline: datetime.datetime | None | Unset = UNSET
    elapsed_milliseconds: int | None | Unset = UNSET
    current_task_count: int | None | Unset = UNSET
    completed_task_count: int | None | Unset = UNSET
    parent_id: int | None | Unset = UNSET
    timezone: None | str | Unset = UNSET
    locked_by: None | str | Unset = UNSET
    error: None | str | Unset = UNSET
    variables: ProcessInstanceDetailsVariables | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        process_id = self.process_id

        name = self.name

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        status_name: None | str | Unset
        if isinstance(self.status_name, Unset):
            status_name = UNSET
        else:
            status_name = self.status_name

        initiator: None | str | Unset
        if isinstance(self.initiator, Unset):
            initiator = UNSET
        else:
            initiator = self.initiator

        priority: None | str | Unset
        if isinstance(self.priority, Unset):
            priority = UNSET
        else:
            priority = self.priority

        process_model_id: int | None | Unset
        if isinstance(self.process_model_id, Unset):
            process_model_id = UNSET
        else:
            process_model_id = self.process_model_id

        process_model_name: None | str | Unset
        if isinstance(self.process_model_name, Unset):
            process_model_name = UNSET
        else:
            process_model_name = self.process_model_name

        process_model_version: None | str | Unset
        if isinstance(self.process_model_version, Unset):
            process_model_version = UNSET
        else:
            process_model_version = self.process_model_version

        start_time: None | str | Unset
        if isinstance(self.start_time, Unset):
            start_time = UNSET
        elif isinstance(self.start_time, datetime.datetime):
            start_time = self.start_time.isoformat()
        else:
            start_time = self.start_time

        end_time: None | str | Unset
        if isinstance(self.end_time, Unset):
            end_time = UNSET
        elif isinstance(self.end_time, datetime.datetime):
            end_time = self.end_time.isoformat()
        else:
            end_time = self.end_time

        deadline: None | str | Unset
        if isinstance(self.deadline, Unset):
            deadline = UNSET
        elif isinstance(self.deadline, datetime.datetime):
            deadline = self.deadline.isoformat()
        else:
            deadline = self.deadline

        elapsed_milliseconds: int | None | Unset
        if isinstance(self.elapsed_milliseconds, Unset):
            elapsed_milliseconds = UNSET
        else:
            elapsed_milliseconds = self.elapsed_milliseconds

        current_task_count: int | None | Unset
        if isinstance(self.current_task_count, Unset):
            current_task_count = UNSET
        else:
            current_task_count = self.current_task_count

        completed_task_count: int | None | Unset
        if isinstance(self.completed_task_count, Unset):
            completed_task_count = UNSET
        else:
            completed_task_count = self.completed_task_count

        parent_id: int | None | Unset
        if isinstance(self.parent_id, Unset):
            parent_id = UNSET
        else:
            parent_id = self.parent_id

        timezone: None | str | Unset
        if isinstance(self.timezone, Unset):
            timezone = UNSET
        else:
            timezone = self.timezone

        locked_by: None | str | Unset
        if isinstance(self.locked_by, Unset):
            locked_by = UNSET
        else:
            locked_by = self.locked_by

        error: None | str | Unset
        if isinstance(self.error, Unset):
            error = UNSET
        else:
            error = self.error

        variables: dict[str, Any] | Unset = UNSET
        if not isinstance(self.variables, Unset):
            variables = self.variables.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "processId": process_id,
            }
        )
        if name is not UNSET:
            field_dict["name"] = name
        if status is not UNSET:
            field_dict["status"] = status
        if status_name is not UNSET:
            field_dict["statusName"] = status_name
        if initiator is not UNSET:
            field_dict["initiator"] = initiator
        if priority is not UNSET:
            field_dict["priority"] = priority
        if process_model_id is not UNSET:
            field_dict["processModelId"] = process_model_id
        if process_model_name is not UNSET:
            field_dict["processModelName"] = process_model_name
        if process_model_version is not UNSET:
            field_dict["processModelVersion"] = process_model_version
        if start_time is not UNSET:
            field_dict["startTime"] = start_time
        if end_time is not UNSET:
            field_dict["endTime"] = end_time
        if deadline is not UNSET:
            field_dict["deadline"] = deadline
        if elapsed_milliseconds is not UNSET:
            field_dict["elapsedMilliseconds"] = elapsed_milliseconds
        if current_task_count is not UNSET:
            field_dict["currentTaskCount"] = current_task_count
        if completed_task_count is not UNSET:
            field_dict["completedTaskCount"] = completed_task_count
        if parent_id is not UNSET:
            field_dict["parentId"] = parent_id
        if timezone is not UNSET:
            field_dict["timezone"] = timezone
        if locked_by is not UNSET:
            field_dict["lockedBy"] = locked_by
        if error is not UNSET:
            field_dict["error"] = error
        if variables is not UNSET:
            field_dict["variables"] = variables

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.process_instance_details_variables import ProcessInstanceDetailsVariables  # noqa: PLC0415

        d = dict(src_dict)
        process_id = d.pop("processId")

        name = d.pop("name", UNSET)

        _status = d.pop("status", UNSET)
        status: ProcessInstanceDetailsStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = ProcessInstanceDetailsStatus(_status)

        def _parse_status_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status_name = _parse_status_name(d.pop("statusName", UNSET))

        def _parse_initiator(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        initiator = _parse_initiator(d.pop("initiator", UNSET))

        def _parse_priority(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        priority = _parse_priority(d.pop("priority", UNSET))

        def _parse_process_model_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        process_model_id = _parse_process_model_id(d.pop("processModelId", UNSET))

        def _parse_process_model_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        process_model_name = _parse_process_model_name(d.pop("processModelName", UNSET))

        def _parse_process_model_version(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        process_model_version = _parse_process_model_version(d.pop("processModelVersion", UNSET))

        def _parse_start_time(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                start_time_type_0 = datetime.datetime.fromisoformat(data)

                return start_time_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        start_time = _parse_start_time(d.pop("startTime", UNSET))

        def _parse_end_time(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                end_time_type_0 = datetime.datetime.fromisoformat(data)

                return end_time_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        end_time = _parse_end_time(d.pop("endTime", UNSET))

        def _parse_deadline(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                deadline_type_0 = datetime.datetime.fromisoformat(data)

                return deadline_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        deadline = _parse_deadline(d.pop("deadline", UNSET))

        def _parse_elapsed_milliseconds(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        elapsed_milliseconds = _parse_elapsed_milliseconds(d.pop("elapsedMilliseconds", UNSET))

        def _parse_current_task_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        current_task_count = _parse_current_task_count(d.pop("currentTaskCount", UNSET))

        def _parse_completed_task_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        completed_task_count = _parse_completed_task_count(d.pop("completedTaskCount", UNSET))

        def _parse_parent_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        parent_id = _parse_parent_id(d.pop("parentId", UNSET))

        def _parse_timezone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        timezone = _parse_timezone(d.pop("timezone", UNSET))

        def _parse_locked_by(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        locked_by = _parse_locked_by(d.pop("lockedBy", UNSET))

        def _parse_error(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        error = _parse_error(d.pop("error", UNSET))

        _variables = d.pop("variables", UNSET)
        variables: ProcessInstanceDetailsVariables | Unset
        if isinstance(_variables, Unset):
            variables = UNSET
        else:
            variables = ProcessInstanceDetailsVariables.from_dict(_variables)

        process_instance_details = cls(
            process_id=process_id,
            name=name,
            status=status,
            status_name=status_name,
            initiator=initiator,
            priority=priority,
            process_model_id=process_model_id,
            process_model_name=process_model_name,
            process_model_version=process_model_version,
            start_time=start_time,
            end_time=end_time,
            deadline=deadline,
            elapsed_milliseconds=elapsed_milliseconds,
            current_task_count=current_task_count,
            completed_task_count=completed_task_count,
            parent_id=parent_id,
            timezone=timezone,
            locked_by=locked_by,
            error=error,
            variables=variables,
        )

        process_instance_details.additional_properties = d
        return process_instance_details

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
