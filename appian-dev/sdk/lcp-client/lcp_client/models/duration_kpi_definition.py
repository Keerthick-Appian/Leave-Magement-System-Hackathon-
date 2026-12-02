from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.duration_kpi_definition_unit_option import DurationKPIDefinitionUnitOption
from ..models.report_kpi_measure_option import ReportKpiMeasureOption
from ..models.report_kpi_trend_direction import ReportKpiTrendDirection
from ..models.report_kpi_type import ReportKpiType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.duration_kpi_activity_subject import DurationKPIActivitySubject
    from ..models.duration_kpi_case_subject import DurationKPICaseSubject
    from ..models.duration_kpi_sequence_subject import DurationKPISequenceSubject
    from ..models.kpi_baseline import KPIBaseline


T = TypeVar("T", bound="DurationKPIDefinition")


@_attrs_define
class DurationKPIDefinition:
    """A KPI that measures the time duration of activities, sequences, or cases.

    Attributes:
        kpi_type (ReportKpiType): Discriminator indicating the KPI measurement type.
        measure_option (ReportKpiMeasureOption): The aggregation function applied to measured values.
        unit_option (DurationKPIDefinitionUnitOption): The time unit for displaying the duration value.
        duration_subject (DurationKPIActivitySubject | DurationKPICaseSubject | DurationKPISequenceSubject): What
            duration is being measured in a Duration KPI. This is a discriminated union — the `subjectType` field determines
            whether the KPI measures an activity duration, a sequence duration, or the overall case duration.
        baseline (KPIBaseline | Unset): Baseline configuration for tracking KPI improvement over time. Compares the
            current KPI value against a fixed reference point.
        trend_direction (ReportKpiTrendDirection | Unset): Whether a lower or higher value is considered an improvement.
        target (float | None | Unset): Optional target value in milliseconds. Requires unitOption to be populated and to
            not be DETECT_AUTOMATICALLY. The target acts as a benchmark to generate insights and help optimize processes.
    """

    kpi_type: ReportKpiType
    measure_option: ReportKpiMeasureOption
    unit_option: DurationKPIDefinitionUnitOption
    duration_subject: DurationKPIActivitySubject | DurationKPICaseSubject | DurationKPISequenceSubject
    baseline: KPIBaseline | Unset = UNSET
    trend_direction: ReportKpiTrendDirection | Unset = UNSET
    target: float | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.duration_kpi_activity_subject import DurationKPIActivitySubject  # noqa: PLC0415
        from ..models.duration_kpi_sequence_subject import DurationKPISequenceSubject  # noqa: PLC0415

        kpi_type = self.kpi_type.value

        measure_option = self.measure_option.value

        unit_option = self.unit_option.value

        duration_subject: dict[str, Any]
        if isinstance(self.duration_subject, DurationKPIActivitySubject):
            duration_subject = self.duration_subject.to_dict()
        elif isinstance(self.duration_subject, DurationKPISequenceSubject):
            duration_subject = self.duration_subject.to_dict()
        else:
            duration_subject = self.duration_subject.to_dict()

        baseline: dict[str, Any] | Unset = UNSET
        if not isinstance(self.baseline, Unset):
            baseline = self.baseline.to_dict()

        trend_direction: str | Unset = UNSET
        if not isinstance(self.trend_direction, Unset):
            trend_direction = self.trend_direction.value

        target: float | None | Unset
        if isinstance(self.target, Unset):
            target = UNSET
        else:
            target = self.target

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "kpiType": kpi_type,
                "measureOption": measure_option,
                "unitOption": unit_option,
                "durationSubject": duration_subject,
            }
        )
        if baseline is not UNSET:
            field_dict["baseline"] = baseline
        if trend_direction is not UNSET:
            field_dict["trendDirection"] = trend_direction
        if target is not UNSET:
            field_dict["target"] = target

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.duration_kpi_activity_subject import DurationKPIActivitySubject  # noqa: PLC0415
        from ..models.duration_kpi_case_subject import DurationKPICaseSubject  # noqa: PLC0415
        from ..models.duration_kpi_sequence_subject import DurationKPISequenceSubject  # noqa: PLC0415
        from ..models.kpi_baseline import KPIBaseline  # noqa: PLC0415

        d = dict(src_dict)
        kpi_type = ReportKpiType(d.pop("kpiType"))

        measure_option = ReportKpiMeasureOption(d.pop("measureOption"))

        unit_option = DurationKPIDefinitionUnitOption(d.pop("unitOption"))

        def _parse_duration_subject(
            data: object,
        ) -> DurationKPIActivitySubject | DurationKPICaseSubject | DurationKPISequenceSubject:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_report_kpi_duration_subject_type_0 = DurationKPIActivitySubject.from_dict(data)

                return componentsschemas_report_kpi_duration_subject_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_report_kpi_duration_subject_type_1 = DurationKPISequenceSubject.from_dict(data)

                return componentsschemas_report_kpi_duration_subject_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_report_kpi_duration_subject_type_2 = DurationKPICaseSubject.from_dict(data)

            return componentsschemas_report_kpi_duration_subject_type_2

        duration_subject = _parse_duration_subject(d.pop("durationSubject"))

        _baseline = d.pop("baseline", UNSET)
        baseline: KPIBaseline | Unset
        if isinstance(_baseline, Unset):
            baseline = UNSET
        else:
            baseline = KPIBaseline.from_dict(_baseline)

        _trend_direction = d.pop("trendDirection", UNSET)
        trend_direction: ReportKpiTrendDirection | Unset
        if isinstance(_trend_direction, Unset):
            trend_direction = UNSET
        else:
            trend_direction = ReportKpiTrendDirection(_trend_direction)

        def _parse_target(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        target = _parse_target(d.pop("target", UNSET))

        duration_kpi_definition = cls(
            kpi_type=kpi_type,
            measure_option=measure_option,
            unit_option=unit_option,
            duration_subject=duration_subject,
            baseline=baseline,
            trend_direction=trend_direction,
            target=target,
        )

        duration_kpi_definition.additional_properties = d
        return duration_kpi_definition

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
