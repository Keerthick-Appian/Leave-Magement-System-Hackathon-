from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.report_complex_color_scheme_color_scheme import ReportComplexColorSchemeColorScheme
from ..types import UNSET, Unset

T = TypeVar("T", bound="ReportComplexColorScheme")


@_attrs_define
class ReportComplexColorScheme:
    """Extended color scheme with diverging and reverse options.

    Attributes:
        color_scheme (ReportComplexColorSchemeColorScheme | Unset): Named color scheme. GREEN_RED and BLUE_ORANGE are
            diverging schemes that support midpoint.
        reverse_color (bool | Unset): Whether to reverse the color order.
        midpoint (float | Unset): Color axis midpoint value. Only applicable for diverging color schemes.
    """

    color_scheme: ReportComplexColorSchemeColorScheme | Unset = UNSET
    reverse_color: bool | Unset = UNSET
    midpoint: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        color_scheme: str | Unset = UNSET
        if not isinstance(self.color_scheme, Unset):
            color_scheme = self.color_scheme.value

        reverse_color = self.reverse_color

        midpoint = self.midpoint

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if color_scheme is not UNSET:
            field_dict["colorScheme"] = color_scheme
        if reverse_color is not UNSET:
            field_dict["reverseColor"] = reverse_color
        if midpoint is not UNSET:
            field_dict["midpoint"] = midpoint

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _color_scheme = d.pop("colorScheme", UNSET)
        color_scheme: ReportComplexColorSchemeColorScheme | Unset
        if isinstance(_color_scheme, Unset):
            color_scheme = UNSET
        else:
            color_scheme = ReportComplexColorSchemeColorScheme(_color_scheme)

        reverse_color = d.pop("reverseColor", UNSET)

        midpoint = d.pop("midpoint", UNSET)

        report_complex_color_scheme = cls(
            color_scheme=color_scheme,
            reverse_color=reverse_color,
            midpoint=midpoint,
        )

        report_complex_color_scheme.additional_properties = d
        return report_complex_color_scheme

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
