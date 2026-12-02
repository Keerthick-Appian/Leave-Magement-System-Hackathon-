from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ReportChartDisplayBase")


@_attrs_define
class ReportChartDisplayBase:
    """Shared display properties common to all non-KPI chart visualizations. This schema exists solely as the single source
    of truth for automated conformance tests — it is NOT referenced via allOf by the subtypes. See ADR-APAPI-0002.

        Attributes:
            color_scheme (str | Unset): Named color palette for the chart series.
            show_data_labels (bool | Unset): Whether to display numeric labels on chart elements.
            show_tooltips (bool | Unset): Whether to show tooltips on hover.
            chart_data_limit (int | Unset): Maximum number of data points to display (1-5000). Default: 100.
            allow_chart_image_download (bool | Unset): Whether users can download the chart as an image.
            show_grid_preview (bool | Unset): Whether to display the data grid underneath the chart.
    """

    color_scheme: str | Unset = UNSET
    show_data_labels: bool | Unset = UNSET
    show_tooltips: bool | Unset = UNSET
    chart_data_limit: int | Unset = 100
    allow_chart_image_download: bool | Unset = UNSET
    show_grid_preview: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        color_scheme = self.color_scheme

        show_data_labels = self.show_data_labels

        show_tooltips = self.show_tooltips

        chart_data_limit = self.chart_data_limit

        allow_chart_image_download = self.allow_chart_image_download

        show_grid_preview = self.show_grid_preview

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

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        color_scheme = d.pop("colorScheme", UNSET)

        show_data_labels = d.pop("showDataLabels", UNSET)

        show_tooltips = d.pop("showTooltips", UNSET)

        chart_data_limit = d.pop("chartDataLimit", UNSET)

        allow_chart_image_download = d.pop("allowChartImageDownload", UNSET)

        show_grid_preview = d.pop("showGridPreview", UNSET)

        report_chart_display_base = cls(
            color_scheme=color_scheme,
            show_data_labels=show_data_labels,
            show_tooltips=show_tooltips,
            chart_data_limit=chart_data_limit,
            allow_chart_image_download=allow_chart_image_download,
            show_grid_preview=show_grid_preview,
        )

        report_chart_display_base.additional_properties = d
        return report_chart_display_base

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
