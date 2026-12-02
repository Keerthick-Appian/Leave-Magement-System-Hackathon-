from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.report_time_filter_config_time_range_period import ReportTimeFilterConfigTimeRangePeriod
from ..types import UNSET, Unset

T = TypeVar("T", bound="ReportTimeFilterConfig")


@_attrs_define
class ReportTimeFilterConfig:
    """Configuration for the time range filter displayed above the report.

    Attributes:
        show_time_range_filter (bool): Whether to display the time range filter control above the report.
        time_range_period (ReportTimeFilterConfigTimeRangePeriod | Unset): The time range period selection. Required
            when showTimeRangeFilter is true.
        time_range_start (datetime.datetime | Unset): Optional default start of the custom date range (ISO 8601). Only
            valid when timeRangePeriod is CUSTOM.
        time_range_end (datetime.datetime | Unset): Optional default end of the custom date range (ISO 8601). Only valid
            when timeRangePeriod is CUSTOM.
    """

    show_time_range_filter: bool
    time_range_period: ReportTimeFilterConfigTimeRangePeriod | Unset = UNSET
    time_range_start: datetime.datetime | Unset = UNSET
    time_range_end: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        show_time_range_filter = self.show_time_range_filter

        time_range_period: str | Unset = UNSET
        if not isinstance(self.time_range_period, Unset):
            time_range_period = self.time_range_period.value

        time_range_start: str | Unset = UNSET
        if not isinstance(self.time_range_start, Unset):
            time_range_start = self.time_range_start.isoformat()

        time_range_end: str | Unset = UNSET
        if not isinstance(self.time_range_end, Unset):
            time_range_end = self.time_range_end.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "showTimeRangeFilter": show_time_range_filter,
            }
        )
        if time_range_period is not UNSET:
            field_dict["timeRangePeriod"] = time_range_period
        if time_range_start is not UNSET:
            field_dict["timeRangeStart"] = time_range_start
        if time_range_end is not UNSET:
            field_dict["timeRangeEnd"] = time_range_end

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        show_time_range_filter = d.pop("showTimeRangeFilter")

        _time_range_period = d.pop("timeRangePeriod", UNSET)
        time_range_period: ReportTimeFilterConfigTimeRangePeriod | Unset
        if isinstance(_time_range_period, Unset):
            time_range_period = UNSET
        else:
            time_range_period = ReportTimeFilterConfigTimeRangePeriod(_time_range_period)

        _time_range_start = d.pop("timeRangeStart", UNSET)
        time_range_start: datetime.datetime | Unset
        if isinstance(_time_range_start, Unset):
            time_range_start = UNSET
        else:
            time_range_start = datetime.datetime.fromisoformat(_time_range_start)

        _time_range_end = d.pop("timeRangeEnd", UNSET)
        time_range_end: datetime.datetime | Unset
        if isinstance(_time_range_end, Unset):
            time_range_end = UNSET
        else:
            time_range_end = datetime.datetime.fromisoformat(_time_range_end)

        report_time_filter_config = cls(
            show_time_range_filter=show_time_range_filter,
            time_range_period=time_range_period,
            time_range_start=time_range_start,
            time_range_end=time_range_end,
        )

        report_time_filter_config.additional_properties = d
        return report_time_filter_config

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
