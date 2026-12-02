from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.process_status import ProcessStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.process_instance_errors_type_0_item import ProcessInstanceErrorsType0Item
    from ..models.process_instance_variables import ProcessInstanceVariables


T = TypeVar("T", bound="ProcessInstance")


@_attrs_define
class ProcessInstance:
    """
    Attributes:
        id (str):
        process_model_appian_id (str):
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
        variables (ProcessInstanceVariables | Unset): Process variable values keyed by name (populated when COMPLETED).
            Each value is a TypedValue JSON string.
        created_at (datetime.datetime | Unset):
        started_at (datetime.datetime | None | Unset): When process execution began. Currently equivalent to createdAt,
            because the platform does not record a start timestamp distinct from the creation timestamp. Do not rely on this
            field differing from createdAt.
        completed_at (datetime.datetime | None | Unset):
        errors (list[ProcessInstanceErrorsType0Item] | None | Unset):
    """

    id: str
    process_model_appian_id: str
    status: ProcessStatus
    variables: ProcessInstanceVariables | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    started_at: datetime.datetime | None | Unset = UNSET
    completed_at: datetime.datetime | None | Unset = UNSET
    errors: list[ProcessInstanceErrorsType0Item] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        process_model_appian_id = self.process_model_appian_id

        status = self.status.value

        variables: dict[str, Any] | Unset = UNSET
        if not isinstance(self.variables, Unset):
            variables = self.variables.to_dict()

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

        errors: list[dict[str, Any]] | None | Unset
        if isinstance(self.errors, Unset):
            errors = UNSET
        elif isinstance(self.errors, list):
            errors = []
            for errors_type_0_item_data in self.errors:
                errors_type_0_item = errors_type_0_item_data.to_dict()
                errors.append(errors_type_0_item)

        else:
            errors = self.errors

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "processModelAppianId": process_model_appian_id,
                "status": status,
            }
        )
        if variables is not UNSET:
            field_dict["variables"] = variables
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if started_at is not UNSET:
            field_dict["startedAt"] = started_at
        if completed_at is not UNSET:
            field_dict["completedAt"] = completed_at
        if errors is not UNSET:
            field_dict["errors"] = errors

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.process_instance_errors_type_0_item import ProcessInstanceErrorsType0Item  # noqa: PLC0415
        from ..models.process_instance_variables import ProcessInstanceVariables  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        process_model_appian_id = d.pop("processModelAppianId")

        status = ProcessStatus(d.pop("status"))

        _variables = d.pop("variables", UNSET)
        variables: ProcessInstanceVariables | Unset
        if isinstance(_variables, Unset):
            variables = UNSET
        else:
            variables = ProcessInstanceVariables.from_dict(_variables)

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

        def _parse_errors(data: object) -> list[ProcessInstanceErrorsType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                errors_type_0 = []
                _errors_type_0 = data
                for errors_type_0_item_data in _errors_type_0:
                    errors_type_0_item = ProcessInstanceErrorsType0Item.from_dict(errors_type_0_item_data)

                    errors_type_0.append(errors_type_0_item)

                return errors_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ProcessInstanceErrorsType0Item] | None | Unset, data)

        errors = _parse_errors(d.pop("errors", UNSET))

        process_instance = cls(
            id=id,
            process_model_appian_id=process_model_appian_id,
            status=status,
            variables=variables,
            created_at=created_at,
            started_at=started_at,
            completed_at=completed_at,
            errors=errors,
        )

        process_instance.additional_properties = d
        return process_instance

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
