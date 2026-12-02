from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="HeaderBillboardConfig")


@_attrs_define
class HeaderBillboardConfig:
    """A BILLBOARD header's configuration

    Attributes:
        background_media_expr (None | str | Unset): SAIL expression for the background image or video. May reference
            other design objects (a document constant, typically), which is why it is reported. Example:
            =cons!AT_HEADER_IMAGE.
        image_type (None | str | Unset): How `backgroundMediaExpr` should be interpreted Example: DOCUMENT.
        height (None | str | Unset):  Example: MEDIUM.
        overlay_style (None | str | Unset):  Example: SEMI_TRANSPARENT.
        overlay_position (None | str | Unset):  Example: CENTER.
        overlay_color (None | str | Unset):  Example: #FFFFFF.
        background_color (None | str | Unset):  Example: #000000.
    """

    background_media_expr: None | str | Unset = UNSET
    image_type: None | str | Unset = UNSET
    height: None | str | Unset = UNSET
    overlay_style: None | str | Unset = UNSET
    overlay_position: None | str | Unset = UNSET
    overlay_color: None | str | Unset = UNSET
    background_color: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        background_media_expr: None | str | Unset
        if isinstance(self.background_media_expr, Unset):
            background_media_expr = UNSET
        else:
            background_media_expr = self.background_media_expr

        image_type: None | str | Unset
        if isinstance(self.image_type, Unset):
            image_type = UNSET
        else:
            image_type = self.image_type

        height: None | str | Unset
        if isinstance(self.height, Unset):
            height = UNSET
        else:
            height = self.height

        overlay_style: None | str | Unset
        if isinstance(self.overlay_style, Unset):
            overlay_style = UNSET
        else:
            overlay_style = self.overlay_style

        overlay_position: None | str | Unset
        if isinstance(self.overlay_position, Unset):
            overlay_position = UNSET
        else:
            overlay_position = self.overlay_position

        overlay_color: None | str | Unset
        if isinstance(self.overlay_color, Unset):
            overlay_color = UNSET
        else:
            overlay_color = self.overlay_color

        background_color: None | str | Unset
        if isinstance(self.background_color, Unset):
            background_color = UNSET
        else:
            background_color = self.background_color

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if background_media_expr is not UNSET:
            field_dict["backgroundMediaExpr"] = background_media_expr
        if image_type is not UNSET:
            field_dict["imageType"] = image_type
        if height is not UNSET:
            field_dict["height"] = height
        if overlay_style is not UNSET:
            field_dict["overlayStyle"] = overlay_style
        if overlay_position is not UNSET:
            field_dict["overlayPosition"] = overlay_position
        if overlay_color is not UNSET:
            field_dict["overlayColor"] = overlay_color
        if background_color is not UNSET:
            field_dict["backgroundColor"] = background_color

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_background_media_expr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        background_media_expr = _parse_background_media_expr(d.pop("backgroundMediaExpr", UNSET))

        def _parse_image_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        image_type = _parse_image_type(d.pop("imageType", UNSET))

        def _parse_height(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        height = _parse_height(d.pop("height", UNSET))

        def _parse_overlay_style(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        overlay_style = _parse_overlay_style(d.pop("overlayStyle", UNSET))

        def _parse_overlay_position(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        overlay_position = _parse_overlay_position(d.pop("overlayPosition", UNSET))

        def _parse_overlay_color(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        overlay_color = _parse_overlay_color(d.pop("overlayColor", UNSET))

        def _parse_background_color(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        background_color = _parse_background_color(d.pop("backgroundColor", UNSET))

        header_billboard_config = cls(
            background_media_expr=background_media_expr,
            image_type=image_type,
            height=height,
            overlay_style=overlay_style,
            overlay_position=overlay_position,
            overlay_color=overlay_color,
            background_color=background_color,
        )

        header_billboard_config.additional_properties = d
        return header_billboard_config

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
