from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.report_kpi_count_option import ReportKpiCountOption
from ..models.report_kpi_count_subject_type import ReportKpiCountSubjectType

T = TypeVar("T", bound="CountKPIActivitySubject")


@_attrs_define
class CountKPIActivitySubject:
    """Count occurrences of a specific activity, or count cases that contain the activity. The countOption controls which
    measurement is used.

        Attributes:
            subject_type (ReportKpiCountSubjectType): Discriminator indicating the count KPI subject type.
            activity (str): The name of the activity to count.
            count_option (ReportKpiCountOption): Whether to count each occurrence or distinct cases.
    """

    subject_type: ReportKpiCountSubjectType
    activity: str
    count_option: ReportKpiCountOption
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        subject_type = self.subject_type.value

        activity = self.activity

        count_option = self.count_option.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "subjectType": subject_type,
                "activity": activity,
                "countOption": count_option,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        subject_type = ReportKpiCountSubjectType(d.pop("subjectType"))

        activity = d.pop("activity")

        count_option = ReportKpiCountOption(d.pop("countOption"))

        count_kpi_activity_subject = cls(
            subject_type=subject_type,
            activity=activity,
            count_option=count_option,
        )

        count_kpi_activity_subject.additional_properties = d
        return count_kpi_activity_subject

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
