from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.report_column_visualization_stacking import ReportColumnVisualizationStacking
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.report_reference_line import ReportReferenceLine


T = TypeVar("T", bound="ReportColumnVisualization")


@_attrs_define
class ReportColumnVisualization:
    """Column chart visualization. Supports stacking.

    Attributes:
        type_ (str):
        color_scheme (str | Unset):
        show_data_labels (bool | Unset):
        show_tooltips (bool | Unset):
        chart_data_limit (int | Unset):  Default: 100.
        allow_chart_image_download (bool | Unset):
        show_grid_preview (bool | Unset):
        primary_grouping (list[str] | Unset):
        secondary_grouping (list[str] | Unset):
        measures (list[list[str]] | Unset):
        show_legend (bool | Unset):
        x_axis_title (str | Unset):
        y_axis_title (str | Unset):
        y_axis_min (float | Unset):
        y_axis_max (float | Unset):
        reference_lines (list[ReportReferenceLine] | Unset):
        stacking (ReportColumnVisualizationStacking | Unset): Stacking behavior. NONE = side-by-side, NORMAL = stacked,
            PERCENT_TO_TOTAL = stacked as percentages.
    """

    type_: str
    color_scheme: str | Unset = UNSET
    show_data_labels: bool | Unset = UNSET
    show_tooltips: bool | Unset = UNSET
    chart_data_limit: int | Unset = 100
    allow_chart_image_download: bool | Unset = UNSET
    show_grid_preview: bool | Unset = UNSET
    primary_grouping: list[str] | Unset = UNSET
    secondary_grouping: list[str] | Unset = UNSET
    measures: list[list[str]] | Unset = UNSET
    show_legend: bool | Unset = UNSET
    x_axis_title: str | Unset = UNSET
    y_axis_title: str | Unset = UNSET
    y_axis_min: float | Unset = UNSET
    y_axis_max: float | Unset = UNSET
    reference_lines: list[ReportReferenceLine] | Unset = UNSET
    stacking: ReportColumnVisualizationStacking | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        color_scheme = self.color_scheme

        show_data_labels = self.show_data_labels

        show_tooltips = self.show_tooltips

        chart_data_limit = self.chart_data_limit

        allow_chart_image_download = self.allow_chart_image_download

        show_grid_preview = self.show_grid_preview

        primary_grouping: list[str] | Unset = UNSET
        if not isinstance(self.primary_grouping, Unset):
            primary_grouping = self.primary_grouping

        secondary_grouping: list[str] | Unset = UNSET
        if not isinstance(self.secondary_grouping, Unset):
            secondary_grouping = self.secondary_grouping

        measures: list[list[str]] | Unset = UNSET
        if not isinstance(self.measures, Unset):
            measures = []
            for measures_item_data in self.measures:
                measures_item = measures_item_data

                measures.append(measures_item)

        show_legend = self.show_legend

        x_axis_title = self.x_axis_title

        y_axis_title = self.y_axis_title

        y_axis_min = self.y_axis_min

        y_axis_max = self.y_axis_max

        reference_lines: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.reference_lines, Unset):
            reference_lines = []
            for reference_lines_item_data in self.reference_lines:
                reference_lines_item = reference_lines_item_data.to_dict()
                reference_lines.append(reference_lines_item)

        stacking: str | Unset = UNSET
        if not isinstance(self.stacking, Unset):
            stacking = self.stacking.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
            }
        )
        if color_scheme is not UNSET:
            field_dict["colorScheme"] = color_scheme
        if show_data_labels is not UNSET:
            field_dict["showDataLabels"] = show_data_labels
        if show_tooltips is not UNSET:
            field_dict["showTooltips"] = show_tooltips
        if chart_data_limit is not UNSET:
            field_dict["chartDataLimit"] = chart_data_limit
        if allow_chart_image_download is not UNSET:
            field_dict["allowChartImageDownload"] = allow_chart_image_download
        if show_grid_preview is not UNSET:
            field_dict["showGridPreview"] = show_grid_preview
        if primary_grouping is not UNSET:
            field_dict["primaryGrouping"] = primary_grouping
        if secondary_grouping is not UNSET:
            field_dict["secondaryGrouping"] = secondary_grouping
        if measures is not UNSET:
            field_dict["measures"] = measures
        if show_legend is not UNSET:
            field_dict["showLegend"] = show_legend
        if x_axis_title is not UNSET:
            field_dict["xAxisTitle"] = x_axis_title
        if y_axis_title is not UNSET:
            field_dict["yAxisTitle"] = y_axis_title
        if y_axis_min is not UNSET:
            field_dict["yAxisMin"] = y_axis_min
        if y_axis_max is not UNSET:
            field_dict["yAxisMax"] = y_axis_max
        if reference_lines is not UNSET:
            field_dict["referenceLines"] = reference_lines
        if stacking is not UNSET:
            field_dict["stacking"] = stacking

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.report_reference_line import ReportReferenceLine  # noqa: PLC0415

        d = dict(src_dict)
        type_ = d.pop("type")

        color_scheme = d.pop("colorScheme", UNSET)

        show_data_labels = d.pop("showDataLabels", UNSET)

        show_tooltips = d.pop("showTooltips", UNSET)

        chart_data_limit = d.pop("chartDataLimit", UNSET)

        allow_chart_image_download = d.pop("allowChartImageDownload", UNSET)

        show_grid_preview = d.pop("showGridPreview", UNSET)

        primary_grouping = cast(list[str], d.pop("primaryGrouping", UNSET))

        secondary_grouping = cast(list[str], d.pop("secondaryGrouping", UNSET))

        _measures = d.pop("measures", UNSET)
        measures: list[list[str]] | Unset = UNSET
        if _measures is not UNSET:
            measures = []
            for measures_item_data in _measures:
                measures_item = cast(list[str], measures_item_data)

                measures.append(measures_item)

        show_legend = d.pop("showLegend", UNSET)

        x_axis_title = d.pop("xAxisTitle", UNSET)

        y_axis_title = d.pop("yAxisTitle", UNSET)

        y_axis_min = d.pop("yAxisMin", UNSET)

        y_axis_max = d.pop("yAxisMax", UNSET)

        _reference_lines = d.pop("referenceLines", UNSET)
        reference_lines: list[ReportReferenceLine] | Unset = UNSET
        if _reference_lines is not UNSET:
            reference_lines = []
            for reference_lines_item_data in _reference_lines:
                reference_lines_item = ReportReferenceLine.from_dict(reference_lines_item_data)

                reference_lines.append(reference_lines_item)

        _stacking = d.pop("stacking", UNSET)
        stacking: ReportColumnVisualizationStacking | Unset
        if isinstance(_stacking, Unset):
            stacking = UNSET
        else:
            stacking = ReportColumnVisualizationStacking(_stacking)

        report_column_visualization = cls(
            type_=type_,
            color_scheme=color_scheme,
            show_data_labels=show_data_labels,
            show_tooltips=show_tooltips,
            chart_data_limit=chart_data_limit,
            allow_chart_image_download=allow_chart_image_download,
            show_grid_preview=show_grid_preview,
            primary_grouping=primary_grouping,
            secondary_grouping=secondary_grouping,
            measures=measures,
            show_legend=show_legend,
            x_axis_title=x_axis_title,
            y_axis_title=y_axis_title,
            y_axis_min=y_axis_min,
            y_axis_max=y_axis_max,
            reference_lines=reference_lines,
            stacking=stacking,
        )

        report_column_visualization.additional_properties = d
        return report_column_visualization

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
