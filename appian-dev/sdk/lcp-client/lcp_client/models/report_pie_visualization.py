from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.report_pie_visualization_series_label_style import ReportPieVisualizationSeriesLabelStyle
from ..models.report_pie_visualization_style import ReportPieVisualizationStyle
from ..types import UNSET, Unset

T = TypeVar("T", bound="ReportPieVisualization")


@_attrs_define
class ReportPieVisualization:
    """Pie chart visualization. Supports 1 grouping and 1 measure.

    Attributes:
        type_ (str):
        color_scheme (str | Unset): Named color palette for the chart series.
        show_data_labels (bool | Unset): Whether to display numeric labels on chart elements.
        show_tooltips (bool | Unset): Whether to show tooltips on hover.
        chart_data_limit (int | Unset): Maximum number of data points to display (1-5000). Default: 100.
        allow_chart_image_download (bool | Unset): Whether users can download the chart as an image.
        show_grid_preview (bool | Unset): Whether to display the data grid underneath the chart.
        primary_grouping (list[str] | Unset): Ordered array of record field UUIDs for the pie slices.
        measure (list[str] | Unset): Ordered array of record field UUIDs for the aggregated value.
        series_label_style (ReportPieVisualizationSeriesLabelStyle | Unset): How slice labels are displayed.
        style (ReportPieVisualizationStyle | Unset): Chart style. Use DONUT for a donut chart, or omit for standard pie.
    """

    type_: str
    color_scheme: str | Unset = UNSET
    show_data_labels: bool | Unset = UNSET
    show_tooltips: bool | Unset = UNSET
    chart_data_limit: int | Unset = 100
    allow_chart_image_download: bool | Unset = UNSET
    show_grid_preview: bool | Unset = UNSET
    primary_grouping: list[str] | Unset = UNSET
    measure: list[str] | Unset = UNSET
    series_label_style: ReportPieVisualizationSeriesLabelStyle | Unset = UNSET
    style: ReportPieVisualizationStyle | Unset = UNSET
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

        measure: list[str] | Unset = UNSET
        if not isinstance(self.measure, Unset):
            measure = self.measure

        series_label_style: str | Unset = UNSET
        if not isinstance(self.series_label_style, Unset):
            series_label_style = self.series_label_style.value

        style: str | Unset = UNSET
        if not isinstance(self.style, Unset):
            style = self.style.value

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
        if measure is not UNSET:
            field_dict["measure"] = measure
        if series_label_style is not UNSET:
            field_dict["seriesLabelStyle"] = series_label_style
        if style is not UNSET:
            field_dict["style"] = style

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = d.pop("type")

        color_scheme = d.pop("colorScheme", UNSET)

        show_data_labels = d.pop("showDataLabels", UNSET)

        show_tooltips = d.pop("showTooltips", UNSET)

        chart_data_limit = d.pop("chartDataLimit", UNSET)

        allow_chart_image_download = d.pop("allowChartImageDownload", UNSET)

        show_grid_preview = d.pop("showGridPreview", UNSET)

        primary_grouping = cast(list[str], d.pop("primaryGrouping", UNSET))

        measure = cast(list[str], d.pop("measure", UNSET))

        _series_label_style = d.pop("seriesLabelStyle", UNSET)
        series_label_style: ReportPieVisualizationSeriesLabelStyle | Unset
        if isinstance(_series_label_style, Unset):
            series_label_style = UNSET
        else:
            series_label_style = ReportPieVisualizationSeriesLabelStyle(_series_label_style)

        _style = d.pop("style", UNSET)
        style: ReportPieVisualizationStyle | Unset
        if isinstance(_style, Unset):
            style = UNSET
        else:
            style = ReportPieVisualizationStyle(_style)

        report_pie_visualization = cls(
            type_=type_,
            color_scheme=color_scheme,
            show_data_labels=show_data_labels,
            show_tooltips=show_tooltips,
            chart_data_limit=chart_data_limit,
            allow_chart_image_download=allow_chart_image_download,
            show_grid_preview=show_grid_preview,
            primary_grouping=primary_grouping,
            measure=measure,
            series_label_style=series_label_style,
            style=style,
        )

        report_pie_visualization.additional_properties = d
        return report_pie_visualization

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
