from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="BusinessProcessSyncScheduleTime")


@_attrs_define
class BusinessProcessSyncScheduleTime:
    """The time of day at which a scheduled sync runs.

    Attributes:
        time (str): ISO 8601 partial time (HH:mm), e.g. "14:30". Minutes must be 00, 15, 30, or 45.
        time_zone (str): IANA time zone identifier, e.g. "America/New_York".
    """

    time: str
    time_zone: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        time = self.time

        time_zone = self.time_zone

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "time": time,
                "timeZone": time_zone,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        time = d.pop("time")

        time_zone = d.pop("timeZone")

        business_process_sync_schedule_time = cls(
            time=time,
            time_zone=time_zone,
        )

        business_process_sync_schedule_time.additional_properties = d
        return business_process_sync_schedule_time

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
