from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.report_duration_unit import ReportDurationUnit
from ..models.report_process_duration_filter_base_operator import ReportProcessDurationFilterBaseOperator
from ..models.report_process_filter_type import ReportProcessFilterType

T = TypeVar("T", bound="ReportProcessDurationFilterBase")


@_attrs_define
class ReportProcessDurationFilterBase:
    """Common properties shared by all duration-based process filter subtypes. This schema exists solely as the single
    source of truth for automated conformance tests — it is NOT referenced via allOf. See ADR-APAPI-0002.

        Attributes:
            filter_type (ReportProcessFilterType): Discriminator indicating the process report filter type.
            operator (ReportProcessDurationFilterBaseOperator):
            duration (int):
            unit (ReportDurationUnit): A time unit for duration values.
    """

    filter_type: ReportProcessFilterType
    operator: ReportProcessDurationFilterBaseOperator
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

        operator = ReportProcessDurationFilterBaseOperator(d.pop("operator"))

        duration = d.pop("duration")

        unit = ReportDurationUnit(d.pop("unit"))

        report_process_duration_filter_base = cls(
            filter_type=filter_type,
            operator=operator,
            duration=duration,
            unit=unit,
        )

        report_process_duration_filter_base.additional_properties = d
        return report_process_duration_filter_base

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
