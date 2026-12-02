from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.kpi_baseline_display_type import KPIBaselineDisplayType
from ..types import UNSET, Unset

T = TypeVar("T", bound="KPIBaseline")


@_attrs_define
class KPIBaseline:
    """Baseline configuration for tracking KPI improvement over time. Compares the current KPI value against a fixed
    reference point.

        Attributes:
            value (float): The baseline value to compare against.
                For COUNT KPIs this is a raw count. For DURATION KPIs this is a duration in milliseconds (must be a whole
                number).
            display_type (KPIBaselineDisplayType): How to display the comparison between current value and baseline.
            label (str | Unset): Display label for the baseline (e.g., "Before AI features").
    """

    value: float
    display_type: KPIBaselineDisplayType
    label: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        value = self.value

        display_type = self.display_type.value

        label = self.label

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "value": value,
                "displayType": display_type,
            }
        )
        if label is not UNSET:
            field_dict["label"] = label

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        value = d.pop("value")

        display_type = KPIBaselineDisplayType(d.pop("displayType"))

        label = d.pop("label", UNSET)

        kpi_baseline = cls(
            value=value,
            display_type=display_type,
            label=label,
        )

        kpi_baseline.additional_properties = d
        return kpi_baseline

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
