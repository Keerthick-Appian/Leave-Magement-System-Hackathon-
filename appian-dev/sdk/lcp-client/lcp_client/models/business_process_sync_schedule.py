from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.business_process_sync_schedule_day_of_week import BusinessProcessSyncScheduleDayOfWeek
from ..models.business_process_sync_schedule_frequency import BusinessProcessSyncScheduleFrequency
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.business_process_sync_schedule_time import BusinessProcessSyncScheduleTime


T = TypeVar("T", bound="BusinessProcessSyncSchedule")


@_attrs_define
class BusinessProcessSyncSchedule:
    """Controls how frequently the business process re-syncs data from its source record types.

    Attributes:
        activated (bool): Whether the sync schedule is currently active
        frequency (BusinessProcessSyncScheduleFrequency | Unset): How often to sync. Required when activated is true;
            the server returns 400 if
            activated is true and frequency is not provided. Ignored when activated is false.
        day_of_week (BusinessProcessSyncScheduleDayOfWeek | Unset): Day of week for WEEKLY schedules (e.g., MONDAY,
            TUESDAY)
        schedule_time_value (BusinessProcessSyncScheduleTime | Unset): The time of day at which a scheduled sync runs.
    """

    activated: bool
    frequency: BusinessProcessSyncScheduleFrequency | Unset = UNSET
    day_of_week: BusinessProcessSyncScheduleDayOfWeek | Unset = UNSET
    schedule_time_value: BusinessProcessSyncScheduleTime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        activated = self.activated

        frequency: str | Unset = UNSET
        if not isinstance(self.frequency, Unset):
            frequency = self.frequency.value

        day_of_week: str | Unset = UNSET
        if not isinstance(self.day_of_week, Unset):
            day_of_week = self.day_of_week.value

        schedule_time_value: dict[str, Any] | Unset = UNSET
        if not isinstance(self.schedule_time_value, Unset):
            schedule_time_value = self.schedule_time_value.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "activated": activated,
            }
        )
        if frequency is not UNSET:
            field_dict["frequency"] = frequency
        if day_of_week is not UNSET:
            field_dict["dayOfWeek"] = day_of_week
        if schedule_time_value is not UNSET:
            field_dict["scheduleTimeValue"] = schedule_time_value

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.business_process_sync_schedule_time import BusinessProcessSyncScheduleTime  # noqa: PLC0415

        d = dict(src_dict)
        activated = d.pop("activated")

        _frequency = d.pop("frequency", UNSET)
        frequency: BusinessProcessSyncScheduleFrequency | Unset
        if isinstance(_frequency, Unset):
            frequency = UNSET
        else:
            frequency = BusinessProcessSyncScheduleFrequency(_frequency)

        _day_of_week = d.pop("dayOfWeek", UNSET)
        day_of_week: BusinessProcessSyncScheduleDayOfWeek | Unset
        if isinstance(_day_of_week, Unset):
            day_of_week = UNSET
        else:
            day_of_week = BusinessProcessSyncScheduleDayOfWeek(_day_of_week)

        _schedule_time_value = d.pop("scheduleTimeValue", UNSET)
        schedule_time_value: BusinessProcessSyncScheduleTime | Unset
        if isinstance(_schedule_time_value, Unset):
            schedule_time_value = UNSET
        else:
            schedule_time_value = BusinessProcessSyncScheduleTime.from_dict(_schedule_time_value)

        business_process_sync_schedule = cls(
            activated=activated,
            frequency=frequency,
            day_of_week=day_of_week,
            schedule_time_value=schedule_time_value,
        )

        business_process_sync_schedule.additional_properties = d
        return business_process_sync_schedule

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
