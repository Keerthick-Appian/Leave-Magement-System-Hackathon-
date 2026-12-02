from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.report_kpi_duration_subject_type import ReportKpiDurationSubjectType

T = TypeVar("T", bound="DurationKPICaseSubject")


@_attrs_define
class DurationKPICaseSubject:
    """Measure the overall case duration (from the first event to the last event in the case).

    Attributes:
        subject_type (ReportKpiDurationSubjectType): Discriminator indicating the duration KPI subject type.
    """

    subject_type: ReportKpiDurationSubjectType
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        subject_type = self.subject_type.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "subjectType": subject_type,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        subject_type = ReportKpiDurationSubjectType(d.pop("subjectType"))

        duration_kpi_case_subject = cls(
            subject_type=subject_type,
        )

        duration_kpi_case_subject.additional_properties = d
        return duration_kpi_case_subject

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
