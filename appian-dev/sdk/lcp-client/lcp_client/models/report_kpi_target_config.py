from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.report_kpi_target_config_display_as import ReportKpiTargetConfigDisplayAs
from ..types import UNSET, Unset

T = TypeVar("T", bound="ReportKpiTargetConfig")


@_attrs_define
class ReportKpiTargetConfig:
    """
    Attributes:
        value (float | Unset):
        label (str | Unset):
        display_as (ReportKpiTargetConfigDisplayAs | Unset):
        show_progress_bar (bool | Unset):
    """

    value: float | Unset = UNSET
    label: str | Unset = UNSET
    display_as: ReportKpiTargetConfigDisplayAs | Unset = UNSET
    show_progress_bar: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        value = self.value

        label = self.label

        display_as: str | Unset = UNSET
        if not isinstance(self.display_as, Unset):
            display_as = self.display_as.value

        show_progress_bar = self.show_progress_bar

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if value is not UNSET:
            field_dict["value"] = value
        if label is not UNSET:
            field_dict["label"] = label
        if display_as is not UNSET:
            field_dict["displayAs"] = display_as
        if show_progress_bar is not UNSET:
            field_dict["showProgressBar"] = show_progress_bar

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        value = d.pop("value", UNSET)

        label = d.pop("label", UNSET)

        _display_as = d.pop("displayAs", UNSET)
        display_as: ReportKpiTargetConfigDisplayAs | Unset
        if isinstance(_display_as, Unset):
            display_as = UNSET
        else:
            display_as = ReportKpiTargetConfigDisplayAs(_display_as)

        show_progress_bar = d.pop("showProgressBar", UNSET)

        report_kpi_target_config = cls(
            value=value,
            label=label,
            display_as=display_as,
            show_progress_bar=show_progress_bar,
        )

        report_kpi_target_config.additional_properties = d
        return report_kpi_target_config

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
