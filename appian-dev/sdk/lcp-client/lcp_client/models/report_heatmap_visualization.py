from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.report_complex_color_scheme import ReportComplexColorScheme


T = TypeVar("T", bound="ReportHeatmapVisualization")


@_attrs_define
class ReportHeatmapVisualization:
    """Heatmap chart visualization. Supports 1-2 groupings (columns and rows) and 1 measure.

    Attributes:
        type_ (str):
        color_scheme (str | Unset): Named color palette for the chart series.
        show_data_labels (bool | Unset): Whether to display numeric labels on chart elements.
        show_tooltips (bool | Unset): Whether to show tooltips on hover.
        chart_data_limit (int | Unset): Maximum number of data points to display (1-5000). Default: 100.
        allow_chart_image_download (bool | Unset): Whether users can download the chart as an image.
        show_grid_preview (bool | Unset): Whether to display the data grid underneath the chart.
        primary_grouping (list[str] | Unset): Ordered array of record field UUIDs for the column grouping.
        secondary_grouping (list[str] | Unset): Ordered array of record field UUIDs for the row grouping.
        measure (list[str] | Unset): Ordered array of record field UUIDs for the aggregated value.
        complex_color_scheme (ReportComplexColorScheme | Unset): Extended color scheme with diverging and reverse
            options.
        show_legend (bool | Unset): Whether to display the chart legend.
        x_axis_title (str | Unset): Custom title for the X-axis (columns).
        y_axis_title (str | Unset): Custom title for the Y-axis (rows).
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
    measure: list[str] | Unset = UNSET
    complex_color_scheme: ReportComplexColorScheme | Unset = UNSET
    show_legend: bool | Unset = UNSET
    x_axis_title: str | Unset = UNSET
    y_axis_title: str | Unset = UNSET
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

        measure: list[str] | Unset = UNSET
        if not isinstance(self.measure, Unset):
            measure = self.measure

        complex_color_scheme: dict[str, Any] | Unset = UNSET
        if not isinstance(self.complex_color_scheme, Unset):
            complex_color_scheme = self.complex_color_scheme.to_dict()

        show_legend = self.show_legend

        x_axis_title = self.x_axis_title

        y_axis_title = self.y_axis_title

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
        if measure is not UNSET:
            field_dict["measure"] = measure
        if complex_color_scheme is not UNSET:
            field_dict["complexColorScheme"] = complex_color_scheme
        if show_legend is not UNSET:
            field_dict["showLegend"] = show_legend
        if x_axis_title is not UNSET:
            field_dict["xAxisTitle"] = x_axis_title
        if y_axis_title is not UNSET:
            field_dict["yAxisTitle"] = y_axis_title

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.report_complex_color_scheme import ReportComplexColorScheme  # noqa: PLC0415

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

        measure = cast(list[str], d.pop("measure", UNSET))

        _complex_color_scheme = d.pop("complexColorScheme", UNSET)
        complex_color_scheme: ReportComplexColorScheme | Unset
        if isinstance(_complex_color_scheme, Unset):
            complex_color_scheme = UNSET
        else:
            complex_color_scheme = ReportComplexColorScheme.from_dict(_complex_color_scheme)

        show_legend = d.pop("showLegend", UNSET)

        x_axis_title = d.pop("xAxisTitle", UNSET)

        y_axis_title = d.pop("yAxisTitle", UNSET)

        report_heatmap_visualization = cls(
            type_=type_,
            color_scheme=color_scheme,
            show_data_labels=show_data_labels,
            show_tooltips=show_tooltips,
            chart_data_limit=chart_data_limit,
            allow_chart_image_download=allow_chart_image_download,
            show_grid_preview=show_grid_preview,
            primary_grouping=primary_grouping,
            secondary_grouping=secondary_grouping,
            measure=measure,
            complex_color_scheme=complex_color_scheme,
            show_legend=show_legend,
            x_axis_title=x_axis_title,
            y_axis_title=y_axis_title,
        )

        report_heatmap_visualization.additional_properties = d
        return report_heatmap_visualization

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
