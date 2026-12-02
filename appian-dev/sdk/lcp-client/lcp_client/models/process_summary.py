from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.process_status import ProcessStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="ProcessSummary")


@_attrs_define
class ProcessSummary:
    """Summary view of a process instance, as returned in list responses. Use GET /runtime/processes/{id} for variables and
    error detail.

        Attributes:
            id (str):
            status (ProcessStatus): Lifecycle state of a process instance. Values match the state names shown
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
            has_errors (bool): Whether the process has unresolved errors. Independent of status — a process can be
                completed, canceled, or stopped and still have unresolved errors.
            name (None | str | Unset): Name of the process instance.
            process_model_appian_id (None | str | Unset): Identifier of the process model this instance was started from.
                Null when the model has been deleted or is not accessible to the caller.
            initiator (None | str | Unset): Username of the user who started the process.
            created_at (datetime.datetime | Unset):
            started_at (datetime.datetime | None | Unset): When process execution began. Currently equivalent to createdAt,
                because the platform does not record a start timestamp distinct from the creation timestamp. Do not rely on this
                field differing from createdAt.
            completed_at (datetime.datetime | None | Unset):
    """

    id: str
    status: ProcessStatus
    has_errors: bool
    name: None | str | Unset = UNSET
    process_model_appian_id: None | str | Unset = UNSET
    initiator: None | str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    started_at: datetime.datetime | None | Unset = UNSET
    completed_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        status = self.status.value

        has_errors = self.has_errors

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        process_model_appian_id: None | str | Unset
        if isinstance(self.process_model_appian_id, Unset):
            process_model_appian_id = UNSET
        else:
            process_model_appian_id = self.process_model_appian_id

        initiator: None | str | Unset
        if isinstance(self.initiator, Unset):
            initiator = UNSET
        else:
            initiator = self.initiator

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        started_at: None | str | Unset
        if isinstance(self.started_at, Unset):
            started_at = UNSET
        elif isinstance(self.started_at, datetime.datetime):
            started_at = self.started_at.isoformat()
        else:
            started_at = self.started_at

        completed_at: None | str | Unset
        if isinstance(self.completed_at, Unset):
            completed_at = UNSET
        elif isinstance(self.completed_at, datetime.datetime):
            completed_at = self.completed_at.isoformat()
        else:
            completed_at = self.completed_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "status": status,
                "hasErrors": has_errors,
            }
        )
        if name is not UNSET:
            field_dict["name"] = name
        if process_model_appian_id is not UNSET:
            field_dict["processModelAppianId"] = process_model_appian_id
        if initiator is not UNSET:
            field_dict["initiator"] = initiator
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if started_at is not UNSET:
            field_dict["startedAt"] = started_at
        if completed_at is not UNSET:
            field_dict["completedAt"] = completed_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        status = ProcessStatus(d.pop("status"))

        has_errors = d.pop("hasErrors")

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_process_model_appian_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        process_model_appian_id = _parse_process_model_appian_id(d.pop("processModelAppianId", UNSET))

        def _parse_initiator(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        initiator = _parse_initiator(d.pop("initiator", UNSET))

        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)

        def _parse_started_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                started_at_type_0 = datetime.datetime.fromisoformat(data)

                return started_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        started_at = _parse_started_at(d.pop("startedAt", UNSET))

        def _parse_completed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                completed_at_type_0 = datetime.datetime.fromisoformat(data)

                return completed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        completed_at = _parse_completed_at(d.pop("completedAt", UNSET))

        process_summary = cls(
            id=id,
            status=status,
            has_errors=has_errors,
            name=name,
            process_model_appian_id=process_model_appian_id,
            initiator=initiator,
            created_at=created_at,
            started_at=started_at,
            completed_at=completed_at,
        )

        process_summary.additional_properties = d
        return process_summary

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
