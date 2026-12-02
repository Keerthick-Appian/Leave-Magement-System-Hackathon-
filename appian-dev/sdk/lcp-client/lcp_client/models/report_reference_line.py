from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.report_reference_line_style import ReportReferenceLineStyle
from ..types import UNSET, Unset

T = TypeVar("T", bound="ReportReferenceLine")


@_attrs_define
class ReportReferenceLine:
    """
    Attributes:
        label (str | Unset): Display label for the reference line.
        color (str | Unset): Hex color code for the line (e.g., "#FF0000").
        style (ReportReferenceLineStyle | Unset): Line style for rendering.
        value (float | Unset): The numeric value at which the reference line is drawn.
    """

    label: str | Unset = UNSET
    color: str | Unset = UNSET
    style: ReportReferenceLineStyle | Unset = UNSET
    value: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        label = self.label

        color = self.color

        style: str | Unset = UNSET
        if not isinstance(self.style, Unset):
            style = self.style.value

        value = self.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if label is not UNSET:
            field_dict["label"] = label
        if color is not UNSET:
            field_dict["color"] = color
        if style is not UNSET:
            field_dict["style"] = style
        if value is not UNSET:
            field_dict["value"] = value

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        label = d.pop("label", UNSET)

        color = d.pop("color", UNSET)

        _style = d.pop("style", UNSET)
        style: ReportReferenceLineStyle | Unset
        if isinstance(_style, Unset):
            style = UNSET
        else:
            style = ReportReferenceLineStyle(_style)

        value = d.pop("value", UNSET)

        report_reference_line = cls(
            label=label,
            color=color,
            style=style,
            value=value,
        )

        report_reference_line.additional_properties = d
        return report_reference_line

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
