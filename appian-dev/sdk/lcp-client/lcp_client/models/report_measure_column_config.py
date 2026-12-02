from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.report_measure_column_config_measure_function import ReportMeasureColumnConfigMeasureFunction

T = TypeVar("T", bound="ReportMeasureColumnConfig")


@_attrs_define
class ReportMeasureColumnConfig:
    """Aggregated measure for chart visualizations.

    Attributes:
        column_type (str):
        measure_function (ReportMeasureColumnConfigMeasureFunction): Aggregation function.
    """

    column_type: str
    measure_function: ReportMeasureColumnConfigMeasureFunction
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        column_type = self.column_type

        measure_function = self.measure_function.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "columnType": column_type,
                "measureFunction": measure_function,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        column_type = d.pop("columnType")

        measure_function = ReportMeasureColumnConfigMeasureFunction(d.pop("measureFunction"))

        report_measure_column_config = cls(
            column_type=column_type,
            measure_function=measure_function,
        )

        report_measure_column_config.additional_properties = d
        return report_measure_column_config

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
