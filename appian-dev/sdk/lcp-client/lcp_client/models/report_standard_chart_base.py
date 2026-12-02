from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.report_reference_line import ReportReferenceLine


T = TypeVar("T", bound="ReportStandardChartBase")


@_attrs_define
class ReportStandardChartBase:
    """Shared properties for standard chart types (LINE, COLUMN, BAR, AREA). This schema exists solely as the single source
    of truth for automated conformance tests — it is NOT referenced via allOf by the subtypes. See ADR-APAPI-0002.

        Attributes:
            color_scheme (str | Unset):
            show_data_labels (bool | Unset):
            show_tooltips (bool | Unset):
            chart_data_limit (int | Unset):  Default: 100.
            allow_chart_image_download (bool | Unset):
            show_grid_preview (bool | Unset):
            primary_grouping (list[str] | Unset): Ordered array of record field UUIDs for the primary axis (X-axis
                categories).
            secondary_grouping (list[str] | Unset): Ordered array of record field UUIDs for the series grouping
                (color/legend split).
            measures (list[list[str]] | Unset): Aggregated value measures (1-10). Each measure is an ordered array of record
                field UUIDs.
            show_legend (bool | Unset): Whether to display the chart legend.
            x_axis_title (str | Unset): Custom title for the X-axis.
            y_axis_title (str | Unset): Custom title for the Y-axis.
            y_axis_min (float | Unset): Minimum value for the Y-axis scale. Null for auto-scaling.
            y_axis_max (float | Unset): Maximum value for the Y-axis scale. Null for auto-scaling.
            reference_lines (list[ReportReferenceLine] | Unset): Reference lines drawn on the chart as visual benchmarks.
    """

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
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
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

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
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

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.report_reference_line import ReportReferenceLine  # noqa: PLC0415

        d = dict(src_dict)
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

        report_standard_chart_base = cls(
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
        )

        report_standard_chart_base.additional_properties = d
        return report_standard_chart_base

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
