from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.report_number_format_decimal_style import ReportNumberFormatDecimalStyle
from ..models.report_number_format_thousands_separator import ReportNumberFormatThousandsSeparator
from ..types import UNSET, Unset

T = TypeVar("T", bound="ReportNumberFormat")


@_attrs_define
class ReportNumberFormat:
    """Number formatting configuration for a report column.

    Attributes:
        decimal_style (ReportNumberFormatDecimalStyle | Unset): Decimal separator style.
        decimal_places (int | Unset): Number of decimal places to display.
        thousands_separator (ReportNumberFormatThousandsSeparator | Unset): Thousands separator style.
        prefix (str | Unset): Text prepended to the number (e.g., "$").
        suffix (str | Unset): Text appended to the number (e.g., "%").
    """

    decimal_style: ReportNumberFormatDecimalStyle | Unset = UNSET
    decimal_places: int | Unset = UNSET
    thousands_separator: ReportNumberFormatThousandsSeparator | Unset = UNSET
    prefix: str | Unset = UNSET
    suffix: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        decimal_style: str | Unset = UNSET
        if not isinstance(self.decimal_style, Unset):
            decimal_style = self.decimal_style.value

        decimal_places = self.decimal_places

        thousands_separator: str | Unset = UNSET
        if not isinstance(self.thousands_separator, Unset):
            thousands_separator = self.thousands_separator.value

        prefix = self.prefix

        suffix = self.suffix

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if decimal_style is not UNSET:
            field_dict["decimalStyle"] = decimal_style
        if decimal_places is not UNSET:
            field_dict["decimalPlaces"] = decimal_places
        if thousands_separator is not UNSET:
            field_dict["thousandsSeparator"] = thousands_separator
        if prefix is not UNSET:
            field_dict["prefix"] = prefix
        if suffix is not UNSET:
            field_dict["suffix"] = suffix

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _decimal_style = d.pop("decimalStyle", UNSET)
        decimal_style: ReportNumberFormatDecimalStyle | Unset
        if isinstance(_decimal_style, Unset):
            decimal_style = UNSET
        else:
            decimal_style = ReportNumberFormatDecimalStyle(_decimal_style)

        decimal_places = d.pop("decimalPlaces", UNSET)

        _thousands_separator = d.pop("thousandsSeparator", UNSET)
        thousands_separator: ReportNumberFormatThousandsSeparator | Unset
        if isinstance(_thousands_separator, Unset):
            thousands_separator = UNSET
        else:
            thousands_separator = ReportNumberFormatThousandsSeparator(_thousands_separator)

        prefix = d.pop("prefix", UNSET)

        suffix = d.pop("suffix", UNSET)

        report_number_format = cls(
            decimal_style=decimal_style,
            decimal_places=decimal_places,
            thousands_separator=thousands_separator,
            prefix=prefix,
            suffix=suffix,
        )

        report_number_format.additional_properties = d
        return report_number_format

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
