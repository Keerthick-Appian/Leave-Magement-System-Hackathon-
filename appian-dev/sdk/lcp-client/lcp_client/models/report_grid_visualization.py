from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ReportGridVisualization")


@_attrs_define
class ReportGridVisualization:
    """Grid (table) visualization. The data grid is the primary display.

    Attributes:
        type_ (str):
        show_export_button (bool | Unset): Whether to show the export-to-Excel button.
    """

    type_: str
    show_export_button: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        show_export_button = self.show_export_button

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
            }
        )
        if show_export_button is not UNSET:
            field_dict["showExportButton"] = show_export_button

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = d.pop("type")

        show_export_button = d.pop("showExportButton", UNSET)

        report_grid_visualization = cls(
            type_=type_,
            show_export_button=show_export_button,
        )

        report_grid_visualization.additional_properties = d
        return report_grid_visualization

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
