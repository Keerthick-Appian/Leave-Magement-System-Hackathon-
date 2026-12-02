from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.report_conditional_color import ReportConditionalColor
    from ..models.report_kpi_target_config import ReportKpiTargetConfig


T = TypeVar("T", bound="ReportKpiVisualization")


@_attrs_define
class ReportKpiVisualization:
    """KPI (Key Performance Indicator) visualization. Displays a single aggregated metric with optional target tracking and
    conditional coloring. No groupings.

        Attributes:
            type_ (str):
            measure (list[str] | Unset): Ordered array of record field UUIDs for the KPI metric.
            kpi_label (str | Unset): Custom label displayed on the KPI card.
            kpi_target_config (ReportKpiTargetConfig | Unset):
            conditional_colors (list[ReportConditionalColor] | Unset): Color rules that change the KPI color based on value
                thresholds.
    """

    type_: str
    measure: list[str] | Unset = UNSET
    kpi_label: str | Unset = UNSET
    kpi_target_config: ReportKpiTargetConfig | Unset = UNSET
    conditional_colors: list[ReportConditionalColor] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        measure: list[str] | Unset = UNSET
        if not isinstance(self.measure, Unset):
            measure = self.measure

        kpi_label = self.kpi_label

        kpi_target_config: dict[str, Any] | Unset = UNSET
        if not isinstance(self.kpi_target_config, Unset):
            kpi_target_config = self.kpi_target_config.to_dict()

        conditional_colors: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.conditional_colors, Unset):
            conditional_colors = []
            for conditional_colors_item_data in self.conditional_colors:
                conditional_colors_item = conditional_colors_item_data.to_dict()
                conditional_colors.append(conditional_colors_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
            }
        )
        if measure is not UNSET:
            field_dict["measure"] = measure
        if kpi_label is not UNSET:
            field_dict["kpiLabel"] = kpi_label
        if kpi_target_config is not UNSET:
            field_dict["kpiTargetConfig"] = kpi_target_config
        if conditional_colors is not UNSET:
            field_dict["conditionalColors"] = conditional_colors

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.report_conditional_color import ReportConditionalColor  # noqa: PLC0415
        from ..models.report_kpi_target_config import ReportKpiTargetConfig  # noqa: PLC0415

        d = dict(src_dict)
        type_ = d.pop("type")

        measure = cast(list[str], d.pop("measure", UNSET))

        kpi_label = d.pop("kpiLabel", UNSET)

        _kpi_target_config = d.pop("kpiTargetConfig", UNSET)
        kpi_target_config: ReportKpiTargetConfig | Unset
        if isinstance(_kpi_target_config, Unset):
            kpi_target_config = UNSET
        else:
            kpi_target_config = ReportKpiTargetConfig.from_dict(_kpi_target_config)

        _conditional_colors = d.pop("conditionalColors", UNSET)
        conditional_colors: list[ReportConditionalColor] | Unset = UNSET
        if _conditional_colors is not UNSET:
            conditional_colors = []
            for conditional_colors_item_data in _conditional_colors:
                conditional_colors_item = ReportConditionalColor.from_dict(conditional_colors_item_data)

                conditional_colors.append(conditional_colors_item)

        report_kpi_visualization = cls(
            type_=type_,
            measure=measure,
            kpi_label=kpi_label,
            kpi_target_config=kpi_target_config,
            conditional_colors=conditional_colors,
        )

        report_kpi_visualization.additional_properties = d
        return report_kpi_visualization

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
