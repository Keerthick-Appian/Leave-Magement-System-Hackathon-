from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ProcessMiningCaseDurations")


@_attrs_define
class ProcessMiningCaseDurations:
    """
    Attributes:
        start (datetime.datetime | Unset):
        end (datetime.datetime | Unset):
        duration_ms (int | Unset):
        event_duration_ms (int | Unset):
        waiting_duration_ms (int | Unset):
    """

    start: datetime.datetime | Unset = UNSET
    end: datetime.datetime | Unset = UNSET
    duration_ms: int | Unset = UNSET
    event_duration_ms: int | Unset = UNSET
    waiting_duration_ms: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        start: str | Unset = UNSET
        if not isinstance(self.start, Unset):
            start = self.start.isoformat()

        end: str | Unset = UNSET
        if not isinstance(self.end, Unset):
            end = self.end.isoformat()

        duration_ms = self.duration_ms

        event_duration_ms = self.event_duration_ms

        waiting_duration_ms = self.waiting_duration_ms

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if start is not UNSET:
            field_dict["start"] = start
        if end is not UNSET:
            field_dict["end"] = end
        if duration_ms is not UNSET:
            field_dict["durationMs"] = duration_ms
        if event_duration_ms is not UNSET:
            field_dict["eventDurationMs"] = event_duration_ms
        if waiting_duration_ms is not UNSET:
            field_dict["waitingDurationMs"] = waiting_duration_ms

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _start = d.pop("start", UNSET)
        start: datetime.datetime | Unset
        if isinstance(_start, Unset):
            start = UNSET
        else:
            start = datetime.datetime.fromisoformat(_start)

        _end = d.pop("end", UNSET)
        end: datetime.datetime | Unset
        if isinstance(_end, Unset):
            end = UNSET
        else:
            end = datetime.datetime.fromisoformat(_end)

        duration_ms = d.pop("durationMs", UNSET)

        event_duration_ms = d.pop("eventDurationMs", UNSET)

        waiting_duration_ms = d.pop("waitingDurationMs", UNSET)

        process_mining_case_durations = cls(
            start=start,
            end=end,
            duration_ms=duration_ms,
            event_duration_ms=event_duration_ms,
            waiting_duration_ms=waiting_duration_ms,
        )

        process_mining_case_durations.additional_properties = d
        return process_mining_case_durations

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
