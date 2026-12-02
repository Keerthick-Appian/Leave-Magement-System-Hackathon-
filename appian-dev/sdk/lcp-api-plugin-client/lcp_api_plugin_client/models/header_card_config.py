from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="HeaderCardConfig")


@_attrs_define
class HeaderCardConfig:
    """A CARD header's configuration

    Attributes:
        style_expr (None | str | Unset): SAIL expression for the card's style. May reference other design objects, which
            is why it is reported. Example: =cons!AT_HEADER_STYLE.
        color_source (None | str | Unset): Where the card takes its colour from Example: PRIMARY.
    """

    style_expr: None | str | Unset = UNSET
    color_source: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        style_expr: None | str | Unset
        if isinstance(self.style_expr, Unset):
            style_expr = UNSET
        else:
            style_expr = self.style_expr

        color_source: None | str | Unset
        if isinstance(self.color_source, Unset):
            color_source = UNSET
        else:
            color_source = self.color_source

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if style_expr is not UNSET:
            field_dict["styleExpr"] = style_expr
        if color_source is not UNSET:
            field_dict["colorSource"] = color_source

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_style_expr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        style_expr = _parse_style_expr(d.pop("styleExpr", UNSET))

        def _parse_color_source(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        color_source = _parse_color_source(d.pop("colorSource", UNSET))

        header_card_config = cls(
            style_expr=style_expr,
            color_source=color_source,
        )

        header_card_config.additional_properties = d
        return header_card_config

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
