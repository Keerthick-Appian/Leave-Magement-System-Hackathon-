from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.report_kpi_count_option import ReportKpiCountOption
from ..models.report_kpi_count_subject_type import ReportKpiCountSubjectType
from ..models.report_process_sequence_type import ReportProcessSequenceType

T = TypeVar("T", bound="CountKPISequenceSubject")


@_attrs_define
class CountKPISequenceSubject:
    """Count occurrences of a specific sequence (transition between two activities), or count cases that contain the
    sequence.

        Attributes:
            subject_type (ReportKpiCountSubjectType): Discriminator indicating the count KPI subject type.
            sequence_type (ReportProcessSequenceType): Whether the sequence is direct (no intervening activities) or
                indirect.
            start_activity (str): The name of the starting activity in the sequence.
            end_activity (str): The name of the ending activity in the sequence.
            count_option (ReportKpiCountOption): Whether to count each occurrence or distinct cases.
    """

    subject_type: ReportKpiCountSubjectType
    sequence_type: ReportProcessSequenceType
    start_activity: str
    end_activity: str
    count_option: ReportKpiCountOption
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        subject_type = self.subject_type.value

        sequence_type = self.sequence_type.value

        start_activity = self.start_activity

        end_activity = self.end_activity

        count_option = self.count_option.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "subjectType": subject_type,
                "sequenceType": sequence_type,
                "startActivity": start_activity,
                "endActivity": end_activity,
                "countOption": count_option,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        subject_type = ReportKpiCountSubjectType(d.pop("subjectType"))

        sequence_type = ReportProcessSequenceType(d.pop("sequenceType"))

        start_activity = d.pop("startActivity")

        end_activity = d.pop("endActivity")

        count_option = ReportKpiCountOption(d.pop("countOption"))

        count_kpi_sequence_subject = cls(
            subject_type=subject_type,
            sequence_type=sequence_type,
            start_activity=start_activity,
            end_activity=end_activity,
            count_option=count_option,
        )

        count_kpi_sequence_subject.additional_properties = d
        return count_kpi_sequence_subject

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
