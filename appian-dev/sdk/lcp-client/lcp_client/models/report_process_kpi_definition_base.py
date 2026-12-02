from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.report_kpi_type import ReportKpiType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.kpi_baseline import KPIBaseline


T = TypeVar("T", bound="ReportProcessKpiDefinitionBase")


@_attrs_define
class ReportProcessKpiDefinitionBase:
    """Common properties shared by all KPI definition subtypes. This schema exists solely as the single source of truth for
    automated conformance tests — it is NOT referenced via allOf by the subtypes. See ADR-APAPI-0002.

        Attributes:
            kpi_type (ReportKpiType): Discriminator indicating the KPI measurement type.
            baseline (KPIBaseline | Unset): Baseline configuration for tracking KPI improvement over time. Compares the
                current KPI value against a fixed reference point.
    """

    kpi_type: ReportKpiType
    baseline: KPIBaseline | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kpi_type = self.kpi_type.value

        baseline: dict[str, Any] | Unset = UNSET
        if not isinstance(self.baseline, Unset):
            baseline = self.baseline.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "kpiType": kpi_type,
            }
        )
        if baseline is not UNSET:
            field_dict["baseline"] = baseline

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.kpi_baseline import KPIBaseline  # noqa: PLC0415

        d = dict(src_dict)
        kpi_type = ReportKpiType(d.pop("kpiType"))

        _baseline = d.pop("baseline", UNSET)
        baseline: KPIBaseline | Unset
        if isinstance(_baseline, Unset):
            baseline = UNSET
        else:
            baseline = KPIBaseline.from_dict(_baseline)

        report_process_kpi_definition_base = cls(
            kpi_type=kpi_type,
            baseline=baseline,
        )

        report_process_kpi_definition_base.additional_properties = d
        return report_process_kpi_definition_base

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
