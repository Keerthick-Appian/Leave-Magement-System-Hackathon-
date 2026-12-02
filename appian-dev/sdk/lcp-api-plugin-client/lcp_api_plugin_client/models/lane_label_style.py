from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="LaneLabelStyle")


@_attrs_define
class LaneLabelStyle:
    """Font styling for the lane's label

    Attributes:
        font_color (str | Unset): Font color (hex) Example: #000000.
        font_family (str | Unset): Font family Example: Appian Open Sans, Sans-Serif.
        font_size (int | Unset): Font size in pixels Example: 12.
        bold (bool | Unset): Whether the label text is bold
        italics (bool | Unset): Whether the label text is italicized
        underline (bool | Unset): Whether the label text is underlined
    """

    font_color: str | Unset = UNSET
    font_family: str | Unset = UNSET
    font_size: int | Unset = UNSET
    bold: bool | Unset = UNSET
    italics: bool | Unset = UNSET
    underline: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        font_color = self.font_color

        font_family = self.font_family

        font_size = self.font_size

        bold = self.bold

        italics = self.italics

        underline = self.underline

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if font_color is not UNSET:
            field_dict["fontColor"] = font_color
        if font_family is not UNSET:
            field_dict["fontFamily"] = font_family
        if font_size is not UNSET:
            field_dict["fontSize"] = font_size
        if bold is not UNSET:
            field_dict["bold"] = bold
        if italics is not UNSET:
            field_dict["italics"] = italics
        if underline is not UNSET:
            field_dict["underline"] = underline

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        font_color = d.pop("fontColor", UNSET)

        font_family = d.pop("fontFamily", UNSET)

        font_size = d.pop("fontSize", UNSET)

        bold = d.pop("bold", UNSET)

        italics = d.pop("italics", UNSET)

        underline = d.pop("underline", UNSET)

        lane_label_style = cls(
            font_color=font_color,
            font_family=font_family,
            font_size=font_size,
            bold=bold,
            italics=italics,
            underline=underline,
        )

        return lane_label_style
