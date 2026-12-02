from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.process_report_sequence_duration_filter_operator import ProcessReportSequenceDurationFilterOperator
from ..models.report_duration_unit import ReportDurationUnit
from ..models.report_process_filter_type import ReportProcessFilterType
from ..models.report_process_sequence_type import ReportProcessSequenceType

T = TypeVar("T", bound="ProcessReportSequenceDurationFilter")


@_attrs_define
class ProcessReportSequenceDurationFilter:
    """Filter cases by the duration of a specific sequence (time between two activities).

    Attributes:
        filter_type (ReportProcessFilterType): Discriminator indicating the process report filter type.
        operator (ProcessReportSequenceDurationFilterOperator): The comparison operator for the duration threshold.
        duration (int): The duration threshold value.
        unit (ReportDurationUnit): A time unit for duration values.
        sequence_type (ReportProcessSequenceType): Whether the sequence is direct (no intervening activities) or
            indirect.
        start_activity (str): The name of the starting activity in the sequence.
        end_activity (str): The name of the ending activity in the sequence.
    """

    filter_type: ReportProcessFilterType
    operator: ProcessReportSequenceDurationFilterOperator
    duration: int
    unit: ReportDurationUnit
    sequence_type: ReportProcessSequenceType
    start_activity: str
    end_activity: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        filter_type = self.filter_type.value

        operator = self.operator.value

        duration = self.duration

        unit = self.unit.value

        sequence_type = self.sequence_type.value

        start_activity = self.start_activity

        end_activity = self.end_activity

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "filterType": filter_type,
                "operator": operator,
                "duration": duration,
                "unit": unit,
                "sequenceType": sequence_type,
                "startActivity": start_activity,
                "endActivity": end_activity,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        filter_type = ReportProcessFilterType(d.pop("filterType"))

        operator = ProcessReportSequenceDurationFilterOperator(d.pop("operator"))

        duration = d.pop("duration")

        unit = ReportDurationUnit(d.pop("unit"))

        sequence_type = ReportProcessSequenceType(d.pop("sequenceType"))

        start_activity = d.pop("startActivity")

        end_activity = d.pop("endActivity")

        process_report_sequence_duration_filter = cls(
            filter_type=filter_type,
            operator=operator,
            duration=duration,
            unit=unit,
            sequence_type=sequence_type,
            start_activity=start_activity,
            end_activity=end_activity,
        )

        process_report_sequence_duration_filter.additional_properties = d
        return process_report_sequence_duration_filter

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
