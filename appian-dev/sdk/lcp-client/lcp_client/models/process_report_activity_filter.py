from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.process_report_activity_filter_operator import ProcessReportActivityFilterOperator
from ..models.report_process_filter_type import ReportProcessFilterType

T = TypeVar("T", bound="ProcessReportActivityFilter")


@_attrs_define
class ProcessReportActivityFilter:
    """Filter cases by activity presence, start, or end. Use INCLUDES_ALL or DOES_NOT_INCLUDE_ANY to filter by whether
    activities appear anywhere in the case. Use STARTS_WITH_ANY or DOES_NOT_START_WITH_ANY to filter by whether the case
    starts with one of the listed activities. Use ENDS_WITH_ANY or DOES_NOT_END_WITH_ANY to filter by whether the case
    ends with one of the listed activities.

        Attributes:
            filter_type (ReportProcessFilterType): Discriminator indicating the process report filter type.
            operator (ProcessReportActivityFilterOperator): The comparison operator for the activity filter. INCLUDES_ALL:
                cases that contain all listed activities. DOES_NOT_INCLUDE_ANY: cases that contain none of the listed
                activities. STARTS_WITH_ANY: cases whose first activity is one of the listed activities.
                DOES_NOT_START_WITH_ANY: cases whose first activity is not any of the listed activities. ENDS_WITH_ANY: cases
                whose last activity is one of the listed activities. DOES_NOT_END_WITH_ANY: cases whose last activity is not any
                of the listed activities.
            activities (list[str]): The activity names to filter on. Must contain at least one entry.
    """

    filter_type: ReportProcessFilterType
    operator: ProcessReportActivityFilterOperator
    activities: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        filter_type = self.filter_type.value

        operator = self.operator.value

        activities = self.activities

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "filterType": filter_type,
                "operator": operator,
                "activities": activities,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        filter_type = ReportProcessFilterType(d.pop("filterType"))

        operator = ProcessReportActivityFilterOperator(d.pop("operator"))

        activities = cast(list[str], d.pop("activities"))

        process_report_activity_filter = cls(
            filter_type=filter_type,
            operator=operator,
            activities=activities,
        )

        process_report_activity_filter.additional_properties = d
        return process_report_activity_filter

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
