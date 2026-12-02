from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.report_kpi_duration_subject_type import ReportKpiDurationSubjectType
from ..models.report_process_sequence_type import ReportProcessSequenceType

T = TypeVar("T", bound="DurationKPISequenceSubject")


@_attrs_define
class DurationKPISequenceSubject:
    """Measure the duration between two activities (from the end of the start activity to the beginning of the end
    activity).

        Attributes:
            subject_type (ReportKpiDurationSubjectType): Discriminator indicating the duration KPI subject type.
            start_activity (str): The name of the starting activity in the sequence.
            end_activity (str): The name of the ending activity in the sequence.
            sequence_type (ReportProcessSequenceType): Whether the sequence is direct (no intervening activities) or
                indirect.
    """

    subject_type: ReportKpiDurationSubjectType
    start_activity: str
    end_activity: str
    sequence_type: ReportProcessSequenceType
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        subject_type = self.subject_type.value

        start_activity = self.start_activity

        end_activity = self.end_activity

        sequence_type = self.sequence_type.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "subjectType": subject_type,
                "startActivity": start_activity,
                "endActivity": end_activity,
                "sequenceType": sequence_type,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        subject_type = ReportKpiDurationSubjectType(d.pop("subjectType"))

        start_activity = d.pop("startActivity")

        end_activity = d.pop("endActivity")

        sequence_type = ReportProcessSequenceType(d.pop("sequenceType"))

        duration_kpi_sequence_subject = cls(
            subject_type=subject_type,
            start_activity=start_activity,
            end_activity=end_activity,
            sequence_type=sequence_type,
        )

        duration_kpi_sequence_subject.additional_properties = d
        return duration_kpi_sequence_subject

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
