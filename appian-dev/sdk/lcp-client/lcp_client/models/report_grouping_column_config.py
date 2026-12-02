from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.report_grouping_column_config_grouping_interval import ReportGroupingColumnConfigGroupingInterval
from ..types import UNSET, Unset

T = TypeVar("T", bound="ReportGroupingColumnConfig")


@_attrs_define
class ReportGroupingColumnConfig:
    """Grouping dimension for chart visualizations.

    Attributes:
        column_type (str):
        grouping_interval (ReportGroupingColumnConfigGroupingInterval | Unset): Time-based grouping interval for date
            columns.
            - MONTH, YEAR, HOUR, MINUTE: Group by calendar unit (numeric output, e.g. "3" for March)
            - MONTH_TEXT, MONTH_SHORT_TEXT: Group by month+year with text labels ("March 2021" / "Mar 2021")
            - MONTH_DATE: Group by month as a date value (first of month, e.g. 3/1/2021)
            - MONTH_OF_YEAR, MONTH_OF_YEAR_TEXT, MONTH_OF_YEAR_SHORT_TEXT: Group by month ignoring year (1–12 / "March" /
            "Mar")
            - DATE, DATE_TEXT, DATE_SHORT_TEXT: Group by calendar date (3/12/2021 / "March 12, 2021" / "Mar 12, 2021")
            - DAY_OF_MONTH: Group by day of month (1–31)
            - HOUR_OF_DAY: Group by hour of day (0–23)
            - MINUTE_OF_HOUR: Group by minute of hour (0–59)
            - AUTO: Server selects appropriate interval based on data range
    """

    column_type: str
    grouping_interval: ReportGroupingColumnConfigGroupingInterval | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        column_type = self.column_type

        grouping_interval: str | Unset = UNSET
        if not isinstance(self.grouping_interval, Unset):
            grouping_interval = self.grouping_interval.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "columnType": column_type,
            }
        )
        if grouping_interval is not UNSET:
            field_dict["groupingInterval"] = grouping_interval

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        column_type = d.pop("columnType")

        _grouping_interval = d.pop("groupingInterval", UNSET)
        grouping_interval: ReportGroupingColumnConfigGroupingInterval | Unset
        if isinstance(_grouping_interval, Unset):
            grouping_interval = UNSET
        else:
            grouping_interval = ReportGroupingColumnConfigGroupingInterval(_grouping_interval)

        report_grouping_column_config = cls(
            column_type=column_type,
            grouping_interval=grouping_interval,
        )

        report_grouping_column_config.additional_properties = d
        return report_grouping_column_config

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
