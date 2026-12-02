from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.process_report_case_duration_filter_operator import ProcessReportCaseDurationFilterOperator
from ..models.report_duration_unit import ReportDurationUnit
from ..models.report_process_filter_type import ReportProcessFilterType

T = TypeVar("T", bound="ProcessReportCaseDurationFilter")


@_attrs_define
class ProcessReportCaseDurationFilter:
    """Filter cases by their overall duration (from first event to last event).

    Attributes:
        filter_type (ReportProcessFilterType): Discriminator indicating the process report filter type.
        operator (ProcessReportCaseDurationFilterOperator): The comparison operator for the duration threshold.
        duration (int): The duration threshold value.
        unit (ReportDurationUnit): A time unit for duration values.
    """

    filter_type: ReportProcessFilterType
    operator: ProcessReportCaseDurationFilterOperator
    duration: int
    unit: ReportDurationUnit
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        filter_type = self.filter_type.value

        operator = self.operator.value

        duration = self.duration

        unit = self.unit.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "filterType": filter_type,
                "operator": operator,
                "duration": duration,
                "unit": unit,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        filter_type = ReportProcessFilterType(d.pop("filterType"))

        operator = ProcessReportCaseDurationFilterOperator(d.pop("operator"))

        duration = d.pop("duration")

        unit = ReportDurationUnit(d.pop("unit"))

        process_report_case_duration_filter = cls(
            filter_type=filter_type,
            operator=operator,
            duration=duration,
            unit=unit,
        )

        process_report_case_duration_filter.additional_properties = d
        return process_report_case_duration_filter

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
