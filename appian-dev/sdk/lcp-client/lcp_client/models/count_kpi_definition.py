from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.report_kpi_count_primary_display_type import ReportKpiCountPrimaryDisplayType
from ..models.report_kpi_trend_direction import ReportKpiTrendDirection
from ..models.report_kpi_type import ReportKpiType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.count_kpi_activity_subject import CountKPIActivitySubject
    from ..models.count_kpi_attribute_subject import CountKPIAttributeSubject
    from ..models.count_kpi_sequence_subject import CountKPISequenceSubject
    from ..models.kpi_baseline import KPIBaseline


T = TypeVar("T", bound="CountKPIDefinition")


@_attrs_define
class CountKPIDefinition:
    """A KPI that counts occurrences of activities, sequences, or cases with a specific attribute.

    Attributes:
        kpi_type (ReportKpiType): Discriminator indicating the KPI measurement type.
        count_subject (CountKPIActivitySubject | CountKPIAttributeSubject | CountKPISequenceSubject): What is being
            counted in a Count KPI. This is a discriminated union — the `subjectType` field determines which counting
            subject applies.
        baseline (KPIBaseline | Unset): Baseline configuration for tracking KPI improvement over time. Compares the
            current KPI value against a fixed reference point.
        primary_display_type (ReportKpiCountPrimaryDisplayType | Unset): Whether to primarily display a KPI count as an
            absolute number or a percentage. Whichever type is NOT chosen is displayed as a secondary value.
        trend_direction (ReportKpiTrendDirection | Unset): Whether a lower or higher value is considered an improvement.
    """

    kpi_type: ReportKpiType
    count_subject: CountKPIActivitySubject | CountKPIAttributeSubject | CountKPISequenceSubject
    baseline: KPIBaseline | Unset = UNSET
    primary_display_type: ReportKpiCountPrimaryDisplayType | Unset = UNSET
    trend_direction: ReportKpiTrendDirection | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.count_kpi_activity_subject import CountKPIActivitySubject  # noqa: PLC0415
        from ..models.count_kpi_sequence_subject import CountKPISequenceSubject  # noqa: PLC0415

        kpi_type = self.kpi_type.value

        count_subject: dict[str, Any]
        if isinstance(self.count_subject, CountKPIActivitySubject):
            count_subject = self.count_subject.to_dict()
        elif isinstance(self.count_subject, CountKPISequenceSubject):
            count_subject = self.count_subject.to_dict()
        else:
            count_subject = self.count_subject.to_dict()

        baseline: dict[str, Any] | Unset = UNSET
        if not isinstance(self.baseline, Unset):
            baseline = self.baseline.to_dict()

        primary_display_type: str | Unset = UNSET
        if not isinstance(self.primary_display_type, Unset):
            primary_display_type = self.primary_display_type.value

        trend_direction: str | Unset = UNSET
        if not isinstance(self.trend_direction, Unset):
            trend_direction = self.trend_direction.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "kpiType": kpi_type,
                "countSubject": count_subject,
            }
        )
        if baseline is not UNSET:
            field_dict["baseline"] = baseline
        if primary_display_type is not UNSET:
            field_dict["primaryDisplayType"] = primary_display_type
        if trend_direction is not UNSET:
            field_dict["trendDirection"] = trend_direction

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.count_kpi_activity_subject import CountKPIActivitySubject  # noqa: PLC0415
        from ..models.count_kpi_attribute_subject import CountKPIAttributeSubject  # noqa: PLC0415
        from ..models.count_kpi_sequence_subject import CountKPISequenceSubject  # noqa: PLC0415
        from ..models.kpi_baseline import KPIBaseline  # noqa: PLC0415

        d = dict(src_dict)
        kpi_type = ReportKpiType(d.pop("kpiType"))

        def _parse_count_subject(
            data: object,
        ) -> CountKPIActivitySubject | CountKPIAttributeSubject | CountKPISequenceSubject:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_report_kpi_count_subject_type_0 = CountKPIActivitySubject.from_dict(data)

                return componentsschemas_report_kpi_count_subject_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_report_kpi_count_subject_type_1 = CountKPISequenceSubject.from_dict(data)

                return componentsschemas_report_kpi_count_subject_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_report_kpi_count_subject_type_2 = CountKPIAttributeSubject.from_dict(data)

            return componentsschemas_report_kpi_count_subject_type_2

        count_subject = _parse_count_subject(d.pop("countSubject"))

        _baseline = d.pop("baseline", UNSET)
        baseline: KPIBaseline | Unset
        if isinstance(_baseline, Unset):
            baseline = UNSET
        else:
            baseline = KPIBaseline.from_dict(_baseline)

        _primary_display_type = d.pop("primaryDisplayType", UNSET)
        primary_display_type: ReportKpiCountPrimaryDisplayType | Unset
        if isinstance(_primary_display_type, Unset):
            primary_display_type = UNSET
        else:
            primary_display_type = ReportKpiCountPrimaryDisplayType(_primary_display_type)

        _trend_direction = d.pop("trendDirection", UNSET)
        trend_direction: ReportKpiTrendDirection | Unset
        if isinstance(_trend_direction, Unset):
            trend_direction = UNSET
        else:
            trend_direction = ReportKpiTrendDirection(_trend_direction)

        count_kpi_definition = cls(
            kpi_type=kpi_type,
            count_subject=count_subject,
            baseline=baseline,
            primary_display_type=primary_display_type,
            trend_direction=trend_direction,
        )

        count_kpi_definition.additional_properties = d
        return count_kpi_definition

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
